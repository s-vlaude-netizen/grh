# Shortening the Alpöge–Anonymous–Claude sources: what the numbers say

Sections 1 to 6 and 8 are text-level measurements; sections 7 and 9 are compile tests of one import closure: original and short names (7), and with the declarations the statement does not reach removed (9).
Sources: the 14 MIT tarballs (SHA-256 checked), unpacked outside the repositories and not redistributed here. Tools (math repo,
`riemann-lean/compact-tools/`): `alpoge_shorten.py`, `alpoge_dead.py`, `alpoge_clones.py`, `alpoge_closure.py`, `alpoge_mirrorcheck.py`,
`alpoge_subset_run.py` (compile driver), `alpoge_diffviews.py` (compare two compile passes), `EnvComponents.lean`, `AlpogeCones.lean` (declaration cone), `alpoge_cones_report.py`, `alpoge_prune.py`, `alpoge_prune_fix.py`, `alpoge_invalidate.py` (section 9). Raw outputs are in this folder and in `compile/`.

## 1. Size

| | files | lines | characters |
|---|---:|---:|---:|
| as published (15 projects, each self-contained) | 100,481 | 14,689,412 | 751,357,492 |
| distinct file contents (61 % of the files are byte copies of a file in another project) | 39,600 | 6,044,132 | 315,497,891 (234,463,017 non-whitespace) |

The distinct text is the better measure of how much mathematics was written. Where it sits (share of all characters): declarations
94.8 % (92.0 % in declarations of at least 150 characters), `variable` 1.1 %, `open` 1.0 %, `namespace`/`end` 0.9 %, `import` 0.4 %,
`set_option` 0.1 %. Boilerplate is small, so merging files (the trick of the line-score entries) would gain almost nothing here.

## 2. Numbered identifiers and a shorter numbering

282,309 distinct numbered names, 6,466,176 occurrences = 45,263,232 characters (**14.3 % of all characters**). Embedded forms exist and must be
renamed with their parent: `to<id>` (19,597), `?<id>` (51), `'<id>` (49), `<id>_assoc` (31). Frequency-ordered renaming, saving counted on every occurrence:

| Scheme | Saves | Share of characters | Share of non-whitespace |
|---|---:|---:|---:|
| `w0`, `w1`, ... by decimal rank (keeps "numbers") | 14,155,707 | 4.5 % | 6.0 % |
| ASCII letters and digits, at least 2 characters, avoiding every token that could clash (final map `shorten5`, see below) | 29,075,716 | 9.2 % | 12.4 % |
| hard cap, every id one character | 38,797,056 | 12.3 % | |

With the ASCII scheme 52 % of the occurrences get 2 characters, 46 % get 3, 2 % get 4. The names a renaming must avoid: Lean keywords, all 42,400 tokens of at most
6 characters that occur in the corpus, 1,093 identifier-like syntax tokens read from Mathlib's and core's sources (`lean_tokens_excluded.txt`), and the 9,409 components of at most
6 characters of Mathlib's declaration names (`env_components_le6.txt`, from `EnvComponents.lean`): 10,190 extra tokens in all (`shorten_summary_v5.txt`; the map is
`compile/shorten5_idmap.tsv.gz`). The last group was found by a compile, not by reading: see section 7. Renaming changes no content: it is shortening in the sense of
the line-score entries, not a shorter proof. Section 7 measures the saving on one closure that was really compiled.

## 3. Dead modules: almost none

Modules not reachable by imports from the project's `Statements/*Proved*.lean` files: 154 of 100,481 files (0.2 %), 0.1 % of the characters;
142 distinct contents are unreachable in every project (440,958 characters). `project-zeros` has 117 of them, `project-zilber-pink` 21, the other
projects one or two. The authors' projects are already pruned at module level (`dead_summary.txt`, `dead_modules.tsv`).

## 4. Copies

* **Between files** (distinct contents, declaration blocks of at least 150 characters): exact copies could remove 23.5 M characters (7.45 %);
  11.0 M of that is one module existing in different versions in different projects, 12.4 M is under different module names (`shorten_summary.txt`).
  3,946 module names have several distinct contents (4,087 extra files, 30.9 M characters, 62 % of whose lines already occur in the first variant).
  That is redundancy of the release, not of any single project.
