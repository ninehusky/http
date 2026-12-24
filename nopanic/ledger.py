#!/usr/bin/env python3
"""Merge one recorded Flux no-panic run into a PANICS.tsv ledger.

usage: ledger.py RUN_DIR CRATE_DIR LEDGER.tsv [--summary PANICS.md --name NAME --url REPO_URL]
                 [--fanin MIR_FILE] [--history progress.tsv]

With --fanin, each row gets `callers` and `fan_in` (see fanin.py).
With --history, one line of counts per run is appended there and shown in PANICS.md.

With --url, links are pinned to CRATE_DIR's HEAD commit, so they never drift.

RUN_DIR is a `fourgate flux` recording (errors.json, stderr.log) made with
-Fcatch-bugs=true. CRATE_DIR is the checkout the run checked.

Each row is one panic site: unwrap/expect, index (incl. slices and std Index
calls), overflow, or explicit panic (panic!/assert!/unreachable!). A site is one
source expression: several Flux errors on the same span (e.g. `v[i]` reported
both as a failed bounds check and as a call that may panic) count once, and the
site is proved only when no error remains on it. Sites are keyed on file, enclosing
fn, kind, the code at the site (inside any macro of the crate's own) and an
occurrence number, not on line numbers,
so adding specs does not renumber them. The occurrence number counts earlier
appearances of the same code text in the fn's source, not earlier errors.

Statuses. The script sets:
  open        reported by this run
  proved      not reported by a finished run, and its fn did not crash
  unchecked   its fn crashed in this run (catch-bugs), so nothing is known
Hand-set statuses are kept and never overwritten by the script:
  trusted, suspected bug, confirmed bug, moved to callers
For "moved to callers", put the fn that carries the precondition in the
`callee` column; the script counts call sites that still fail it ("k failing").
When that count is 0 the script settles the site: if the callee is private
(or pub(crate)/pub(super)) it becomes proved; if the callee is `pub`, the
obligation now sits only with callers outside this crate and the site becomes
"outside callers" (not proved; nothing left to do in this crate). Either one
goes back to "moved to callers" if an in-crate caller fails again.
"Done in this crate" = proved + outside callers.
"""
import json, re, sys, os, csv, collections, datetime, subprocess

HAND = {'trusted', 'suspected bug', 'confirmed bug', 'moved to callers', 'outside callers'}
COLS = ['key', 'file', 'line', 'fn', 'kind', 'code', 'status', 'callee', 'note', 'first_seen', 'last_seen',
        'callers', 'fan_in']
ORDER = ['proved', 'outside callers', 'moved to callers', 'open', 'trusted', 'unchecked', 'suspected bug', 'confirmed bug']
FN = re.compile(r'^\s*(?:pub(?:\([^)]*\))?\s+)?(?:default\s+)?(?:const\s+)?(?:async\s+)?(?:unsafe\s+)?(?:extern\s+"[^"]*"\s+)?fn\s+(\w+)')


def local_span(sp):
    """Follow macro expansions back to the first span in the crate's own source."""
    """Return (inner, outer): the innermost span in the crate's own source, which
    shows what panics, and the outermost invocation there, which says where."""
    inner = outer = sp if not sp['file_name'].startswith('/') else None
    while sp.get('expansion'):
        sp = sp['expansion']['span']
        if not sp['file_name'].startswith('/'):
            inner = inner or sp
            outer = sp
    return inner, outer


def read_stdout(path):
    """E0999 diagnostics from cargo's JSON stream, with spans mapped out of macros.

    errors.json keeps only the primary span, which for panic!/assert! sits in core;
    the expansion chain in the raw stream says where the macro was invoked."""
    out = []
    for raw in open(path, errors='replace'):
        try:
            j = json.loads(raw)
        except ValueError:
            continue
        m = j.get('message')
        if j.get('reason') != 'compiler-message' or not m or (m.get('code') or {}).get('code') != 'E0999':
            continue
        prim = [sp for sp in m['spans'] if sp['is_primary']] or m['spans']
        inner, outer = local_span(prim[0]) if prim else (None, None)
        conv = lambda sp: dict(file=sp['file_name'], line_start=sp['line_start'], line_end=sp['line_end'],
                               column_start=sp['column_start'], column_end=sp['column_end'], label=sp.get('label'))
        spans = [] if inner is None else [conv(inner), conv(outer)]
        out.append(dict(kind='diagnostic', code='E0999', message=m['message'], spans=spans))
    return out


