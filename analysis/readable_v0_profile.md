# Build profile of the readable edition, docs-only stage (v0)

Made with `compact-tools/profile_summary.py` from the log of `edition_chain.sh` (`-Dprofiler=true -Dprofiler.threshold=200`, warm file cache, 4 cores, 2026-12-10/11). Input for the fast edition.
Reading: the sums are lower bounds (only entries above 200 ms are logged); the 794 modules each import Mathlib parts again, which is a quarter of the CPU time, so fewer, larger files would save most of that; kernel type checking is 10.8 %, `simp` 10.3 %; no single declaration dominates (largest 83 s).

modules built: 794, sum of Built times: 23018 s (383.6 min); import: 5633 s (24.5 % of it)
profiled entries above the threshold: 8466, 6749 s (29.3 % of the build time)

| kind | entries | seconds | share of build |
|---|---:|---:|---:|
| type checking | 2406 | 2483 | 10.8 % |
| simp | 3256 | 2382 | 10.3 % |
| elaboration | 479 | 361 | 1.6 % |
| typeclass inference | 798 | 311 | 1.3 % |
| tactic rewriteSeq | 187 | 244 | 1.1 % |
| interpretation | 262 | 195 | 0.8 % |
| grind | 260 | 168 | 0.7 % |
| tactic refine | 169 | 152 | 0.7 % |
| aesop | 159 | 69 | 0.3 % |
| tactic obtain | 73 | 58 | 0.3 % |
| ring | 1 | 51 | 0.2 % |
| tactic apply | 21 | 38 | 0.2 % |

| declaration (file:line) | seconds |
|---|---:|
| src/Lib/Adelic/CuspForms/RealConvolution.lean:137 | 82.8 |
| src/New/Rows/HeckeValueHeight.lean:84 | 51.4 |
| src/Lib/PadicComparison/Crystalline/CrystallineClasses.lean:121 | 37.7 |
| src/Lib/General/Algebra/CechDescent.lean:128 | 37.6 |
| src/Lib/SiegelWeil/SingularForms/SingularForms.lean:134 | 35.1 |
| src/Lib/DiscreteSeries/Theta/LocalThetaCorrespondence.lean:47 | 30.0 |
| src/Lib/Adelic/CuspForms/ClassReps.lean:20 | 29.7 |
| src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean:60 | 29.0 |
| src/Lib/PadicComparison/HodgeTate/GaloisWeight.lean:16 | 28.5 |
| src/New/Exchange/GridParameters.lean:124 | 27.5 |
| src/Lib/Cohomology/PointClass/LinePointClass.lean:42 | 26.4 |
| src/Lib/LocalGL/Green/LabelIdempotents.lean:22 | 25.8 |

| module file | profiled seconds | Built seconds |
|---|---:|---:|
| src/Lib/Adelic/CuspForms/RealConvolution.lean | 110 | 69 |
| src/Lib/Cohomology/Etale/Functoriality.lean | 106 | 46 |
| src/New/Exchange/GridParameters.lean | 89 | 150 |
| src/Lib/Weil/MixedModel/ZeroTerm.lean | 85 | 65 |
| src/Lib/General/Algebra/CechDescent.lean | 83 | 54 |
| src/New/Rows/HeckeValueHeight.lean | 69 | 120 |
| src/Lib/Cohomology/ProjectiveLine/NormalizationPullback.lean | 68 | 96 |
| src/Lib/DiscreteSeries/Bruhat/BigCell.lean | 66 | 61 |
| src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean | 63 | 52 |
| src/Lib/PadicComparison/CrystallineFrobenius/CrystallineCohomology.lean | 63 | 81 |
| src/Lib/PadicComparison/Crystalline/CrystallineClasses.lean | 63 | 139 |
| src/New/Seesaw/NamesAtSplitLevel.lean | 63 | 95 |