* **Inside a project** (what a project-level compaction could remove, bytes): 10.1 M of 793.7 M = **1.3 %** (0.2 % to 2.4 % per project), 57 % of it
  *private* lemmas pasted into several modules, for example `private lemma w885829 (A : Matrix (Fin g) (Fin g) ℝ) (hA : A.PosDef)`, 1,859
  characters, 11 times in project-01 and in project-03. Whole duplicate modules: none (24 k characters in project-06). By block size:
  3.1 M in blocks under 500 characters, 4.4 M under 2,000, 2.3 M under 10,000, 0.26 M above. These are upper bounds: a copy can be replaced
  by an import only if its namespace, `variable`, `open` and `omit` context agrees, which needs a compile.

## 5. How big is one proof? Import closure of every `*Proved.lean` file (56 files, 41 statements)

Smallest: `AbcInequalityRationalsProved` (project-11) with **2,511 modules, 327,076 lines, 17.1 M characters**; then `EffectiveRothProved` 2,564,
`MordellPlaneCurvesProved` 2,696, `EffectiveSubspaceProved` 2,716, `SkolemPositivityProved` 2,869 modules. Median 3,873 modules; largest
`ZilberPinkHeightsProvedC` / `ZilberPinkConjectureProvedC` with 12,525 / 12,518 modules and about 1.89 M lines (`closures.tsv`). For comparison the
compact GRH edition has 793 modules and 76 k lines.

## 6. Mirror and screenshot

* `github.com/Deicyde/alpoge-dec14` (tag `source-2026-12-12`) is an unmodified mirror of the MIT release, as its README says. Checked: all 100,526
  files under `Arithmetic/` equal the unpacked tarballs by git blob id (nothing different, nothing missing, no clashes between archives);
  `tarballs.sha256` equals the MIT list; only `.gitattributes`, `README.md` and `tarballs.sha256` are extra. Its README dates the files: 7 Dec
  statements without proofs, 12 Dec proofs sent to Sutherland, posted as received.
* The screenshot fragment (a number-field / `Fact p.Prime` setting with thresholds `l T s δ : ℝ`) is from `P/M01690.lean` (present in: project-01 project-02 project-03 project-04 project-05 project-06 project-07 project-08 project-09 project-10 project-11 project-12 project-13 project-zilber-pink ).
  What it shows: the declarations the authors wrote (`def w516496`, `theorem w201001`, also `private theorem w046215`) and their own types (`v129527`,
  `w158898`) are numbered; binders (`p K m r l T s δ`), Mathlib names (`Submodule.span`, `Submodule.mem_iInf`, `Fact`, `Iff.rfl`) and tactics are not;
  there are no docstrings. That is a renaming of the project's global declarations and a removal of comments. It makes the code hard to read, which is a fair
  complaint. Why it was done (hiding, shrinking, anonymising) is not visible in any file.

## 7. Compile test: the closure of `Statements.AbcInequalityRationalsProved` (project-11), original and with short names

An earlier version of this file said the closure could not be built here (an extrapolated 20 GB of Lake output). It can: plain `lean` without Lake writes about
0.9 MB per module (`.olean` and `.ilean`). Only `lean` ran on the sources (no lakefile, no `#eval`, `run_cmd`, `initialize`, `unsafe`: `hygiene.txt`), module by module in import order
(`alpoge_subset_run.py`, 3 jobs, about 80 to 100 minutes per full pass). Toolchain Lean v4.35.0 with Mathlib `56a00585`, which is **newer than the authors' pin** (Lean v4.34.1, Mathlib `d13f23b7`).

**Result with the original names.** All 2,511 modules (324,575 lines) compile: 0 errors, 0 `sorry`, 431 warnings. An incremental and a from-scratch pass agree on every module
(`compile/abc_orig_incremental_summary.tsv`, `compile/abc_orig_clean_summary.tsv`). Lean's own kernel checked every declaration while compiling; no second kernel was run on this closure.
`#print axioms` on the three constants that tie the statement to the proof (`w072955.w765667 : AbcInequalityRationals.Statement`, `w072955.w685450`, `w072955.w118672`) lists
only `propext`, `Classical.choice`, `Quot.sound` (`compile/abc_axioms_incremental.txt`). The statement, in the authors' words, is
`AbcInequality : ∀ n, NaturalInequalityAt (1/(n+1)) (tower 3 (12*n+90))`; I did not audit whether it formalises the abc conjecture faithfully, and this test says nothing about the other 14 projects.