def load_src(crate, f, cache={}):
    if f not in cache:
        p = os.path.join(crate, f)
        cache[f] = open(p, errors='replace').read().split('\n') if os.path.exists(p) else []
    return cache[f]


def enclosing_fn(lines, line):
    for i in range(min(line, len(lines)) - 1, -1, -1):
        m = FN.match(lines[i])
        if m:
            return m.group(1)
    return '?'


def classify(e, crate):
    """Return (kind, code) for a panic site, or None."""
    m = e['message']
    s = e['spans'][0] if e['spans'] else None
    if not s or s['file'].startswith('/'):
        return None  # macro bodies from other crates; counted in the summary
    L = load_src(crate, s['file'])
    if not L:
        return None
    end = L[s['line_end'] - 1][:s['column_end'] - 1]
    span = '\n'.join(L[s['line_start'] - 1:s['line_end']])[s['column_start'] - 1:]
    if s['line_start'] == s['line_end']:
        span = L[s['line_start'] - 1][s['column_start'] - 1:s['column_end'] - 1]
    code = re.sub(r'\s+', ' ', span).strip()[:80]
    if 'may panic' in m:
        callee = re.sub(r'\[[0-9a-f]+\]', '', re.search(r'call to (\S+) may panic', m).group(1))
        if re.search(r'panicking::|unreachable|begin_panic|assert_failed', callee):
            return 'explicit panic', code
        if re.match(r'(core|alloc)::.*::index(_mut)?$', callee):
            return 'index', code  # Index::index on a Vec, array, str, ...: panics out of bounds
        return None
    if 'arithmetic' in m:
        return 'overflow', code
    if 'out-of-bounds' in m:
        return 'index', code
    if 'refinement type error' in m:
        after = L[s['line_end'] - 1][s['column_end'] - 1:] + '\n' + '\n'.join(L[s['line_end']:s['line_end'] + 2])
        if re.match(r'\s*\.(unwrap|expect)\s*\(', after) or re.search(r'\.(unwrap|expect)\s*\([^)]*\)?\s*$', end):
            return 'unwrap/expect', code
        if end.rstrip().endswith(']'):
            return 'index', code
        return 'precondition', code  # a call whose precondition fails: not itself a panic
    return None


