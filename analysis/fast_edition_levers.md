# Fast edition: what lowers the build time, measured (2026-12-11, work in progress)

Reference: the build of the readable edition v0 (794 modules, `-Dprofiler=true`, 4 vCPUs): two attempts of 45 and 62 minutes of wall time; the per-module "Built" times sum to 23,018 s.
The 4 vCPUs behave like about 2.2 cores: the module `Lib/Weil/MixedModel/ZeroTerm` takes 34 s alone and 65 s inside the build.

## Where the time goes

Sum of the cumulative profiling blocks of the 794 modules (inclusive, so the categories overlap; shares of the 23,018 s):
`simp` 42.5 %, typeclass inference 39.1 %, tactic execution 18.1 %, import 15.7 % (12.5 % without two cold-cache modules), kernel type checking 11.6 %,
interpretation 9.9 % (Mathlib's own tactics, run by the interpreter), elaboration 6.2 %, `grind` 5.1 %, `aesop` 2.4 %, olean serialization 0.8 %, linting 0.5 %.
78 % of the time lies in steps below 200 ms, the slowest declaration takes 52 s. Call sites in the tree: 12,719 `simp`, 4,590 `simpa`, 2,042 `simp_all`, 2,711 `grind`, 1,258 `aesop`, 1,165 `fun_prop`, only 61 `simp only`.

## Levers

| lever | how it was measured | result |
|---|---|---|
| linters off (`-Dlinter.all=false`) | one module alone, `bench_options.sh` | ZeroTerm 33.1 s and 36.2 s against 34.5 s: nothing (linting is 0.5 % of the time) |
| profiler flags on | the same | 34.3 s against 34.5 s: nothing, the profile builds are valid timing runs |
| merging files | `merge_plan.py`: list-scheduling model on 4 cores, fed with the times of the v0 build | 303 files (groups of up to 90 s of body time): CPU -7.1 %, wall time unchanged; 159 files: CPU -9.5 %, wall +43 %; 48 files: CPU -11.7 %, wall +153 %. The import is 13 % of the CPU time, that is the ceiling, and fewer, larger modules make the schedule worse |
| `simp` to `simp only` | `simp_only_fix.py` on ZeroTerm: Lean's own `simp?` suggestions are spliced in, what does not compile is reverted | 88 call sites, 71 suggestions, 62 kept (9 reverted after errors): 34 s to 32 s (-6 %, one run), text +51 % (26,094 to 39,431 characters) |

Still to measure: the second heavy module for `simp only`, and `debug.skipKernelTC` (the build would skip its own kernel check; the proof is checked afterwards by six kernels, but a build that checks nothing is not what this repository stands for, so this is a measurement only).

## Tools

`compact-tools/merge_plan.py`, `compact-tools/simp_only_fix.py`, `compact-tools/bench_options.sh`, `compact-tools/profile_summary.py` (corrected: it counted the `Replayed` blocks of a log twice before 2026-12-11).
