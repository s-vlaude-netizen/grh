# Resume notes of the Lean session (written 2026-12-09, about 13:45 UTC)

Backup, so that nothing is lost if the container goes away. The session works on the Lean proof of RH and GRH from the challenge
[Shortest Riemann Hypothesis Proof](https://github.com/open-challenges/shortest-riemann-hypothesis-proof). Everything is public.

## Where things are

| what | where |
|---|---|
| own-rules record tree, tools, docs (round 1 published; round 2 not yet) | `s-vlaude-netizen/math`, branch `ccr-dc987561-gkuljz`, folder `riemann-lean/` (`grh-record-src/` is round 1; tools in `compact-tools/`, kernel checks in `kernel-check/`) |
| round-2 working copy with full git history (793 counted files, the verified-in-progress tree) | branch `backup/compacter-astra-merge` of this repository (a Lake project: `src/`, `lakefile.toml`, ...); on the machine `~/lsernau/grh-lean/grh-compacter`, branch `astra-merge`, head `5ffe2ea` |
| scripts and drafts that lived only in the session's scratchpad | `backup/scratchpad-2026-12-09/` (chain scripts, round-3 driver and plan, doc generators, drafts, the three re-staged proofs in `r3stage/`) |
| round-2 verification logs | `backup/final-verify-r2/` |
| independent check of the challenge's pull request #3 | `analysis/pr3/` |
| the user's fork of the challenge, with push access | `s-vlaude-netizen/shortest-riemann-hypothesis-proof` (same as the challenge's `main`, nothing submitted) |

## State

* **Round 1** (delivered): tree `cf10bd741834`, commit `57f0565` of `math`, 4,502,928 non-whitespace characters.
* **Round 2** (built, axioms checked, export done): 793 counted files, 1,452,238 tokens, 4,499,128 characters, challenge line score 76,274 (baseline 76,194: the
  own-rules tree is not shorter by the challenge's line count). Kernels 1 to 4 (nanoda 0.4.33 with Lean's kernel, nanoda_bin, con-ron, con-leche) accepted its
  export in the combined `lake comparator` run that started 12:08 UTC; lean4lean and Lean's own kernel were still to run (about 3 h in all). Earlier separate runs
  of every kernel had accepted the same export. Container restarts killed the combined run twice before; `final_pipeline.sh` is resumable.
* **Challenge's pull request #3** (36,970 lines): static checks clean (see `analysis/pr3/`); the build and judge with the challenge's own `verify.py` run
  through `compact-tools/verify_entry.sh` once the kernel stages are done.
* **Unattended chain** `chain2.sh` (scratchpad copy in `backup/scratchpad-2026-12-09/`): waits for `final_pipeline.sh`; needs `COMPLETE COMPARATOR RUN ok` in
  `~/lsernau/grh-lean/final-verify-r2/final_result.txt`; snapshots the verified round-2 tree; runs `verify_entry.sh` on the pinned tree of pull request #3;
  then `round3_driver.sh` (stages adopt, hoist, omit) and a full `final_pipeline.sh` for round 3 (`LOG=~/lsernau/grh-lean/final-verify-r3`).
* Pending, in this order: publish round 2 once verified (`publish_docs.py`, `fill_docs.py`, `make_record_src.sh`); round 3 (three proofs of computerality, binder
  hoisting, shared `omit`/`include` prefixes); the line-score variant (`compact-tools/layout_variant.sh`); own-rules structural simplification and a map of the
  proof for human understanding (the user's priority: shared lemmas or classes for near-duplicate proofs, strands of the proof as intermediate lemmas).

## Rules from the user

* Own rules for the record tree: content ideas only (library lemmas, shared lemmas, notation edits, dropping unused things); no renaming, no merging of files, no
  line packing, no `fun`/`λ` swaps. Layout and renaming are allowed only in separate line-score variants for the challenge.
* Never lose correctness; measures are non-whitespace characters (comments blanked) and the token score (`compact-tools/tokenscore.py`).
* **Push work early and often to a GitHub branch** (`ccr-dc987561-gkuljz` in `math`, `quantumalgorithms` and `grh`), so that nothing is lost with the container.
* No pull request to the challenge unless the user asks; ready submissions may be pushed to the fork. All repositories are public.
* Be frugal with tokens: let work run on the machine; at most one short check per wake-up; wake-ups are one-shot messages, never recurring; if the weekly limit is
  reached, no 5-hour wake-ups, resume on the Monday fallback (2026-12-14 11:10 UTC).
* No Lean process that imports Mathlib next to the kernel stages (the container has about 10 GB; lean4lean was killed once for memory).

## Relaunch after a container restart (all in `s-vlaude-netizen/math`, `riemann-lean/`)

```bash
cd riemann-lean && LOG=~/lsernau/grh-lean/final-verify-r2 COMPACT_LOG_DIR=$PWD/compact-log/round2 setsid nohup bash compact-tools/final_pipeline.sh >> $LOG/final_pipeline_r2.out 2>&1 < /dev/null &
setsid nohup bash <scratchpad>/chain2.sh >> <scratchpad>/chain/chain.log 2>&1 < /dev/null &      # after the round-2 pipeline; the copy is in backup/scratchpad-2026-12-09/
```

The Lean toolchain (v4.35.0), the built Mathlib (`~/lsernau/grh-lean/grh-compact/.lake/packages`), the kernels (`~/lsernau/kernel`, `~/ammkrn`) are not in git: a new
container has to rebuild them (the scripts in `riemann-lean/kernel-check/` and `riemann-lean/HANDOFF.md` say how).
