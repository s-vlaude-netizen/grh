# Independent check of challenge pull request #3

Entry: [open-challenges/shortest-riemann-hypothesis-proof#3](https://github.com/open-challenges/shortest-riemann-hypothesis-proof/pull/3) by user8485720, pinned commit `18efe4c`, claimed score 36,970 lines (tracks `rh` and `grh`).

The challenge's CI has not verified this entry (its author reports that the workflow fails at start-up). This page records an independent check with the challenge's own scripts. Details and the commands to repeat it are in [`analysis/pr3/README.md`](analysis/pr3/README.md).

## Verdict

**Static checks: pass. Build and kernel judge: running** (started 2026-12-09 15:09 UTC; the official count step passed: 36,970 lines in 271 files). A first attempt at 15:07 UTC stopped at the count step because my sandbox wrapper hid the source folder; that was a fault of the wrapper, not a result about the entry, and is fixed.

| Check | Result |
|---|---|
| PR changes only `submissions/user8485720/SUBMISSION.md` | yes |
| Pinned source equals the author's repository at `18efe4c` | yes |
| Official line count (`scripts/count_lines.py`) | 36,970, as claimed |
| Official flag scanner (`scripts/flags.py`) | no flags |
| `sorry`, `axiom` declarations, `native_decide`, `unsafe`, macros, `#eval`, `run_cmd` | none |
| NOTICE, LICENSE, attribution kept | yes |
| Build with `scripts/verify.py` (no network), time vs 280-minute limit, peak memory vs 16 GB | pending |
| Kernel replay of all entry constants, statements match, axioms only `propext`, `Classical.choice`, `Quot.sound` | pending |

This section will be replaced by the final result, whatever it is.
