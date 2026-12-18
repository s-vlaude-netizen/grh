# Human contributions

The Lean work in this repository and in `s-vlaude-netizen/math` (`riemann-lean/`) was carried out by Claude (Claude Code), directed by the repository owner. This file lists the ideas, decisions and rules that came from the human, with the date each was given (UTC). It includes these but is not limited to them: many smaller steering remarks are left out.

The source is the session transcript; the wording is paraphrased unless quoted.

## Direction and goals

| Date | Contribution |
|---|---|
| 2026-11-27 | Start the Lean thread: find, compile and keep the Lean proof of the Riemann hypothesis (Alpöge/Anthropic) in a subfolder. |
| 2026-11-28 | Question whether Mathlib's definition of the Riemann hypothesis is the one mathematicians accept; ask for a separate read of the project's own `Statements.lean`. |
| 2026-12-06 | "Can u close kernel caveat uncertainty? Can u compact the proof further?" and "Do it. All of it. Now. Including second independent kernel for check": independent kernels and the compaction programme. |
| 2026-12-07 | Ask whether the tree is smaller than any other version and whether a new record is possible; push the work to GitHub so it is not lost. |
| 2026-12-08 | Promote a new shortest proof in the README *with the date found*, since it is only the shortest as of that date. |
| 2026-12-09 | Enter the challenge "Shortest Riemann Hypothesis Proof"; fork it; use the public `grh` repo as workspace and data dump. |
| 2026-12-13 | The aim is a human-readable proof that is mathematically shorter, not only shorter in spelling; the challenge's pull requests may serve as a basis, and notes on the structure should help both people and models to understand the proof and then shorten it. |
| 2026-12-13 | Cross-check the proof outside Lean (port to Rocq, formerly Coq, or another system) to make sure no systematic Lean flaw was exploited (`notes/IDEAS.md`). |
| 2026-12-15 | Ask whether software-engineering methods, such as finding repeated patterns or exact line sequences to pull out into a function or lemma, have shortened the proof, and to try more in that direction (`analysis/clones.md`). |

## Rules for what counts as shorter

| Date | Contribution |
|---|---|
| 2026-12-07 | Using existing Mathlib lemmas and theorems is legitimate; putting everything on one line by removing line breaks is not. The record needs a better formulation than a line count. These became the "own rules" (content edits only). |
| 2026-12-08 | Ideas found in other, shorter editions may be adopted and combined on top of our own. |
| 2026-12-15 | Think of the work as test-driven development: the passing test is the proof compiling with the unchanged Riemann hypothesis statement, and the proof is refactored to be shorter while that test stays green. |
| 2026-12-09 | Simplify the proof where possible; extract repeated functions; split strands into intermediate lemmas, classes or theorems; aim at a short, simple proof with only the essential structure, for human understanding. Generalization is a later, separate thread. |
| 2026-12-09 | Work on a readable form: expand the shortest (renamed, packed) proofs back to a clear structure with meaningful names, simplify there, and apply the packing and renaming tricks only at submission. |

## Measures and analysis

| Date | Contribution |
|---|---|
| 2026-12-09 | "Add a metric with which u can call out the cheaters": led to the token score (`compact-tools/tokenscore.py`), which renaming and line packing cannot move. |
| 2026-12-09 | Separate layout variants that follow each leaderboard's rules, in addition to the own-rules tree. |
| 2026-12-09 | Independently verify open pull request #3 (36,970 lines) against Lean and the challenge rules, report anything wrong, and otherwise build on it; record the verdict in the markdown files as a contribution to the community. |
| 2026-12-09 | A "simplify" for Lean proofs, like SymPy's for algebra (`notes/IDEAS.md`). |
| 2026-12-09 | Noticed that a packed or expanded tree must itself be compile-checked, not only the tree it came from: every artifact we claim gets its own run. Recorded as the verification table in `analysis/pr3/README.md`. |
| 2026-12-09 | This file: record which ideas came from the human. |

## Understanding and naming

| Date | Contribution |
|---|---|
| 2026-12-09 | Functional names instead of eponyms: name each definition and theorem after what it is or states (for example the reciprocal-power sum for the zeta function, "zeros on the critical line" for the Riemann hypothesis), keep the historical name as an alias, and check that each name is true. Developed in `notes/NAMING.md`. |
| 2026-12-10 | Besides the shortest edition, build two more, each in its own folder with its own complete and checked proof: one for maximum human understanding and one for low compile time (`editions/`). Aim for understanding and compile time, not only for the fewest characters. A proof that another party has already verified needs no check from us. |
| 2026-12-10 | Functional names help human understanding, so they belong in the same proof as the documentation: the readable edition carries both, and only the fast edition stays separate. |

## Engineering practice

| Date | Contribution |
|---|---|
| 2026-12-04 | Keep the downloaded Lean toolchain and Mathlib from being lost with the container. |
| 2026-12-07 | Do not hard-code paths; use `~` or relative paths so tools work on any machine. |
| 2026-12-09 | Push work to a GitHub branch early, as backup against container loss. |
| 2026-12-09 | Retry runs killed by container restarts during American daytime. |
| 2026-12-09 | Token budgeting: let work run on hardware while idle, wake up after each 5-hour reset (from 11:02), and fall back to Monday when the weekly limit is near. |
| 2026-12-09 | Permission to open the challenge pull request directly once a candidate is verified. |
| 2026-12-15 | Asked for functional names for the numbered (`w…`) identifiers of the published Alpöge–Anonymous–Claude Lean sources, supplied the MIT source link and, when the post could not be fetched, a screenshot of the claim; asked for a short public comment that sticks to what can be shown. (`analysis/alpoge-source/`) |
| 2026-12-15 | Hypothesis that the numbering of the Alpöge–Anonymous–Claude sources is a shortening step with a translation table, like the table in their own shortened proof; asked to keep remapping the numbered names in 5-hour rounds and to give a postable summary built on the names recovered from the authors' own files. |
| 2026-12-15 | Asked to shorten the new (Alpöge–Anonymous–Claude) proofs, starting from shorter numbers for the numbered names, and to find more levers like that, kept apart from the work on the Riemann-hypothesis proof; supplied a second screenshot arguing deliberate obfuscation and the link to an unofficial mirror of the sources. (`analysis/alpoge-source/shortening.md`) |
| 2026-12-18 | Asked to keep simplifying the Riemann-hypothesis proof and to use more of our own functional names. Led to the readable edition v2 (round 2 of the renaming: Hecke operator, Weil representation, Tate module, Hodge filtration, Bessel; 523 constants; `editions/readable`, verified with all six kernels). |
