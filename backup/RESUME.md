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
* **Pull requests (2026-12-09): the user allows me to open them myself, whenever I am ready.** For the challenge: a candidate that the challenge's own verifier accepts
  (`compact-tools/verify_entry.sh`) and that beats the board (49,372 merged; 36,970 in pull request #3, which the official verifier accepted here on 2026-12-09, unmerged). Push it to the fork
  `s-vlaude-netizen/shortest-riemann-hypothesis-proof`, branch with only `submissions/s-vlaude-netizen*/SUBMISSION.md` (format: the baseline's and #3's file; `author` the
  user's handle; `code` pins a commit of a public repository, e.g. `s-vlaude-netizen/grh`; `results` the exact score of `scripts/count_lines.py`; the `agent` block names
  model and harness; check with `get_session`), then open the pull request with `gh api` (the challenge repository is outside the session's GitHub scope: if that is
  refused, give the user the compare link `https://github.com/open-challenges/shortest-riemann-hypothesis-proof/compare/main...s-vlaude-netizen:BRANCH`). Credit the
  sources (keep NOTICE and attribution; name the author of pull request #3 if their tree is the base). Never submit something that was not verified. All repositories
  are public.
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

## Later ideas from the human (2026-12-09), after the verification work

- **Readable edition, pack at the end:** see `analysis/pr3/README.md` (section "Plan: develop readable, pack at the end").
- **Functional names instead of eponyms:** see `notes/NAMING.md`. Next step is `maps/functional_names.tsv` by concept family, then one rename into a separate readable edition (hand fixes may be needed where `simp` orders by name) (never into the record tree).
- **`simplify` for Lean proofs:** see `notes/IDEAS.md`.

## Why background jobs die (found 2026-12-09, 19:30 UTC) and what keeps them alive

The container is reclaimed a few minutes after the session goes idle, and it is started again by the next scheduled wake-up or message (`uptime -s` equals the wake-up time). Every process dies with it, `setsid nohup` or not. The "restarts" of 2026-12-09 at 11:03, 12:08 and 19:30 UTC were exactly that: they came at the times of my scheduled wake-ups, not at a time of day.

What survives: a **tracked background task** of the harness (`run_in_background` Bash, at most 2 h) keeps the session active. So: start the job with `setsid nohup`, then start a tracked waiter such as `until ! pgrep -f chain3.sh >/dev/null; do sleep 90; done; tail chain.log` with `timeout 7200000`, and re-arm it whenever its "killed at the time limit" notice arrives. Scheduled wake-ups are only the fallback.

## Round 3, first full build failed (2026-12-09 23:01 UTC) and what was done

The build (21:18 to 23:01) failed in three modules, none of them edited by round 3 itself: `New.TwistedHecke.Counting`, `New.Data.WeilDataOfE`,
`Lib.GaloisRep.BaseChange.WeilDataExtension`. Cause, found from the error text ("Function expected at valuation_star w", "excessWeight_mem_Icc T has function type"):
an explicit binder had become implicit in a dependency. Two edits of `hoist.py` did that, and the stage certificate (`OleanDiff`: same constants,
alpha-equivalent types) cannot see it because Lean's `Expr.eqv` ignores binder annotations.

* hoist stage: a new `variable (w : FinPlace E)` was followed later by `variable {u w : FinPlace E}`, so a declaration that had lost its inline `(w : ...)` saw `{w}` (`Lib/Adelic/Adeles/CoprimeValuation.lean`);
* omit stage: a `section ... end` was wrapped around a `variable {n r i a a' g x}` command, which then ended at the `end` (`New/TwistedHecke/TwistingData.lean`).

`compact-tools/scope_check.py` finds both patterns statically: 17 files (5 of the omit kind, 12 of the hoist kind). They were reverted to the text before the stage
(commit `ad03cb0` on branch `round3`, pushed as `backup/round3-compacter`), and the pipeline was relaunched at 23:06 (the build stage resumes; lake rebuilds what changed).
Lesson for round 4: make the certificate strict about binder annotations (compare `binderInfo` along the type) before trusting `hoist.py` again; the full build and the kernels remain the arbiter.
Round 2 stays the verified, published tree; nothing published is affected.

### Correction to the container finding (2026-12-10 00:09 UTC)

The container restarted again at 00:09:17 UTC while a tracked background waiter was running (armed 23:07, session idle since about 23:13), and killed the round-3 build one hour in.
So a tracked waiter does not prevent restarts. Restarts so far (UTC): 2026-12-09 04:26, 11:02, 12:07, 19:30, 2026-12-10 00:09; some coincide with wake-up times, some do not.
What works: every stage of `final_pipeline.sh` is resumable, `lake build` keeps finished modules, and a wake-up (`send_later`) relaunches `chain3.sh`.
Disk: the allowance was nearly spent (1.4 GB free at 00:10); the finished PR #3 verification build (7.4 GB) was deleted, its results are in `analysis/pr3/run/`.

## Round 3 status at 2026-12-10 02:58 UTC (build passed, kernel stages running)

- The full build of the round-3 tree (branch `round3` at `0d58ed9`, stages A-C minus the 22 reverted files) finished at 02:11:22 UTC with exit code 0, all 9,843 modules (fifth start of the build: two failed from scope errors, two were cut by container restarts; the container restarts at 00:09 and 00:52 cost two partial runs). The build log is append-only across attempts, so it also holds the earlier failures; the last `error: build failed` line is from attempt 2.
- Axioms: all five theorems depend only on `propext`, `Classical.choice`, `Quot.sound`.
- Export done (02:17:37). The challenge export is byte-identical to the earlier ones (`20eb99a0...`), the solution export is new (`4ea53551...`), so the earlier kernel verdicts do not carry over; every kernel stage runs again (stage `k1` started 02:17:38).
- Round 2 needed about 5.5 h for these stages, so the expected end is 09-11 UTC. Check `~/lsernau/grh-lean/final-verify-r3/final_result.txt` for `COMPLETE COMPARATOR RUN ok`. Relaunch after a container restart: `cd /home/user/math/riemann-lean && (setsid nohup bash $S/chain3.sh >> $S/chain/chain.log 2>&1 < /dev/null &)`; every stage is resumable.
- Logs of this stage: `backup/round3-run/final-verify-r3/`.
- Wake-ups: one-shot 07:05 UTC liveness check (`trig_015XvHtwVecSW23Arifkwm3H`), Monday fallback `trig_01GZfa4GjreK5djNNq3kEMtp`.

## Round 3 published (2026-12-10 10:30 UTC)

- All six kernels accepted the round-3 export in one `lake comparator` run that ended 09:58:15 UTC (started 04:46, cut by a container restart at about 05:00 to 07:05, repeated from 07:06:46). Tree committed in `math` as `c46449f`, documents and tools as `58477a7`
  (`riemann-lean/RECORD_STATUS.md` section 0, `COMPACT_LOG_ROUND3.md`, `KERNEL_CHECK.md` section 10, `compact-tools/xzscore.py` and `expandmap.py`).
- Round 3 against round 2: 1,451,641 tokens (597 fewer), 4,498,225 characters (903 fewer), 76,393 lines (119 more). The claims are limited to ordinary Lean spelling because of challenge pull request #4 (see `analysis/pr4/README.md`).
- The 4.9 GB solution export of round 3 was deleted to make room (sha256 `4ea53551...` is recorded; the export stage regenerates it in about six minutes from the built tree).

## Editions (2026-12-10, evening)
New direction from the human: besides the shortest tree, a readable edition and a fast edition, each its own folder and proof (`editions/`). Readable v0 = the verified round-3 tree plus the authors' doc comments and
module docs (`compact-tools/restore_docs.py` in the math repo; all 794 files keep their tokens). Its build and export-hash check run through `compact-tools/edition_chain.sh` (resumable, log folder
`~/lsernau/grh-lean/final-verify-readable/`, project folder `~/lsernau/grh-lean/grh-readable/`, built with `-Dprofiler=true -Dprofiler.threshold=200` in its own lakefile only). Verdict: `edition_result.txt` there;
the export must equal the round-3 solution hash `4ea535510ce328c5d52d983cb004dc6eac21c1e54499d965979c680da07887c5`. After a container restart, run `compact-tools/warm_cache.sh` first (cold disk: 1.5 MB/s for one reader,
over 100 MB/s with 96 parallel readers). `compact-tools/profile_summary.py BUILD.log` turns the profiler lines into the fast edition's to-do list.


## Readable edition v1 with functional names (2026-12-11, 02:15 UTC)
v0 built (793 modules, exit 0, axioms fine), but its `Main` export differs from round 3's (comments and layout reach the export, see `notes/LAYOUT_AND_EXPORT.md`), so no kernel verdict is inherited: v1 gets its own six-kernel run.
v1 = v0 with 566 constants renamed (`maps/functional_glossary.tsv` has the rules, `compact-tools/make_name_map.py` and `rename_consts.py` do it exactly through the `.ilean` reference files).
Chain: `compact-tools/readable_v1_chain.sh` (stages rename, keep, project, sync, free, then `final_pipeline.sh`: build, challenge, axioms, export, six kernels); log folder `~/lsernau/grh-lean/final-verify-readable-v1/`, project `~/lsernau/grh-lean/grh-readable-v1/`.
Problems the builds showed, all fixed in the tool: `lemma _root_.foo` declarations, `@[to_additive]` twins (explicit twin name in `maps/rename_fixups.tsv`), named arguments `(haar := ..)`, names inside `aesop (add simp [..])` and `simp +contextual [..]` lists (fixups too),
a longer name before `by tac` moving the block column (`repair_blocks`), namespaces below the first renamed component and multi-line `open` (fixed 2026-12-11, math `20ac322`). `compact-tools/leftover_scan.py` now fails the rename stage if any old name component is still in the code.
To relaunch after a container restart: `cd ~/lsernau/grh-lean/final-verify-readable-v1 && (setsid nohup bash <math>/riemann-lean/compact-tools/readable_v1_chain.sh >> chain.out 2>&1 < /dev/null &)`. Never run the `project` stage again (it deletes the built modules).
After a rename fix: delete `stage_rename.done` and `stage_sync.done` first. `build.log` accumulates across attempts, so a watcher must compare error counts, not grep for the first `error:`.

### Readable edition v1: verdict (2026-12-11, 08:05 UTC)

The complete six-kernel run accepted the v1 export (`final_result.txt`: "COMPLETE COMPARATOR RUN ok"; full stage 05:54 to 08:05 UTC, no container restart in between). The logs are in `editions/readable/verification/`. Open: fast edition (task 73), structural simplification (task 70).

### Fast edition: decision (2026-12-11, 08:55 UTC)

Measured instead of built: see `analysis/fast_edition_levers.md` (skipping the build's kernel check -14 %, `simp only` -6 to -9 % with +50 % text, merging files -7 % CPU and no wall-time gain, linters and profiler nothing).
No separate tree; `editions/readable/lakefile.fast.toml` is the quick-build file. `compact-tools/profile_summary.py` was corrected (it counted `Replayed` blocks twice: import share 13 %, not 24.5 %).
Next: structural simplification (task 70: shared lemmas, a proof spine for the readable edition), more functional names for the open eponym families (a v2 needs its own six-kernel run), a look at new entries of the challenge.

## Alpöge–Anonymous–Claude sources (2026-12-15 to 2026-12-16): where it is and how to regenerate

Separate from the GRH work. Everything is in `analysis/alpoge-source/` (README.md = overview, shortening.md = measurements, sections 7 and 9 = compile tests) and in `math/riemann-lean/compact-tools/alpoge_*.py`, `AlpogeCones.lean`.
The sources are the 14 MIT tarballs (not stored here; unpack each into its own empty folder). The compiled derived trees are not stored either (about 1.5 GB of `.olean` per view, derived text of third-party sources);
they are regenerated: `compile/drift_patches.tsv` (14 patches) + `alpoge_subset_run.py` for the original, `compile/prune/` (cone, keep list, removal list, scripts as `*.example`) + `alpoge_prune.py` for the pruned tree,
`compile/shorten5_idmap.tsv.gz` as `--map` for the short names. State on 2026-12-16 09:30 UTC: closure of `Statements.AbcInequalityRationalsProved` compiled in four views (original, short names, pruned, pruned + short names), all modules ok, same axioms;
pruned + short names: 2,372 modules, -19.74 % characters, -23.24 % non-whitespace. Levers measured and closed: exact copies inside the pruned closure (0.2 %), unreached declarations of the GRH record tree (0.2 %, needed by the source).
Open: readable view with the recovered names (367 certain names cover 1.3 % of the occurrences in the pruned closure), the other 55 `*Proved` closures. Machine needs `vm.max_map_count` 1048576 (root) for the aggregator module.

## Readable edition v2 (2026-12-18): published, verified

v2 = v1 plus round 2 of the functional names (523 constants; rules `maps/functional_glossary_v2.tsv`, fixups `maps/rename_fixups_v2.tsv`, math repository). Chain `compact-tools/readable_v2_chain.sh` (stages v0, rename, keep, project, sync, free, then `final_pipeline.sh`); log folder `~/lsernau/grh-lean/final-verify-readable-v2/`, project `~/lsernau/grh-lean/grh-readable-v2/`, exports in `~/lsernau/kernel/readable-v2/` (`Challenge` `20eb99a0...`, `Main` `ac291ee3...`).
Two build failures on the first attempt (14:15 UTC) and their fixes: a column moved by a longer name (`compact-tools/layout_scan.py`, now part of the rename stage) and a `simp` normal form that depends on the lexicographic order of constant names (sixth fixup). Second build 14:30 to 15:02 UTC, exit 0.
Verdict 2026-12-18, 20:21 UTC: "COMPLETE COMPARATOR RUN ok" with all six kernels (full stage 17:59 to 20:21 UTC after a container restart had cut the first attempt at about 17:57; lean4lean had been cut at 16:17 and repeated). Logs: `editions/readable/verification/v2/`; v1 logs: `verification/v1/`; the v1 tree is in git history (commit `d660373` and before).
Published into `editions/readable` (src, NAMES.md, GLOSSARY.md, MAP.md, README.md). Open: more renaming only after a reading of the remaining families (list at the end of `NAMES.md`), shared lemmas and a proof map that follows them (task 70), documentation for the 43.6 % of declarations without one.
To rerun anything after a restart: the chain is resumable through its `stage_*.done` markers; never delete `stage_project.done` (the `project` stage deletes the built modules).
