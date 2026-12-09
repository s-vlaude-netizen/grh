# Ideas for later

## A `simplify` for Lean proofs (asked 2026-12-09)

**The question.** Is there a tool, or could one be built, like SymPy's `simplify` for algebraic expressions, but for Lean: it takes a long Lean proof, searches for
equivalent but simpler expressions, and so shortens it? Or is that what Lean does internally anyway, so that its native functions could be used for it?

**Short answer.** There is no off-the-shelf tool that takes a finished Lean proof and returns a shorter one. Lean has the pieces, and this project already runs a
small version of it (rewrites that Lean itself checks). A real "simplify" is a search problem, not a rewriting system, but a local search with Lean as the judge
works and can be extended.

**Why it is not like SymPy.** SymPy rewrites an expression with identities to a cheaper expression that is *equal*. For a proof the only thing that has to stay
equal is the statement it proves (any proof of the statement will do), so the space to search is all proofs of that statement, not the rewrites of the one at hand.
There is no normal form and no confluence. What Lean does internally is the SymPy-like part, but on goals: `simp`, `norm_num`, `ring_nf`, `field_simp`, `grind`,
`omega` simplify propositions and terms while a proof is being built, which is how one call can replace a chain of steps. Nothing built in turns a finished proof
text into a shorter one.

**What exists** (from memory, not looked up today).
* In Lean and Mathlib: lints for removable things (unused variables, simp arguments, tactics, imports; `lake exe shake`, `#min_imports`), suggestion tactics
  (`simp?`, `aesop?`, `exact?`, `apply?`, `rw?`, `hint`, `try?`), automation (`grind`, `omega`, `aesop`), search by statement (Loogle, LeanSearch, Moogle),
  `lean-egg` (equality saturation for equational goals).
* Elsewhere: Metamath's `MINIMIZE_WITH` (tries earlier theorems at every step of a proof: the closest analogue), Isabelle's Sledgehammer minimiser; for finding
  abstractions in a pile of programs or proofs, library learning (Stitch, babble, DreamCoder), REFACTOR (extracting theorems from Metamath proofs) and
  LEGO-Prover (a growing lemma library).

**What this project has already** (`riemann-lean/compact-tools/`): lint-driven deletions, unused opens, imports and arguments, matching of statements against Mathlib
and core, extraction of repeated fragments into lemmas, binder hoisting, `omit` sectioning. Each candidate is compiled as the real module and its constants are
compared with the reference (`golf.whole_file_verify`, `olean_diff`), then the whole tree is rebuilt and replayed through six kernels. The yield is small (0.2 to
0.5 % of the characters), because the proof was compact already: that is the limit of local rewriting here.

**What could be new, in this order.**
1. *Term-level fingerprints.* One Lean pass over the environment that hashes elaborated types (up to alpha-equivalence) and proof terms with `Lean.Meta` (`inferType`,
   `isDefEq`, `Expr` hashing), to find duplicates, specialisations (a lemma whose type is an instance of another's) and statements already in Mathlib, even when they
   are written differently. This is what the textual shape matcher cannot see.
2. *Library learning on tactic syntax trees.* Dump the `Syntax` of every proof (parse only), run anti-unification (Stitch-style top-down search) to propose the
   abstraction, a shared lemma with parameters, that saves most under our measure; keep it only if it compiles and the statements stay identical. This is the
   "introduce theorems that are part of the way there and build on them" idea of the user, done by a machine.
3. *Phrasing table.* Validated rewrites between phrasings of a tactic step with their token costs, the cheapest chosen per site and checked by compile; plus the
   "one automation call instead of a block" pass at scale (`grind`, `omega`, `simp_all`, `aesop`, `try?`); the pilot here had a hit rate of zero.
4. *Strands and a map.* The dependency graph of the proof split into strands (one sub-problem each) as candidates for shared intermediate lemmas, and a readable map.

**Limits.** Every candidate needs a compile (1 to 8 minutes per file here), so cheap static filters must prune the search; and the gain depends on redundancy in the
text, of which this proof has little (measured).

## Proofs as equivalence classes (framing from the human, 2026-12-09)

Every shortening step is an equivalence transformation between proofs: the statement is fixed, and Lean's kernel checks that the new proof term has the same type. SymPy keeps an expression's value and searches for a cheaper form; here the statement is kept and the search is over proofs. Proofs of one statement are all equal (proof irrelevance), so there is more room than in algebra but no normal form to aim at, only search. A simplifier would be a set of rewrite moves (inline, extract a shared lemma, replace a manual proof by a Mathlib lemma, merge near-duplicates), each accepted only if Lean checks it and it is shorter. The round passes in `riemann-lean/compact-tools` are a first, crude version of this.
