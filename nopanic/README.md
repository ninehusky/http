# No-panic proofs for http (Flux)

Branch `flux-nopanic` is http v1.6.0 (what static-web-server ships, on branch flux-nopanic); `flux-nopanic-0.2` is v0.2.12 (what miniserve's actix stack ships).

`PANICS.md` (generated) lists every panic site Flux reports in no-panic mode, with a status:
proved, moved to callers, open, unchecked (its function crashed Flux), trusted, suspected bug, confirmed bug.
`PANICS.tsv` is the same data; edit the `status`, `callee` and `note` columns by hand there, and the
script keeps them. Rows are keyed on file, function, kind and the code at the site, not on line numbers,
and links are pinned to the commit the run checked.

A site is "proved" only when it disappears from a run that finished and its function did not crash.
"Moved to callers" means the site is safe under a precondition on `callee`; it counts as proved only
once every caller meets it, downstream crates included.

Rules for this branch: prefer specs and annotations to code changes; any code change needs an
equivalence proof against the original (VeriEasy-style). Suspected bugs get a GitHub issue here and
wait for sign-off; nothing goes upstream without explicit approval.

Run: `FOURGATE=... FLUX_BUILD=... nopanic/run.sh /path/to/new-run-dir` (Flux = Fourgate's pin plus its reviewed patches).