**The text does not compile unmodified on this Mathlib.** `compile/drift_patches.tsv` has 14 exact text replacements in 11 modules; the driver applies them before any renaming:
API changes (`MemLp.indicator` now needs a null-measurable set: M66885, M65247; `PadicInt` subring membership: M05734; one `omega` step: M68527; `PMF` uniform measure → `Measure.uniformOfFinset`: M27058),
instance-resolution and elaboration order (M21004, M87757: the decidability instance for a finite `∀` is passed explicitly; M76029: two restructured steps), set literals continued on a line
left of the opening brace that no longer parse (M06764, M51803; `alpoge_fixbraces.py`), and one whitespace patch (M48633, see below). Three modules also need larger resource limits
(`maxHeartbeats` 1,600,000, `synthInstance.maxHeartbeats` 200,000; limits cannot make a wrong proof pass). The aggregator `P.M95433` imports about 2,393 project modules on top of
Mathlib and needs the Linux limit `vm.max_map_count` raised from 65,530 to 1,048,576 (root; `compile/MAP_COUNT_NOTE.md`), otherwise `INTERNAL PANIC: out of memory`.
What I can say is therefore: the closure compiles with these patches on this Mathlib. I cannot say anything about the authors' pin, and I do not claim an independent confirmation of the proof.

**The same closure with short names.** Every numbered id (441,331 occurrences in these modules) replaced by its name from the `shorten5` map: all 2,511 modules compile, 0 errors, 431 warnings;
module by module the status, the error count, the warning count and the `sorry` count equal the original's (`compile/diffviews_orig_vs_short.txt`: "passes agree on every module"), and the three
constants above (now `Wg6.bi7`, `Wg6.dmJ`, `Wg6.Dp`) depend on the same three axioms (`compile/abc_axioms_short.txt`). Measured on the compiled trees:

| | original | short names | saved |
|---|---:|---:|---:|
| characters | 17,117,383 | 15,120,124 | 1,997,259 (11.67 %) |
| non-whitespace characters | 12,866,092 | 10,868,833 | 1,997,259 (15.52 %) |
| lines | 324,575 | 324,575 | 0 |

(The saving is higher than the corpus-wide 9.2 % because this closure has more ids per character.) The summed per-module times of the two passes differ (17,292 s against 13,783 s), but the passes ran under different machine
load, so I draw no speed conclusion. Two things went wrong on the way; both are why a renamed tree must be compiled before anyone relies on it:

1. **Name clashes.** In the first attempt P.M01694 failed with `Ambiguous term btw`: the renamed declaration `ba.btw` and Mathlib's root alias `Btw.btw` (from `export Btw (btw)`) both matched after `open ba`.
   Name resolution adds namespace and alias candidates, so a short name equal to *any component* of an existing declaration name can become ambiguous. 295 of the first map's names collided that way
   (`fz`, `ls`, `ns`, `so`, `xn`, `CG`, `EQ`, ...); 793 modules were blocked behind the failure (`compile/abc_short_attempt1_summary.tsv`, `compile/abc_short_attempt1_M01694_error.log`). The final map avoids all 9,409 components
   of at most 6 characters of Mathlib's declaration names. This list is only valid for the Mathlib it was read from.
2. **Layout.** Lean's parser is column-sensitive, and shorter names move everything to their right on the line. In P.M48633 an argument `(p := p)` stood on the line after `using`, 1 column to the right of the start of the
   tactic block (23 against 22), behind a padded 7-character name. With a 3-character name it stood left of that column, the parser no longer took it as an argument of the helper theorem but of the enclosing
   `fun`, and the error read "Invalid argument name `p` for function" (`compile/abc_short_attempt2_M48633_error.log`). Four more spaces fix it and change nothing in the original (the five modules affected, M48633 and the four that import it, were rebuilt in both views with the final patch file; the other 2,506 results stand).
   The other 2,510 modules showed no such case, but nothing guarantees it for the rest of the corpus.

