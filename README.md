# grh

GRH-only project focused on achieving the #1 shortest-proof position across all leaderboards.

This repository is an open workspace for the Lean proof of the Riemann Hypothesis and of the Generalized Riemann Hypothesis for Dirichlet L-functions
(the challenge [Shortest Riemann Hypothesis Proof](https://github.com/open-challenges/shortest-riemann-hypothesis-proof)). It holds data dumps, analyses of
other entries, and variants of the proof laid out for the challenge's line score. The own-rules shortening of the proof (no renaming, no merging of files, no
line packing: fewer characters and fewer Lean tokens, plus notes that help to read it) lives in
[s-vlaude-netizen/math](https://github.com/s-vlaude-netizen/math), folder `riemann-lean/`.

## Contents

* `analysis/pr3/`: an independent check of the challenge's pull request #3 (36,970 lines): what was checked, what the numbers are, the scripts.

Everything here was made with Claude Code; nothing in it is submitted to the challenge unless a file says so.

- [`VERIFICATION_PR3.md`](VERIFICATION_PR3.md): independent check of challenge pull request #3.
- [`HUMAN_CONTRIBUTIONS.md`](HUMAN_CONTRIBUTIONS.md): ideas and decisions that came from the human.
- [`notes/NAMING.md`](notes/NAMING.md): functional names instead of eponyms (scheme, headline statements, census in `analysis/naming/`).
- [`AGENT_BRIEFING.md`](AGENT_BRIEFING.md): one-file hand-over for another agent that attempts the challenge (state of play, what to reuse, what did not pay, pitfalls).
