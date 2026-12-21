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
# http 0.2 trips a newer rustc deny-by-default lint (not a Flux error)
export RUSTFLAGS="$RUSTFLAGS -A dangerous_implicit_autorefs"
# catch-bugs: a Flux crash becomes an error on that one function, which the ledger marks unchecked.
export FLUXFLAGS="-Fno-panic=true -Fstd-extern-specs=true -Fcatch-bugs=true"
"$FOURGATE" flux --flux-build "$FLUX_BUILD" --repo "$ROOT" --output "$RUN"
python3 -I "$ROOT/nopanic/ledger.py" "$RUN" "$ROOT" "$ROOT/PANICS.tsv" \
  --summary "$ROOT/PANICS.md" --name "${LEDGER_NAME:-http $(grep -m1 '^version' "$ROOT/Cargo.toml" | cut -d'"' -f2)}" \
  --url https://github.com/ninehusky/http
