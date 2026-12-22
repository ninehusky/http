#!/usr/bin/env python3
"""Fan-in of each panic site: how many functions of this crate can reach it.

usage: fanin.py MIR_FILE CRATE_DIR LEDGER.tsv   (ledger.py --fanin MIR_FILE calls it too)

MIR_FILE is `cargo rustc --lib -- -Zunpretty=mir -Zmir-include-spans=on` output
(see run.sh). The call graph is built from the MIR text: a call edge goes from a
body to every local function whose (Self type, name) matches the callee path.
Closure bodies count as part of the function that defines them.

Writes two columns into LEDGER.tsv:
  callers   distinct functions that call the site's function directly
  fan_in    distinct functions that reach it through any chain of calls

Approximate, by construction: calls through trait objects, function pointers and
generic trait methods resolved only at monomorphization are not seen, and two
local functions with the same Self type and name are merged.
"""
import collections, csv, os, re, sys

HDR = re.compile(r'^fn (.+?)\(')
CALL = re.compile(r'= (.+?)\(.*\) -> \[return')
SPAN = re.compile(r'at (src/[^:]+):(\d+):\d+: (\d+):\d+')
IMPL_AT = re.compile(r'<impl at (src/[^:]+):(\d+):')
IDENT = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')


def strip_generics(s):
    out, depth = [], 0
    for ch in s:
        if ch == '<':
            depth += 1
        elif ch == '>':
            depth = max(depth - 1, 0)
        elif depth == 0:
            out.append(ch)
    return ''.join(out)


def impl_self_type(crate, path, line, cache={}):
    if path not in cache:
        cache[path] = open(os.path.join(crate, path), errors='replace').read().splitlines()
    text = ' '.join(cache[path][line - 1:line + 3])
    text = text[text.find('impl') + 4:]
    text = strip_generics(text).split('{')[0].split(' where ')[0]
    if ' for ' in text:
        text = text.split(' for ', 1)[1]
    names = IDENT.findall(text.replace('dyn ', '').replace('mut ', ''))
    names = [n for n in names if n not in ('unsafe', 'const')]
    return names[-1] if names else None


def def_key(crate, header):
    """Key of a MIR body, or (key, True) for a closure that belongs to its parent."""
    closure = '{closure' in header
    header = re.sub(r'::\{closure#\d+\}', '', header)
    m = IMPL_AT.search(header)
    name = IDENT.findall(header.split('::')[-1])
    name = name[0] if name else header
    if m:
        return (impl_self_type(crate, m.group(1), int(m.group(2))), name), closure
    return (None, name), closure


def call_key(callee):
    callee = callee.strip()
    if callee.startswith('<'):
        inner = callee[1:callee.rfind('>')]
        ty = inner.split(' as ')[0]
        method = IDENT.findall(callee[callee.rfind('>::') + 3:] or '')
        tys = IDENT.findall(strip_generics(ty))
        return (tys[-1] if tys else None, method[0] if method else None)
    segs = [s for s in strip_generics(callee).split('::') if s]
    if not segs:
        return (None, None)
    method = segs[-1]
    ty = segs[-2] if len(segs) > 1 and segs[-2][:1].isupper() else None
    return (ty, method)


def parse_mir(path, crate):
    bodies = []  # (key, is_closure, file, lo, hi, callees)
    cur = None
    for line in open(path, errors='replace'):
        h = HDR.match(line)
        if h:
            (key, clo) = def_key(crate, h.group(1))
            cur = {'key': key, 'closure': clo, 'spans': collections.Counter(),
                   'lines': [], 'callees': set(), 'file': None}
            bodies.append(cur)
            continue
        if cur is None:
            continue
        for f, a, b in SPAN.findall(line):
            cur['spans'][f] += 1
            cur['lines'].append((f, int(a), int(b)))
        c = CALL.search(line)
        if c:
            cur['callees'].add(call_key(c.group(1)))
    for b in bodies:
        if b['spans']:
            b['file'] = b['spans'].most_common(1)[0][0]
            ls = [(a, z) for f, a, z in b['lines'] if f == b['file']]
            b['lo'], b['hi'] = min(a for a, _ in ls), max(z for _, z in ls)
    return [b for b in bodies if b['file']]


def annotate(mir, crate, rows):
    """Set rows' `callers` and `fan_in` from the MIR call graph."""
    bodies = parse_mir(mir, crate)
    defs = {b['key'] for b in bodies}
    calls = collections.defaultdict(set)  # caller key -> callee keys (local only)
    for b in bodies:
        for k in b['callees']:
            if k in defs and k != b['key']:
                calls[b['key']].add(k)
            elif k[0] is None and k[1] is not None:
                # free fn called by a bare or module-qualified name
                for d in defs:
                    if d[1] == k[1] and d[0] is None and d != b['key']:
                        calls[b['key']].add(d)
    rev = collections.defaultdict(set)
    for a, cs in calls.items():
        for c in cs:
            rev[c].add(a)

    def reach(k):
        seen, todo = set(), [k]
        while todo:
            for p in rev[todo.pop()]:
                if p not in seen and p != k:
                    seen.add(p)
                    todo.append(p)
        return seen

    for r in rows:
        line = int(r.get('line') or 0)
        # Innermost non-closure body containing the site; a site in a closure belongs to its fn.
        cands = [b for b in bodies if b['file'] == r['file'] and b['lo'] <= line <= b['hi']]
        named = [b for b in cands if not b['closure']] or cands
        if not named:
            r['callers'] = r['fan_in'] = ''
            continue
        b = min(named, key=lambda b: b['hi'] - b['lo'])
        r['callers'] = str(len(rev[b['key']]))
        r['fan_in'] = str(len(reach(b['key'])))


def main(mir, crate, ledger):
    rows = list(csv.DictReader(open(ledger), delimiter='\t'))
    annotate(mir, crate, rows)
    cols = list(rows[0].keys()) if rows else []
    with open(ledger, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    main(*sys.argv[1:4])
