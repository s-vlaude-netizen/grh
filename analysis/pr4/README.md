# Challenge pull request #4: static checks and what it does to the measures

State of 2026-12-10 10:30 UTC. Source: `SUBMISSION.md` of the pull request (head `ed378b5`) and the pinned tree of its author's repository (commit `e933b40`, folder `src`).
**Not built or judged by us**: everything below is static. Nothing here says that the entry verifies.

* Claim: 25,643 lines on both tracks. The challenge's scorer (`scripts/count_lines.py` at `c656ca4`) gives 25,643 for the pinned `src` (271 files, 637 lines of code, 308 of them over 100 characters). The challenge's `scripts/flags.py` finds nothing.
* By its own text the proof scripts are those of pull request #3, token for token; what changed is the spelling. A prelude (`src/b.lean`) extends Lean's parsers: about 250 keywords and symbols get a second, one-character spelling (some stand for several
  tokens, such as `by simp [ * ]`), 2,343 constants get a one-character `notation`, 424 theorems a short `alias`. The map is `maps/keywords.tsv` of the entry's repository (3,075 lines: 2,343 constants, 424 aliases, 246 keywords or symbols, 14 terms, the rest `by` with
  the keyword of its only tactic).
* Rules (`PROBLEM.md`): "macros, tactics and other metaprograms written out in your files are fine"; "no proof or code stored as data and turned into Lean at build time". The prelude registers its parsers from a table of keyword strings. Whether that is within the rule is for the
  maintainers; the entry's own text doubts it for another of its branches.

## What the respelling does to the measures (against pull request #3)

| measure | pull request #3 | pull request #4 | pull request #4, keywords written out again |
|---|---:|---:|---:|
| challenge score (lines) | 36,970 | 25,643 (-31 %) | |
| non-whitespace characters (comments blanked) | 3,287,304 | 2,372,699 (-28 %) | 2,899,863 |
| tokens (`tokenscore.py`) | 1,465,727 | 1,149,146 (-22 %) | 1,563,804 (+6.7 %) |
| xz bytes of the comment-free text, white space normalised (`xzscore.py`) | 1,365,024 | 1,360,460 (-0.33 %) | 1,401,068 (+2.6 %) |

The token score counted a character that stands for `by simp [ * ]` as one token, and Python's `\w` glued Cyrillic characters to the names next to them, so a respelling lowered the count without shortening the proof. The compressed size hardly moves under a respelling
(the tables are part of the text and are paid for), but it does shorten names: pull request #3 renamed 9,704 identifiers and is 3.2 % under the authors' edition. `compact-tools/expandmap.py` (in `math`) writes a respelled tree out again from the entry's own map.

To verify it with the challenge's own verifier: `compact-tools/verify_entry.sh ENTRY_SRC WORK` of the `math` repository (about 3 hours on 4 cores for pull request #3; the CI limit is 280 minutes).