Reproduce (paths are placeholders; `run.sh` is a clean-environment wrapper around the `lean` binary, `leanpath.txt` the Mathlib library path of a built project):
`python3 -I alpoge_subset_run.py --runner run.sh --lean $TC/bin/lean --leanpath-file leanpath.txt --proj project-11 --roots ex10,ex11 --out OUT --jobs 3 --lean-opt=-DmaxHeartbeats=1600000 --lean-opt=-DsynthInstance.maxHeartbeats=200000 --patches compile/drift_patches.tsv [--map idmap.tsv] Statements.AbcInequalityRationalsProved`
(`--map` selects the short view; `*.example` scripts in `compile/` show the memory fence and the raised map count). Compare two passes with `alpoge_diffviews.py A_OUT B_OUT`.

## 8. What this says about shortening

The mechanical levers are the renaming (9 to 12 % of the characters, 11.7 % measured on one compiled closure, content unchanged), declarations the statement does not reach
(13.2 % of the characters of that closure are in unreached declarations, 9.2 % removed and compiled, section 9), copies inside projects (at most 1.3 %, not tried) and dead modules (0.1 %).
Renaming and removal together: 19.7 % of the characters and 23.2 % of the non-whitespace characters of the closure, compiled in both views (section 9). None of them is a shorter argument:
a proof that is really shorter has to come from the arguments themselves, for example the master theorem of the abc proof (README section 8).

## 9. Dead declarations: what the abc closure does not reach, removed and compiled (2026-12-16)

**Question.** The three constants that tie the statement to its proof (section 7) have a proof term. Which declarations of the 2,511 modules does that term never mention, directly or through other constants?
`AlpogeCones.lean` imports the compiled closure, takes those three constants as roots, follows the constants in types and values the way `#print axioms` does, and groups constants into declarations
(the nearest name prefix that has a source range in the same module). `alpoge_cones_report.py` turns the result into characters (`compile/prune/cones_abc_orig.tsv.gz`):

| | declarations | share of the characters |
|---|---:|---:|
| reached by the proof term | 34,282 | 83.0 % |
| not reached | 4,873 (4,818 ordinary, 55 meta code) | 13.2 % |
| rest (headers, `open`, `variable`, notation, constants without a range) | | 3.7 % |

Of the 4,818 ordinary unreached declarations 3,326 are theorems, 549 defs, 134 structures, 35 lemmas, 80 abbrevs, 28 instances, 5 classes, 2 inductive types and 659 other kinds. 241 of the 2,511 modules contain only unreached declarations (9.7 % of the characters). **Unreached is not the same as removable**: a `simp` lemma, an instance, an attribute, a notation or a name still written in an
unused simp argument can matter while elaborating without showing up in any proof term. `alpoge_prune.py` therefore keeps unreached declarations that carry an attribute or are an instance, class, abbrev, macro, syntax or notation (130),
that another kept declaration refers to (references among unreached declarations are in the cone file), and whose numbered id is still written in the text that remains (619, a conservative text rule that keeps more than needed).
Everything else goes, together with the `omit ... in` / `open ... in` lines above it, and modules that end up empty are dropped, with their importers' `import` lines replaced by what the dropped module re-exported.
Then the compiler decides: prune, compile (`alpoge_subset_run.py`), read the errors (`alpoge_prune_fix.py`: unknown name, invalid field of a removed definition, a numbered id in the message), restore the declaration, repeat
(`alpoge_invalidate.py` deletes only the results of changed modules and their importers; `compile/prune/prune_loop_log.txt`). 44 declarations had to come back (`compile/prune/keep_declarations.txt`; 22 of them in earlier trial loops with older versions of the tool).

**Result.** Compiled closure of `Statements.AbcInequalityRationalsProved`, original names and short names (the section 7 map applied to the pruned text), same toolchain, Mathlib and patches as in section 7:

| | original (section 7) | pruned | pruned + short names |
|---|---:|---:|---:|
| modules | 2,511 | 2,372 | 2,372 |
| lines | 324,575 | 297,318 (-8.40 %) | 297,318 (-8.40 %) |
| characters | 17,117,383 | 15,546,733 (-9.18 %) | 13,739,062 (-19.74 %) |
| non-whitespace characters | 12,866,092 | 11,683,654 (-9.19 %) | 9,875,983 (-23.24 %) |
| compile result | 2,511 ok, 431 warnings | 2,372 ok, 0 errors, 363 warnings, 0 `sorry` | 2,372 ok, 0 errors, 363 warnings, 0 `sorry` |

