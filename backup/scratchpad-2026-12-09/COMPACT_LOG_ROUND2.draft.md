# Second round of shortening, 2026-12-09

What was done to `grh-record-src/` after the first round (`COMPACT_LOG.md`), what it saved, what did not work, and what the checking covers. Numbers are non-whitespace
characters with comments blanked (the project's measure, `compact-tools/compare_editions.py`), unless stated otherwise.

**Result.** {{TREE_COUNT}} characters, against 4,502,928 after round 1: {{SAVED_TOTAL}} fewer ({{SAVED_PCT}}). Against the authors' compact edition (4,511,148):
{{VS_AUTHORS}} fewer ({{VS_AUTHORS_PCT}}). By the token score (`compact-tools/tokenscore.py`; a `;` is not counted, so a line break in its place does not change it; `RECORD_STATUS.md` section 2b):
{{OWN_TOKENS}} tokens, against {{R1_TOK}} after round 1 ({{R2_REMOVED_TOK}} fewer) and {{AUTH_TOK}} in the authors' edition. This is still the same proof: the same 794 files, the same
declarations, the same five statements. Only proof bodies, `open`/`import` lines and attribute lines were edited.

## 1. Rules of this round

The owner asked on 2026-12-09 to use ideas from shorter entries "on top" of what was done, and then (twice) to go with my recommendation and to simplify the proof where
possible. The recommendation was **content ideas only**: shortening that a reader would call a simplification of the text (using an existing Mathlib lemma, dropping
what nothing uses, a shorter way to say the same tactic). Not done, and not to be done under this rule, as in round 1: renaming identifiers to shorter ones, merging files,
packing code onto long lines, replacing `fun` by `λ` or `↦` by `=>` (or the reverse).

## 2. Ideas taken from other editions

| edition | idea | used? |
|---|---|---|
| Astra (`ellazhangca/grh-lean-astra` `a57c374`) | seven proof bodies shortened by hand: `MvPolynomial.pderiv_comm`, `Ideal.card_primesOverFinset_le_finrank` (twice), a character's `isIntegral_character`, two endgame proofs (`grw`, `linear_combination`, one `simp ... at ... ⊢` instead of a chain of `have`s) | yes, 1,731 characters |
| leaderboard #1 (`user8485720/grh-golf-entry` `0640434`) | none that changes the text's content: `λ` for `fun`, `;` between tactics, long lines | no (rule) |
| open pull request #3 (same repository, `18efe4c`) | renaming 9,704 identifiers, aliasing 1,585 Mathlib theorems, merging 792 files into 270, packing lines | no (rule) |
| pull request #14 of `lsernau/grh-lean` (opened 2026-12-08) | none: it only adds a CI workflow | - |

## 3. What shortened the text

All edits were tried with Lean first: the edited module is compiled as the real module in a private source tree, and the constants it declares are compared with the ones of the
previous verified build (`compact-tools/OleanDiff.lean`: the same constants, alpha-equivalent types, equal values for all non-theorems). Section 6a of `COMPACT_LOG.md` says what that
certificate cannot see (simp sets, instances, notations, attribute registrations); the edits below were chosen so that this matters as little as possible (only `local` attributes,
no `open` removal in a file with `export`, no `open` of a namespace whose scoped notation the file uses). The full rebuild of the whole tree is the real test (section 6).

| step | what | files | characters |
|---|---|---:|---:|
| Astra's seven edits | section 2 | 6 | 1,731 |
| lint-driven deletions | the verified build's linter warnings: unused `simp` arguments, `<;>` where `;` does, tactics that are never executed, `attribute [-simp]` erasures that did nothing; 44 of 109 planned edits accepted | 42 | 643 |
| unused project imports | 30 of 33 planned `import` lines, in 23 modules: no declaration of the module refers to anything that only that import provides (`compact-tools/ImportScan.lean`, `imports.py`) | 21 | 1,171 |
| wrappers, `open`s, `noncomputable` (`lintfix.py` passes 2 to 5) | 4 `by exact e` to `e`, 1 `simp only` to `simp`, 3 unused `open` names and 1 unused `local` attribute item, 2 `noncomputable section` lines and 10 `noncomputable` modifiers that the build shows to be superfluous; 21 of 178 planned edits accepted (pass 2 was stopped after 46 of 202 files, its yield was too low: 7 edits, 64 characters) | 19 | 255 |
| library substitutions | see section 5 | 0 | 0 |
| **total** | | | **{{SAVED_TOTAL}}** |

## 4. Tools (all in `compact-tools/`)

* `lintfix.py`: reads the warnings of a verified build log and turns them into edits; `pass2` mode: `by exact e` to `e`, `by rfl` to `rfl`, `by apply f` to `f`, `simp only [..]` to `simp [..]`,
  a one-line `have h : T := v` that is used once replaced by `v` at the use, unused `open` names and unused `local` attribute items; every kind is group-tested (all edits of a file at once, then halves) with
  the isolated compile and the certificate; accepted edits only.
* `ImportScan.lean`, `imports.py`: which direct imports of a module provide nothing that the module uses and are not needed for the modules downstream (a global check of providers).
* `scoped_tokens.py`, `ScopedInfo.lean`: the scoped notations of every namespace, the 389 namespaces with scoped entries and the 16,893 `rfl` theorem names of the build, so that `open NS` and local simp items are kept where a file depends on them without naming them.
* `NcInfo.lean`, `NcDefs.lean`: which modules of the build have a constant marked noncomputable, and which of those definitions Lean can compile after all; `lintfix.py` drops a `noncomputable section` or modifier only where this says it is superfluous.
* `deadchain.py`: declarations that nothing mentions (none).
* `FuzzyMatch.lean`, `libhave.py`, `havescan.py`, `haveapply.py`, `UnusedArgs.lean`: the library-substitution experiments (section 5); `havescan.py` and `libhave.py` now read `lean --json` (`autohave_toy.lean` shows the
  difference). `autohave.py`, `cand_filter.py`, `autoapply.py`: the search for `have` blocks that one automation call closes, and the application of its hits to a copy of the tree (last bullet of section 5).
* `golf.py` (extended): library variants, pruning helpers. `final_pipeline.sh` (extended): `COMPACT_LOG_DIR` says where the results go, so that this round's logs (`compact-log/round2/`) do not overwrite those of round 1.

## 5. What gave nothing, and what went wrong

* **Library substitution of whole lemmas: 0 characters.** Round 1 ran `exact?` on 570 theorems of at least 150 characters (0 hits). Round 2 added a matcher that ranks all Mathlib and core
  theorems by the shape of their conclusion (variables, implicit and instance arguments and binder types erased; `compact-tools/FuzzyMatch.lean`), because `exact?` skips deprecated lemmas by
  design (`LibrarySearch.lean`: "Don't report deprecated lemmas") and I suspected that some of the shortcuts of the shorter entries are of that kind. It proposed 144 pairs; none of them survived the
  compiler: with the binder types erased the shape is too coarse, and every proposed replacement failed to unify with the project's statement. The corresponding search for single `have` steps
  (`havescan.py`, `libhave.py`) ran for 90 CPU minutes and reported nothing, **and that silence was an error of my tool, not a result**: Lean's text output prints messages of severity
  "information", which is what `exact?` and `trace` produce, without a position, so the scripts could not attribute them to a block and counted every block as a miss. I found this on 2026-12-09, after the
  figures of this log had been made; both scripts now read `lean --json`, which carries positions, and a toy file with a known hit confirms it. The corrected search is the last bullet of this section.
  A matcher that keeps the types, searches deprecated lemmas too and is run through `solveByElim` could still find something; I did not build it.
* **The first runs of the `open`/attribute pruning were wrong in three ways**, all found by rejected edits and all fixed before the numbers above were produced:
  (1) an `open` name written relative to a longer prefix (`Limits` for `CategoryTheory.Limits`) looked unused because it was compared with the full prefixes of the constants the proofs use
  (`golf.prune_spans` now compares with every dotted suffix); (2) `open NS` switches on scoped instances, notations and simp lemmas that no proof term mentions (`ComplexOrder` gives `ℂ` its
  order, `MatrixOrder` the matrices theirs, `Norms.*` the norms, `Sgn`, `MatMul`, `commutatorElement`, ...), so a namespace with scoped entries is never a candidate (`ScopedInfo.lean` lists the 389
  such namespaces in the build); (3) a local simp attribute item that names a theorem proved by `rfl` is used by `dsimp` without leaving its name in the proof term (`ScopedInfo.lean` lists
  16,893 such names). With these guards the pool of candidate characters shrank from 9,634 to 6,665 to 1,427, and acceptance went up.
* **`noncomputable section` is needed almost everywhere.** Round 1 replaced 462 `noncomputable` modifiers by one section line in 147 files. The 326 section lines of the tree are 6,520
  characters; `compact-tools/NcInfo.lean` reads from the build which modules have a constant marked noncomputable: 313 of the 326 modules have two or more, 10 exactly one (a modifier on that
  one definition would save 7 characters instead of 20, not pursued), and only 3 have none. Instead of compiling 326 files the section was dropped where the build proved it superfluous.
  The same file (`NcDefs.lean`) asks Lean whether each of the 2,194 definitions marked noncomputable can be compiled after all: 25 can, 10 of them carry an explicit modifier.
* **`fun x ↦ f x` to `f`**: 176 matches of the plain pattern, 44 after requiring that the lambda is the whole argument (284 characters).
* **`set_option` lines**: 38 candidates (1,823 characters), of which only the ones that do not merely silence warnings were tried; 0 of 8 were accepted.
* **Dead declarations: none.** `compact-tools/deadchain.py` (text only, a second run takes one second) takes the 8,726 `lemma`/`theorem`/`def`/`abbrev` declarations without an attribute and asks whether
  their name occurs anywhere outside declarations that are themselves dead (other declarations, `attribute [..]` commands, `simp [..]` lists). All of them do (the five main theorems of `Main.lean` are not counted).
  What round 1 found to be unused by the proof term are the attributed declarations (`@[simp]`, `rfl` lemmas) and the instances, which elaboration uses without naming them (`KERNEL_CHECK.md` section 5).
* **Deprecated names**: the verified build warns about 36 uses of 21 deprecated constants. In 25 of them the successor's name is shorter, by 40 characters in all (`Finset.sum_nonneg'` to `Finset.sum_nonneg`
  is one character, eight times); in the others it is longer (`SetLike.le_def` to `IsConcreteLE.le_iff`). The successor often has another type (the unprimed `Finset.sum_nonneg` wants a membership hypothesis the primed
  one did not), so a rename is not a drop-in: not pursued. The 132 warnings about the deprecated tactic `peel` offer `gconvert` or `congr!`, both longer.
* **Unused arguments**: `compact-tools/UnusedArgs.lean` reads the `.olean` files for leading binders of a theorem that occur neither in its conclusion, nor in a later binder, nor in the proof term: 18 binders in
  the whole tree, all of them instance arguments. Deleting one changes the statement of the theorem and so what every caller supplies.
* **Type ascriptions and `show`** (`scan_ascr`, `scan_show` in `lintfix.py`; written, not run): `have h : T := v` and `obtain pat : T := v` with a value that can stand without the expected type
  are 93 one-line sites (1,690 characters), standalone `show T` tactics 7 sites (246 characters). That is at most 0.04 % of the tree, and each accepted site would need a compile. Consecutive `rw`, `intro`,
  `simp only` or `unfold` lines that one call could take (`rw [A]` then `rw [B]` to `rw [A, B]`, which is exact), `rw .. at h` followed by `exact h`, `have` chains with `exact this`: 0 sites, the authors' campaign had taken them.
* **Unused section variables**: 245 named binders of `variable` commands never occur again in their file (340 characters in all, and a part of them only apparently, because the name is used in another binder of the same
  `variable` line).
* **One-line `have` used once** (`scan_inline` in `lintfix.py`: `have h := v` replaced by `v` at the single use): 62 sites in 56 files of the verified tree, at most 897 characters (0.02 %) if every one could be taken. Pass 2
  tried the sites of the 45 files it covered before it was stopped; none of its 7 accepted edits was of this kind. Not pursued further: the yield is too low for a compile per site, and any new edit would have needed a new full verification.

* **Replacing a long `have` block by one automation call (`compact-tools/autohave.py`, `cand_filter.py`, `autoapply.py`).** For every `have h : T := by <block>` of at least 60 characters whose
  type `T` is written out (an untyped `have m := by tac` has a metavariable for a goal, and `omega` "closes" it by assigning anything: those are left out) the block is replaced in a scratch copy of the file by
  `first | (omega; trace "HIT omega") | (simp; done; ...) | (norm_num; done; ...) | positivity | linarith | ring1 | tauto | simp_all | fun_prop | grind | aesop | exact?`, and Lean's messages say which alternative, if any,
  closes the goal. 368 blocks in 219 files, 93,928 characters in all (2.1 % of the tree: the upper bound of what this can touch). {{AUTOHAVE}}

## 6. Checking

{{SECTION6}}

## 7. Corrections to what I said earlier

* In the options I offered you before this round I wrote that packing lines with `;` and replacing `fun` by `λ` "changes only the challenge's line score, not the character count". That was
  wrong for `λ`: `fun` has three characters and `λ` one, so the swap would remove two non-whitespace characters at each of the 12,468 `fun` tokens of the tree, 24,936
  characters (0.55 %). It is not done here because it changes no content (the rule of this round), but it is the largest single lever there is, and the same holds for
  `lemma`/`theorem`, `↦`/`=>` and other synonyms: the figures of leaderboard entries that use them are not comparable with the figure of this tree.
