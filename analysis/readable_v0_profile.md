# Build profile of the readable edition, docs-only stage (v0)

Made with `compact-tools/profile_summary.py` from the log of `edition_chain.sh` (`-Dprofiler=true -Dprofiler.threshold=200`, warm file cache except for two modules, 4 cores, 2026-12-10/11). Input for the fast edition.
**Corrected 2026-12-11:** the first version of this page counted the `Replayed` blocks of the log (modules built in the first of two attempts) a second time and so gave the import a share of 24.5 %; the tool skips them now.
Reading: the sums are lower bounds (only entries above 200 ms are logged, 78 % of the build time lies below that); the 794 modules each import Mathlib again, 3,625 s in all, 752 s of it in the two modules that ran with a cold
disk cache, so a warm build spends about 12.5 % of its CPU time on imports. Kernel type checking is 8.8 %, `simp` 6.8 %, no declaration takes longer than 52 s. The consequence for merging files is in
[`fast_edition_levers.md`](fast_edition_levers.md).

modules built: 794, sum of Built times: 23018 s (383.6 min); import: 3625 s (15.7 % of it)
profiled entries above the threshold: 6103, 4973 s (21.6 % of the build time)

| kind | entries | seconds | share of build |
|---|---:|---:|---:|
| type checking | 1904 | 2025 | 8.8 % |
| simp | 2148 | 1564 | 6.8 % |
| elaboration | 365 | 266 | 1.2 % |
| typeclass inference | 582 | 223 | 1.0 % |
| tactic rewriteSeq | 145 | 191 | 0.8 % |
| interpretation | 190 | 130 | 0.6 % |
| grind | 174 | 109 | 0.5 % |
| tactic refine | 125 | 107 | 0.5 % |
| tactic obtain | 64 | 55 | 0.2 % |
| ring | 1 | 51 | 0.2 % |
| aesop | 99 | 44 | 0.2 % |
| tactic apply | 16 | 27 | 0.1 % |

| declaration (file:line) | seconds |
|---|---:|
| src/New/Rows/HeckeValueHeight.lean:84 | 51.4 |
| src/Lib/Adelic/CuspForms/RealConvolution.lean:137 | 41.4 |
| src/Lib/PadicComparison/Crystalline/CrystallineClasses.lean:121 | 37.7 |
| src/Lib/SiegelWeil/SingularForms/SingularForms.lean:134 | 35.1 |
| src/Lib/Adelic/CuspForms/ClassReps.lean:20 | 29.7 |
| src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean:60 | 29.0 |
| src/Lib/PadicComparison/HodgeTate/GaloisWeight.lean:16 | 28.5 |
| src/New/Exchange/GridParameters.lean:124 | 27.5 |
| src/Lib/Cohomology/PointClass/LinePointClass.lean:42 | 26.4 |
| src/New/Exchange/GridParameters.lean:165 | 24.0 |
| src/Lib/PadicComparison/CrystallineFrobenius/CrystallineCohomology.lean:218 | 21.2 |
| src/New/Exchange/GridParameters.lean:176 | 21.1 |

| module file | profiled seconds | Built seconds |
|---|---:|---:|
| src/New/Exchange/GridParameters.lean | 89 | 150 |
| src/New/Rows/HeckeValueHeight.lean | 69 | 120 |
| src/Lib/Cohomology/ProjectiveLine/NormalizationPullback.lean | 68 | 96 |
| src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean | 63 | 52 |
| src/Lib/PadicComparison/CrystallineFrobenius/CrystallineCohomology.lean | 63 | 81 |
| src/Lib/PadicComparison/Crystalline/CrystallineClasses.lean | 63 | 139 |
| src/New/Seesaw/NamesAtSplitLevel.lean | 63 | 95 |
| src/Lib/Adelic/CuspForms/RealConvolution.lean | 55 | 69 |
| src/Lib/PadicComparison/HodgeTate/HodgeTateMap.lean | 55 | 65 |
| src/Lib/Cohomology/Etale/Functoriality.lean | 53 | 46 |
| src/Lib/SiegelWeil/SingularForms/SingularForms.lean | 45 | 55 |
| src/Lib/Weil/MixedModel/ZeroTerm.lean | 42 | 65 |
