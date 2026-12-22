#!/bin/bash
# Run Flux in no-panic mode on this crate and refresh PANICS.tsv / PANICS.md.
# usage: nopanic/run.sh RUN_DIR   (RUN_DIR must not exist; its parent must)
# Needs: FOURGATE (path to the fourgate binary), FLUX_BUILD (a `fourgate flux-build` dir),
# z3 and fixpoint on PATH.
set -u
RUN=$1
ROOT=$(cd "$(dirname "$0")/.." && pwd)
export RUSTFLAGS="--check-cfg=cfg(flux) -C debug-assertions=off -L dependency=$FLUX_BUILD/home/.flux ${EXTRA_RUSTFLAGS:-}"
export FLUX_CACHE=false
# catch-bugs: a Flux crash becomes an error on that one function, which the ledger marks unchecked.
export FLUXFLAGS="-Fno-panic=true -Fstd-extern-specs=true -Fcatch-bugs=true"
"$FOURGATE" flux --flux-build "$FLUX_BUILD" --repo "$ROOT" --output "$RUN"
# MIR text for the call graph behind each site's fan-in (plain rustc, same toolchain as the Flux build)
(cd "$ROOT" && cargo +"${FLUX_TOOLCHAIN:-nightly-2026-10-22}" rustc --lib -q --target-dir "$RUN/mir-target" \
  -- -Zunpretty=mir -Zmir-include-spans=on > "$RUN/mir.txt" 2> "$RUN/mir.stderr") && rm -rf "$RUN/mir-target"
python3 -I "$ROOT/nopanic/ledger.py" "$RUN" "$ROOT" "$ROOT/PANICS.tsv" \
  --fanin "$RUN/mir.txt" --history "$ROOT/nopanic/progress.tsv" \
  --summary "$ROOT/PANICS.md" --name "${LEDGER_NAME:-http $(grep -m1 '^version' "$ROOT/Cargo.toml" | cut -d'"' -f2)}" \
  --url https://github.com/ninehusky/http