def main():
    run, crate, ledger = sys.argv[1:4]
    summary = sys.argv[sys.argv.index('--summary') + 1] if '--summary' in sys.argv else None
    name = sys.argv[sys.argv.index('--name') + 1] if '--name' in sys.argv else os.path.basename(crate)
    url = sys.argv[sys.argv.index('--url') + 1].rstrip('/') if '--url' in sys.argv else None
    rev = subprocess.run(['git', '-C', crate, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() if url else ''
    prefix = subprocess.run(['git', '-C', crate, 'rev-parse', '--show-prefix'], capture_output=True, text=True).stdout.strip() if url else ''
    link = lambda r: f'[{r["file"]}:{r["line"]}]({url}/blob/{rev}/{prefix}{r["file"]}#L{r["line"]})' if url else f'{r["file"]}:{r["line"]}'
    rid = os.path.basename(run.rstrip('/'))
    errs = {'errors': read_stdout(os.path.join(run, 'stdout.log'))}
    stderr = open(os.path.join(run, 'stderr.log'), errors='replace').read()
    finished = bool(re.search(r'due to \d+ previous error|Finished', stderr)) and 'uncaught panic' not in stderr
    crashed, crash_list = set(), []
    for at, d, f, ln in re.findall(r"panicked at (\S+):\n(?:.*\n){0,3}?note: bug caught \[def_id: DefId\([^~]*~ ([^)]*)\), span: ([^:]+):(\d+)", stderr):
        crashed.add((f, re.split(r'::', d)[-1]))
        crash_list.append((re.sub(r'\[[0-9a-f]+\]', '', d), f, ln, at))

    sites, precond, other = [], [], collections.Counter()
    seen = set()  # one site per source expression: Flux can report several errors on one span
    for e in errs['errors']:
        if e['kind'] != 'diagnostic' or e.get('code') != 'E0999':
            continue
        c = classify(e, crate)
        if not c:
            other['unclassified'] += 1
            continue
        kind, code = c
        at = tuple((sp['file'], sp['line_start'], sp['column_start'], sp['line_end'], sp['column_end']) for sp in e['spans'])
        if kind != 'precondition':
            if at in seen:
                continue
            seen.add(at)
        s = e['spans'][1]  # where: the outermost invocation in the crate's source
        fn = enclosing_fn(load_src(crate, s['file']), s['line_start'])
        (precond if kind == 'precondition' else sites).append((s['file'], s['line_start'], fn, kind, code, s['column_start']))

    # Occurrence = how many times the same code text appears earlier in the fn's source, so a
    # key names the same expression whichever other errors come or go.
    cur = {}
    for f, line, fn, kind, code, col in sites:
        base = f'{f}|{fn}|{kind}|{code}'
        L = load_src(crate, f)
        start = line
        while start > 1 and not FN.match(L[start - 1]):
            start -= 1
        before = '\n'.join(L[start - 1:line - 1] + [L[line - 1][:col - 1]]) if L else ''
        n = before.count(code.split('\n')[0]) + 1 if code else 1
        while f'{base}|{n}' in cur:
            n += 1
        cur[f'{base}|{n}'] = (f, line, fn, kind, code)

    rows = {}
    if os.path.exists(ledger):
        with open(ledger, newline='') as fh:
            for r in csv.DictReader(fh, delimiter='\t'):
                rows[r['key']] = r
    today = datetime.date.today().isoformat()
    for k, (f, line, fn, kind, code) in cur.items():
        r = rows.get(k) or dict(key=k, file=f, fn=fn, kind=kind, code=code, status='open', callee='', note='', first_seen=rid)
        r.update(line=str(line), last_seen=rid)
        if r['status'] not in HAND:
            r['status'] = 'open'
        rows[k] = r
    for k, r in rows.items():
        if k in cur or r['status'] in HAND:
            continue
        if (r['file'], r['fn']) in crashed:
            r['status'] = 'unchecked'
        elif finished:
            r['status'] = 'proved'
    def callee_is_pub(name):
        # The callee's definition starts with a bare `pub` (not pub(crate) / pub(super)).
        for dirpath, _, files in os.walk(os.path.join(crate, 'src')):
            for fname in files:
                if fname.endswith('.rs'):
                    for line in open(os.path.join(dirpath, fname), encoding='utf-8', errors='replace'):
                        m = FN.match(line)
                        if m and m.group(1) == name:
                            return re.match(r'\s*pub\s', line) is not None
        return True  # not found: assume callers can be outside the crate
    for r in rows.values():
        if r['status'] in ('moved to callers', 'outside callers') and r['callee']:
            n = sum(1 for p in precond if re.search(r'\b' + re.escape(r['callee']) + r'\s*\(', p[4]))
            r['note'] = re.sub(r'^\d+ failing; ?', '', r['note'])
            r['note'] = f'{n} failing; ' + r['note']
            if n > 0:
                r['status'] = 'moved to callers'
            elif callee_is_pub(r['callee']):
                r['status'] = 'outside callers'
            else:
                r['status'] = 'proved'
                r['note'] = r['note'] + f' (private callee {r["callee"]}; all callers discharge it)'
                r['callee'] = ''

    if '--fanin' in sys.argv:
        import importlib.util
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location('fanin', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fanin.py'))
        fanin = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fanin)
        fanin.annotate(sys.argv[sys.argv.index('--fanin') + 1], crate, list(rows.values()))

    with open(ledger, 'w', newline='') as fh:
        w = csv.DictWriter(fh, COLS, delimiter='\t', extrasaction='ignore')
        w.writeheader()
        for k in sorted(rows, key=lambda k: (rows[k]['file'], int(rows[k].get('line') or 0))):
            w.writerow(rows[k])

    st = collections.Counter(r['status'] for r in rows.values())
    order = ORDER
    done = st['proved'] + st['outside callers']
    line = f'{name}: {done} of {len(rows)} done in this crate; ' + ', '.join(f'{st[s]} {s}' for s in order if st[s]) + \
        f' ({len(crashed)} crashed fns; {len(precond)} failing preconditions; {other["unclassified"]} other errors; run {rid}, {"finished" if finished else "NOT finished"})'
    print(line)
    hist = []
    if '--history' in sys.argv:
        hpath = sys.argv[sys.argv.index('--history') + 1]
        hcols = ['run', 'date', 'commit'] + ORDER + ['crashed fns']
        old = {}
        if os.path.exists(hpath):
            hist = list(csv.DictReader(open(hpath, newline=''), delimiter='\t'))
            old = {h['run']: h for h in hist}
            hist = [h for h in hist if h['run'] != rid]
        # A rerun of the ledger on an old run keeps that run's date and commit.
        when = old.get(rid, {})
        hist.append(dict(run=rid, date=when.get('date', today), commit=when.get('commit', rev[:10]),
                         **{s: st[s] for s in ORDER}, **{'crashed fns': len(crashed)}))
        with open(hpath, 'w', newline='') as fh:
            w = csv.DictWriter(fh, hcols, delimiter='\t', lineterminator='\n', restval='0')
            w.writeheader()
            w.writerows(hist)
    if summary:
        bugs = [r for r in rows.values() if r['status'] in ('suspected bug', 'confirmed bug')]
        with open(summary, 'w') as fh:
            fh.write(f'# Panic ledger\n\n{line}\n\nGenerated from {ledger} on {today}. Statuses and the method are described in ledger.py.\n')
            fh.write('\n## Awaiting sign-off\n\n' + ('\n'.join(f'- {r["status"]}: {link(r)} in `{r["fn"]}` ({r["kind"]}): {r["note"]}' for r in bugs) or 'None.') + '\n')
            fh.write('\n## Functions Flux crashed on (unchecked)\n\n' + ('\n'.join(
                f'- `{d}` at ' + (f'[{f}:{ln}]({url}/blob/{rev}/{prefix}{f}#L{ln})' if url else f'{f}:{ln}') + f': Flux panicked at `{at}`'
                for d, f, ln, at in crash_list) or 'None.') + '\n')
            if hist:
                cols = ['proved', 'outside callers', 'open', 'unchecked', 'moved to callers', 'trusted']
                fh.write('\n## Progress\n\n| run | date | ' + ' | '.join(cols) + ' | crashed fns |\n|' + '---|' * (len(cols) + 3) + '\n')
                for h in hist:
                    fh.write(f'| {h["run"]} | {h["date"]} | ' + ' | '.join(str(h.get(c, '')) for c in cols) + f' | {h["crashed fns"]} |\n')
            fan = sorted((r for r in rows.values() if r['status'] == 'open' and str(r.get('fan_in') or '').isdigit()),
                         key=lambda r: (-int(r['fan_in']), r['file'], int(r.get('line') or 0)))
            if fan:
                fh.write('\n## Open sites by fan-in\n\nFan-in: functions of this crate that can reach the site through calls; '
                         'callers: those that call its function directly. Approximate (see fanin.py).\n\n'
                         '| fan-in | callers | site | fn | kind |\n|---|---|---|---|---|\n')
                for r in fan[:25]:
                    fh.write(f'| {r["fan_in"]} | {r["callers"]} | {link(r)} | `{r["fn"]}` | {r["kind"]} |\n')
            fh.write(f'\n## All sites\n\nLinks are pinned to commit {rev[:10] or "(none)"}.\n\n| status | site | fn | kind | fan-in | code | note |\n|---|---|---|---|---|---|---|\n')
            rank = {s: i for i, s in enumerate(['suspected bug', 'confirmed bug', 'open', 'unchecked', 'moved to callers', 'outside callers', 'trusted', 'proved'])}
            for r in sorted(rows.values(), key=lambda r: (rank.get(r['status'], 9), r['file'], int(r.get('line') or 0))):
                code = r['code'].replace('|', '\\|').replace('`', "'")
                fh.write(f'| {r["status"]} | {link(r)} | `{r["fn"]}` | {r["kind"]} | {r.get("fan_in") or ""} | `{code}` | {r["note"]} |\n')


if __name__ == '__main__':
    main()