Removed: 2,315 declarations (2,019 theorems, 288 defs, 8 inductive types; `compile/prune/removed_ranges.tsv`: module, first line, last line, kind, name; the line numbers refer to the patched original text).
1,006 of them (12,604 lines) are all the declarations of 128 modules, which are dropped as files (`dropped_modules.txt`); 1,309 (10,822 lines) are single declarations cut out of 201 other modules. Eleven more modules
were imported by nothing any more after that and are not written (`orphan_modules.txt`), which makes 139 modules fewer. The two statement files
(`Statements/AbcInequalityRationals.lean`, `Statements/AbcInequalityRationalsProved.lean`) are byte-identical to the original. Pruned and pruned + short names agree module by module in status, error, warning and `sorry`
counts (`compile/prune/diffviews_pruned_vs_short.txt`), and the three constants (`w072955.w765667 : AbcInequalityRationals.Statement`, `w072955.w685450`, `w072955.w118672`; now `Wg6.bi7`, `Wg6.dmJ`, `Wg6.Dp`)
depend on `propext`, `Classical.choice`, `Quot.sound` only in both (`compile/prune/axioms_pruned.txt`). The tool is deterministic: three different Python hash seeds give the same tree, byte for byte the tree that was compiled.

Three things went wrong on the way:

1. **`import all X` is not a duplicate of `public import X`.** The first versions of the tool dropped the second line when a module had both, and so hid the private declarations of X from the importer. Three modules
   (P.M22769, P.M30539, P.M95866) failed with "Invalid field ...: the environment does not contain ..."; the fix script could not explain them because the missing name is private (`_private.<Module>.0.` in front), so it now matches
   private names without that prefix and only in their own module. The cure was in the tool: the line stays when it differs in the `all` flag.
2. **Order of iteration.** The text rule is a fixpoint that is not monotone (a kept declaration makes other declarations with the same numbered id look alive), so it depended on the order in which Python iterated a set.
   One run kept 1,741 outer declarations, another 1,807. The loops now run in sorted order. The earlier iterations of the loop (which ran in random order) are why `prune_loop_log.txt` shows kept counts that wander.
3. **Structure fields and `omit ... in`.** Fields of a structure have their own one-line source ranges inside the structure's range; removing them alone breaks the structure, and a dangling `omit h in` line above a removed
   theorem gives `end X` errors. Both are now part of the outer declaration.

**Limits.** This is one closure (project-11, the smallest of 56) and compiles with the patches and the newer Mathlib of section 7; I cannot say anything about the authors' pin. Lean's own kernel checked every declaration while
compiling; I ran no second kernel on this closure, and I did not audit whether the formal statement says what the abc conjecture says. The removal list is exact with respect to the compile, not minimal: the text rule keeps declarations
that may be removable, and declarations kept for their attributes were not tried one by one. That the files carry declarations the statement does not use says something about the files (lemmas written on the way, for several results of one project),
nothing about anyone's intent, and says nothing about whether the other 55 closures behave alike.

Reproduce (paths are placeholders; `compile/prune/*.example` are the scripts used, with their paths, memory fence and raised map count):
1. `lean --tstack=1000000 --run AlpogeCones.lean cones.tsv Statements.AbcInequalityRationalsProved P,Q,Statements` with `LEAN_PATH` = Mathlib and the built original closure (`run_cones.sh.example`; `ulimit -s unlimited`).
2. `python3 -I alpoge_prune.py cones.tsv SRC OUT_ROOT --proj project-11 --lakefile LAKEFILE.toml --keep compile/prune/keep_declarations.txt --root Statements.AbcInequalityRationalsProved`, where SRC is the patched original text (the `src` folder of the section 7 pass).
3. `alpoge_subset_run.py --roots OUT_ROOT --proj project-11 [--map idmap.tsv] ... Statements.AbcInequalityRationalsProved` as in section 7 (`run_pass.sh.example`), then `alpoge_diffviews.py`.
