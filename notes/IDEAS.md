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

**The moves used so far, with their yields:** `notes/EQUIVALENCES.md`.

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

## Cross-check outside Lean (asked 2026-12-13)

**The question.** Port the proof to Rocq (the proof assistant formerly called Coq), or check it in some other independent system, to make sure no systematic bug in Lean was exploited.

**What is covered already.** Every constant of the solution is replayed by six kernels (nanoda 0.4.33, nanoda_bin 0.4.19, con-ron, con-leche, lean4lean, Lean's own), written independently of each other, and the axioms are only `propext`, `Classical.choice` and `Quot.sound`. An implementation bug in one kernel would have to be present in all six in the same way. The six check the same type theory (definitional proof irrelevance, `Quot`, structure eta, literals), so a flaw of the theory itself would not show.

**Why not a source port.** The proof is about 76,000 lines on top of Mathlib, and Rocq has no library of that depth (adeles, class field theory, unitary groups, Hodge theory); a port would be a new formalisation.

**Measured size of what the proof uses (2026-12-13, `analysis/cones.md`).** The closure of the five theorems has 207,884 kernel constants (the kernels replay 204,704 declarations of the export; the difference is how the two count inductive blocks and generated names). In source terms the proof reaches 12,559 declarations of the project (84K lines), about 100,800 Mathlib declarations (511K lines, in 4,416 of Mathlib's 8,624 modules) and about 6,000 core declarations (27K lines): about 119,000 declarations and 620,000 source lines in all, not the 2.3 million lines of Mathlib. 80 % of the constants have universe parameters; there are 2,419 inductive types, 545 recursors and 4 `Quot` constants. A source port of the used part would be sized in the tens of millions of tokens (a rough estimate: about 15 tokens per line gives 9 million for one pass, and repair rounds multiply that by 5 to 10); an earlier estimate of hundreds of millions was too high.

**Routes to study first** (task in the session list; a short report in `notes/` should say for each what it rules out and what it does not):
1. Translate the exported kernel terms (`lean4export`, about 205,000 declarations) into another checker: Rocq, or a logical framework such as Dedukti/Lambdapi, or Metamath Zero. Find out which Lean features have no counterpart there (proof irrelevance, `Quot`, literals) and how existing translators treat them.
2. Read the consistency results for Lean's type theory (Carneiro, *The Type Theory of Lean*; the lean4lean project) and state exactly what they cover.
3. The statement side, separately: `Statements.lean` imports only Mathlib; a human should compare Mathlib's definition of `RiemannHypothesis` with the textbook statement.
