# Fast edition: what lowers the build time, measured (2026-12-11)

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
| `debug.skipKernelTC` (the build skips its own kernel check) | ZeroTerm alone, runs interleaved | 31.5 s and 32.4 s against 36.4 s and 37.6 s: **-14 %** |
| `simp` to `simp only` | `simp_only_fix.py` splices Lean's own `simp?` suggestions into a module, what does not compile is reverted | ZeroTerm: 88 call sites, 62 edits kept, 34 s to 32 s (-6 %), text +51 %. HeckeValueHeight: 46 call sites, 31 edits kept, 75 s to 68 s (-9 %), text +54 % |
| merging files | `merge_plan.py`: list-scheduling model on 4 cores, fed with the times of the v0 build | 303 files (groups of up to 90 s of body time): CPU -7.1 %, wall time unchanged; 159 files: CPU -9.5 %, wall +43 %; 48 files: CPU -11.7 %, wall +153 %. The import is 13 % of the CPU time, that is the ceiling, and fewer, larger modules make the schedule worse |
| fewer Mathlib imports in the two base files | not measured | lookups of instances and simp lemmas are indexed, so the size of the environment matters mainly through the import (13 %) |

## Decision

No separate fast tree. The levers add up to about -25 % of the CPU time at best, and three of them cost what this repository stands for: `debug.skipKernelTC` makes the build check nothing itself (the six kernels check the export afterwards),
`simp only` makes the text half as long again, and merged files cannot be read. A new tree would also need its own run of the six kernels (about 5 hours).

Offered instead: [`../editions/readable/lakefile.fast.toml`](../editions/readable/lakefile.fast.toml), the same sources with `debug.skipKernelTC = true`, for building while reading or editing: `lake -f lakefile.fast.toml build`.
Measured on two modules, and then in a full build (2026-12-13, `compact-tools/bench_builds.sh`, 4 cores, the two builds one after the other with the page cache warmed before each, nothing else running; [`bench_builds_result.txt`](bench_builds_result.txt)): the fast file 83 min 0 s, `lakefile.toml` 94 min 10 s (12 % less wall time), 794 modules each, and the 794 `.olean` files of the two builds are byte-identical. Two builds on one machine are not a controlled experiment, so read the 12 % as about 10 to 14 %, in line with the 14 % per module. The verdict of the six kernels was made with `lakefile.toml`, and a build with the fast file is no evidence for anything.

The one large lever is less proof work, because the time is proportional to what is elaborated (12,719 `simp`, 4,590 `simpa`, 2,711 `grind` calls): shared lemmas that replace repeated steps help the length, the reading and the build time at once.
For an entry of the challenge, whose build is limited to 280 minutes on 4 cores, the same option in the entry's lakefile would save about 14 % of the build while the kernels still replay everything; whether the rules let an entry set it has not been checked.

## Tools

`compact-tools/merge_plan.py`, `compact-tools/simp_only_fix.py`, `compact-tools/bench_options.sh`, `compact-tools/profile_summary.py` (corrected: it counted the `Replayed` blocks of a log twice before 2026-12-11).
