# Independent check of challenge pull request #3

Entry: [open-challenges/shortest-riemann-hypothesis-proof#3](https://github.com/open-challenges/shortest-riemann-hypothesis-proof/pull/3) by user8485720, pinned commit `18efe4c`, claimed score 36,970 lines (tracks `rh` and `grh`).

The challenge's CI has not verified this entry (its author reports that the workflow fails at start-up). This page records an independent check with the challenge's own scripts. Details and the commands to repeat it are in [`analysis/pr3/README.md`](analysis/pr3/README.md).

## Verdict

**Verdict (2026-12-09, 18:14 UTC): accepted by the challenge's own verifier.** I ran `scripts/verify.py` locally, without network, on the pinned tree: it built the entry, exported its constants and replayed all 52,315 of them through Lean's kernel on top of the trusted Mathlib; the judge printed `ACCEPTED for #[rh, grh]`. Score 36,970 lines in 271 files, no flags; all five theorems proved with only `propext`, `Classical.choice` and `Quot.sound`. Build 139.2 min (CI limit 280 min), judge 45.5 min (replay 2,375 s), on 4 cores. I found no rule problem.

A first attempt at 15:07 UTC stopped at the count step because my sandbox wrapper hid the source folder; that was a fault of the wrapper, not a result about the entry, and is fixed.

| Check | Result |
|---|---|
| PR changes only `submissions/user8485720/SUBMISSION.md` | yes |
| Pinned source equals the author's repository at `18efe4c` | yes |
| Official line count (`scripts/count_lines.py`) | 36,970, as claimed |
| Official flag scanner (`scripts/flags.py`) | no flags |
| `sorry`, `axiom` declarations, `native_decide`, `unsafe`, macros, `#eval`, `run_cmd` | none |
| NOTICE, LICENSE, attribution kept | yes |
| Build with `scripts/verify.py` (no network), time vs 280-minute limit, peak memory vs 16 GB | built, 9,319 jobs, 0 errors (301 warnings); 139.2 min (limit 280). Biggest Lean process 8.8 GB RSS (includes memory-mapped library files); the run stayed inside a 10 GiB memory cgroup, so it fits 16 GB |
| Kernel replay of all entry constants, statements match, axioms only `propext`, `Classical.choice`, `Quot.sound` | all 52,315 constants accepted (45.5 min); the five theorem types equal the harness's statements (the judge's check); axioms: only the three standard ones |

## What this shows and what it does not

* **Shows:** by the challenge's own scripts, this entry builds from source in a sandbox without network inside the CI's time limit, every constant it defines passes the kernel, and its five theorem statements are the challenge's. It would score 36,970 lines on both tracks, against 49,372 for the merged leaderboard entry.
* **Does not show:** that the challenge's CI accepts it. The CI has not run for this entry, and the start-up failure its author reports (a workflow-policy matter in the repository) was neither tested nor touched. It is one run on one machine (4 cores, a 10 GiB memory limit on a 15 GB host, a build of the Mathlib pin `56a00585` made here), so the CI's hardware may give other timings.
* **Memory:** the sampler logged 30.7 GB as the sum over all Lean processes, but that adds the same memory-mapped library files once per process, so it does not measure real use. The biggest single process was 8.8 GB RSS.
* **The rules:** the official scanner found no flags, and a text search found no `sorry`, `unsafe`, `native_decide`, macros, `elab`, `#eval` or `run_cmd`. Whether maintainers like short aliases for Mathlib names is their call; the verifier accepts them because the statements are fixed.

Run log, verdict file and memory samples: [`analysis/pr3/run/`](analysis/pr3/run/) (`verify_entry.log`, `verdict.json`, `mem.log`).
