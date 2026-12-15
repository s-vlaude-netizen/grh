# Equivalence moves between proof texts: what was used and what each gave

Written 2026-12-13, on the question of 2026-12-09 whether there are *equivalence transformations between proofs* (`notes/IDEAS.md`, "A `simplify` for Lean proofs").
A **move** turns the text of one proof into another that proves the same statements. Lean decides whether a move was valid: the build, the axiom check, the export and
the six kernels. Measures: non-whitespace characters (c), Lean tokens (t) and xz size of the comment-free text. Yields are those of the logs `COMPACT_LOG.md`,
`COMPACT_LOG_ROUND2.md` and `COMPACT_LOG_ROUND3.md` in `riemann-lean/` of the `math` repository.

## 1. Re-encodings: invertible, so they change the layout or spelling and not the content

| move | used by | what it changes |
|---|---|---|
| shorten identifiers to one or two letters, alias library theorems | pull requests #3 and #4 | characters about -27 %, xz size about -0.3 % |
| pack tactics and lines up to 100 columns, `fun` to `λ`, `;` between tactics | leaderboard first place, #3, #4 | the challenge's line score only |
| merge files | #3 | import lines and file count |
| respell keywords as single characters through macro or parser tables | #4 and the same author's later branch | lines -40 %, xz size -0.09 % |

Each of these is undone by a table or a formatter, so none of them is a shorter proof. They are what a line-score entry consists of, and they are why `compact-tools/xzscore.py` and the token score exist.

## 2. Information-reducing moves: valid when Lean accepts, found by tools

| round | move | yield |
|---|---|---|
| 1 | drop a namespace prefix that the file has already opened; one `noncomputable section` instead of a modifier per definition; drop a final `end` | 8,220 c (0.18 %) |
| 2 | seven proof bodies that use existing Mathlib lemmas (taken from Astra's edition) | 1,731 c |
| 2 | deletions that the linter reports: unused `simp` arguments, `<;>` where `;` does, tactics that never run, `attribute [-simp]` erasures that do nothing | 643 c |
| 2 | project imports that provide nothing the module refers to | 1,171 c |
| 2 | `by exact e` to `e`, unused `open` names, superfluous `noncomputable` | 255 c |
| 3 | three shorter proofs from another edition, binder hoisting into `variable`, shared `omit`/`include` prefixes | 597 t (0.04 %) |

Tried and gave nothing (or could not be used): replacing whole proofs or `have` blocks by one `grind`/`simp`/`omega`/`aesop` call (about 500 trials, 0 accepted; a later pilot projects 0.04 %);
`exact?` against Mathlib on 570 theorems (0 hits); a shape matcher over Mathlib statements (144 proposals, none unified); repeated proof fragments (16 tokens or more, three times or more: 0.9 % of the text, nothing
usable); deleting declarations that no proof term uses (165 declarations, 192 lines: the source needs them to elaborate, and the deletion build failed).
The clone survey of 2026-12-15 (`analysis/clones.md`) adds: no exact block of two or more lines occurs twice in the declarations; one pair of near-copy declarations (68 tokens); exact binder runs
that recur are worth at most 0.38 %; 370 theorem pairs where one conclusion is an instance of the other, and none of the 288 variants `B := A ..` compiles.
How a move is tested (test-driven): the passing test is the build, the axiom check and `lake comparator` on the unchanged `Challenge` statements; the cheap form is a single-module compile in a private trial file.

## 3. Moves that change the argument

A different proof of a lemma, a generalisation that merges two lemmas, another route past a whole tower. This is the only class that can lower the xz size materially, and no search here does it.
`analysis/outline.md` shows where it would pay: the declarations with a short statement and a large tower (`sphericalCompat_of_split`, `integral_forms_long`, `exists_isFitFamily`).

## 4. What a `simplify` is, then

A local search over the moves of class 2 with a cost (tokens or xz size) and Lean as the judge; the rounds above are that search, run by hand-written passes. It has run dry on this proof:
after round 3 a pass gives at most 0.05 % and every batch of moves needs a full verification of about 7 hours here. What remains is class 3.
