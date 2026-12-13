# Structure of the proof: the route, and what needs what

Written by hand from [`../../analysis/cones.md`](../../analysis/cones.md), which is generated from the compiler's own references (declaration level, `compact-tools/Cones.lean`) on this verified edition, and from the authors' module docs. The numbers are source lines of declarations, doc comments included; they are not the challenge's line score.

## The route

1. **The inequality (⋆)** (`New.Main`). For admissible data with scales x and x₁, the product formula and height bounds for twisted volumes show that the normalised error of the weighted count of non-split primes ≡ 1 mod N₀ at x, minus that at x₁, plus a weight times the error over all classes at x₁, is at most x^(−1/2+O(ε)); a good x₁ gives the one-sided bound x^(8ε−1/2) for the error at x alone.
2. **Three theorems feed (⋆)** (`New.Endgame`): **A** `Data.short_forms`: projected Poincaré series of integral forms have small lifts and small index. **B** `Data.enough_forms`: few translates nearly span. **C** `Data.integral_forms_long`: a lower bound for the covolume of the lifts of an almost spanning family of small index. A and B are in `ShortAndEnough` (with the choice of the level prime N), C is in `LongForms`.
3. **From (⋆) to the result** (`New.Main`, `Main`): the one-sided bound; L(s,χ) ≠ 0 for Re s > 1/2 for every Dirichlet character χ of any modulus (s ≠ 1 if χ is principal); by the functional equation the non-trivial zeros of ζ and of all Dirichlet L-functions lie on Re s = 1/2.

## How much of the project each step reaches

| step | declarations | source lines | share of all 83,610 |
|---|---:|---:|---:|
| A | 6,391 | 34,135 | 41 % |
| B | 10,530 | 63,784 | 76 % |
| C | 11,930 | 77,896 | 93 % |
| (⋆) | 12,492 | 82,717 | 99 % |
| the five theorems of `Main` | 12,559 | 83,610 | 100 % |

## What the numbers say

* **Nothing separates.** C alone reaches 93 % of the lines the proof uses, B 76 %, A 41 %. The pieces are nested, not parallel strands that could be read or shortened one at a time.
* **B has no part of its own.** Only 2 declarations (27 lines) are reached by B and by neither A nor C. Everything B needs is also needed by A or C.
* **Used by all three (27,969 lines, 33.5 %):** the common core, mostly `Lib.DiscreteSeries` (4.0K lines), `Lib.Weil` (4.0K), `Lib.Adelic` (3.7K), `Lib.General` (2.8K), `Lib.ClassField` (2.8K), `New.RealPlace` (2.1K), `New.Filling` (1.7K), `Lib.CM` (1.1K), `Lib.GLn` (1.0K), `Lib.LocalGL` (0.9K).
* **Used by two (37,212 lines, 44.5 %), 90 % of it by B and C but not A (33,635 lines):** the arithmetic-geometry side, mostly `Lib.Shimura` (5.9K), `Lib.Cohomology` (5.3K), `New.Filling` (3.5K), `Lib.GaloisRep` (3.1K), `Lib.PadicHodge` (3.0K), `Lib.PadicComparison` (2.7K), `Lib.Weil` (1.9K), `New.Exchange` (1.7K) (the "shared" column of `analysis/cones.md` section 3 counts all three pairs).
* **Only C (14,868 lines, 17.8 %):** the Selmer, rows and lifts strand: `New.Selmer` (3.2K), `New.Rows` (2.3K), `New.Lift` (1.5K), `New.Exchange` (1.4K), `Lib.ClassField` (1.3K), `Lib.PadicHodge` (1.2K), `Lib.Cyclotomic` (0.7K). This is the largest piece that only one step uses.
* **Only A (2,589 lines, 3.1 %):** the Hecke and columns strand: `New.TwistedHecke` (1.1K), `New.Columns` (0.8K), `New.Seesaw` (0.4K).
* **Glue (71 declarations, 945 lines):** reached by (⋆) or `Main` only: `New.Endgame`, `New.Main`, `Lib.Analytic`, the statements.
* **Almost no dead code.** 165 project declarations (192 lines, 0.23 %) occur in no proof term: `rfl`-proved `@[simp]` lemmas, coercion instances and unread structure fields (`analysis/cones.md` section 6, list in `analysis/cones/unreached.tsv`). They work while elaborating: the deletion build of round 1 failed (`KERNEL_CHECK.md` section 5 in the `math` repository's `riemann-lean`), so they stay.
* **The libraries are about six times the project.** The proof reaches 100,791 Mathlib and 5,996 core declarations (about 538K source lines) next to the project's own 12,559 declarations (84K lines); `analysis/cones.md` section 4 has them by area.

## Where a mathematically shorter proof could come from

These are hypotheses to test by reading, not findings.

* The common core and the B-and-C side are 63K lines (74 %) of library-style developments (`Lib.*`, `New.Filling`). Are they proved in more generality than A, B and C need? `Lib.Shimura`, `Lib.Cohomology` and `Lib.Weil` are the largest. A specialisation shortens a development only where the specialised proof is shorter, which takes reading.
* The only-C strand (15K lines) is the largest piece that a single step needs; a simpler route to Theorem C pays in full, because nothing else uses it.
* B costs nothing beyond what A and C already need, so no saving lies there.
* How much of Mathlib the proof reaches (about 100K declarations in 4,416 of 8,624 modules) says how a port to another system would have to be sized (`notes/IDEAS.md`).
