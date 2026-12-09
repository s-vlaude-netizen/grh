# Record status of `grh-record-src/`, with date and time

**Status as of {{NOW}}.** A claim of "shortest" is a statement about the world on a given day. It can stop being true without any file in this
repository changing. So every number here carries its date, section 7 says how to renew it, and the claim should not be quoted later without renewing it.
Nothing was submitted to any challenge, leaderboard or journal, and nobody was contacted.

## 1. What is claimed, and what is not

**Claimed.** Two statements, each with its own measure (section 2 and 2b give numbers and method). The tree is `riemann-lean/grh-record-src/src`, 794 files (the 794th, `Statements.lean`, is supplied by the challenge and not counted).

1. **Fewest tokens, by a margin that is inside the error of the measure.** By the token score (`compact-tools/tokenscore.py`: Lean tokens, comments and whitespace ignored, a `;` not counted, over the files `Main` reaches), which renaming,
   packing code onto long lines and `fun`/`λ` swaps cannot move, this tree has **{{OWN_TOKENS}}**. That is the fewest of the {{N_TREES}} trees I measured ({{N_OTHERS}} other editions). The nearest, {{NEXT_LABEL}}, has {{NEXT_TOK}}; this tree has {{NEXT_TOK_DIFF}} tokens than it:

   {{TOK_TABLE}}

   What each of them is:

   {{WHO_TABLE}}

   **Read the first places as a tie.** This tree is {{LEAD_AUTH_PCT}} below the authors' edition, {{LEAD_ASTRA_PCT}} below Astra and {{LEAD_NEXT_PCT}} below the nearest edition; the token score is my own measure, computed with a regular-expression lexer, and a different tokenizer can move a lead of a few
   hundred tokens in 1.45 million. What is not a tie: the two entries that lead the challenge's own score, leaderboard #1 and pull request #3, have **more** tokens than the authors' edition ({{LB1_TOK}} and {{PR3_TOK}} more): their lead is layout and spelling.
   The first-round tree (published earlier; tree `cf10bd741834`, last changed in commit `57f0565`) measures {{R1_TOK}} tokens: {{R1_VS_AUTH}} than the authors' edition and {{R1_VS_ASTRA}} than Astra, so its
   token lead (it had none over Astra) exists only since the second round (same tool, same day). Section 2b says what the measure is made for and what it cannot do.
2. **Fewest characters among the editions that keep the authors' file structure and names.** By this project's measure, *non-whitespace characters of the Lean source with comments blanked out*, the tree has **{{OWN_CHARS}}** (all 794 files as stored: {{OWN_CHARS_RAW}}).
   Among the machine-checked Lean editions of the five theorems that are public, that I could find, and that keep the authors' file structure (793 or 794 files) and identifiers it is the smallest. Editions that give up either are listed in the table and in "Not claimed":

   {{CHAR_TABLE}}

   Editions with fewer characters than this tree: {{SMALLER_CHARS}}. Of those, the ones that keep the file structure: {{SMALLER_SAME}}.

**Not claimed**, with the numbers that show why:

1. **Not the lowest score of the public challenge** "Shortest Riemann Hypothesis Proof" (it counts lines of at most 100 characters, a longer line once per 100
   characters, comments and blank lines free). This tree scores **{{OWN_SCORE}}**: the baseline's 76,194 plus {{OWN_SCORE_DELTA}} lines (the scorer reports {{OWN_CODE_LINES}} code lines against {{AUTH_CODE_LINES}} for the baseline), so by that score it does not beat the baseline.
   The leaderboard's first place scores **49,372** (checked by the challenge's CI, merged 2026-11-30), and an open pull request (#3) claims **36,970** (not checked by the challenge's CI, but accepted by the challenge's own verifier when I ran it here on 2026-12-09; section 5).
   Such a score measures layout as much as content: the first place has almost the same number of non-whitespace characters as the baseline ({{LB1_CHARS_N}} against {{AUTH_CHARS}}), more tokens ({{LB1_TOK}} more), and 49,372 lines instead of 76,194 because {{LB1_LONG}} of its text lies on lines of more than 100 characters (section 2b).
2. **Not the smallest by raw character count.** The tree of that open pull request has **{{PR3_CHARS_N}}** non-whitespace characters, 27 % fewer than this tree. By its own README
   it gets there by shortening 9,704 names to one or two letters, using 1,585 Mathlib theorems through short aliases, merging the 792 files of `Lib` and `New` into 270, and
   packing code onto long lines (`;` between tactics, `λ` for `fun`). The rules I worked under rule out exactly this (`COMPACT_LOG.md` section 1: no one-lining, no
   `fun`/`λ` swaps, no renaming of identifiers to shorter ones; and, from the owner's decision of 2026-12-09, no merging of files), so this tree makes no claim against it. **If renaming and merging count as shortening, this tree is not the smallest.**
   Two more editions merge files and have fewer characters than this tree: Ahalikai ({{AHALIKAI_CHARS}}, {{AHALIKAI_FILES}} files, with lines packed) and dimatr ({{DIMATR_CHARS}}, {{DIMATR_FILES}} files). On the token score both are above this tree (this tree has {{D_AHALIKAI_TOK}} tokens than Ahalikai and {{D_DIMATR_TOK}} than dimatr): what they save is file boundaries and layout, not text (section 2b).
3. **Not a shorter proof.** Same declarations, same five statements, same mathematics. The first round edited only notation (341 of 794 files; {{R1_REMOVED_TOK}} tokens, {{R1_REMOVED_CHARS}} characters fewer than the authors' edition); the second round removed {{R2_REMOVED_TOK}} more tokens
   ({{R2_REMOVED_CHARS}} characters: Astra's seven proof bodies, unused imports, `open`s and simp arguments; `COMPACT_LOG_ROUND2.md`). By the token score the text is {{LEAD_AUTH_PCT}} smaller than the authors', and of the {{OWN_CHARS_LEAD}} fewer characters {{OWN_STYLE}} is spelling.
   The distance to the authors' "about 76,000 lines" is almost entirely comment removal, which the challenge's scorer gives for free.
4. **Nothing about review.** The authors' README says that no mathematician has read the proof through; a smaller text does not change that (`README.md`, "What this does not show").

## 2. The numbers

Measured {{NOW}} with `compact-tools/compare_editions.py` and the challenge's own scorer (`scripts/count_lines.py` of
`open-challenges/shortest-riemann-hypothesis-proof` at `c656ca4`, 2026-11-30). "raw" is the text as stored, comments included; the last column blanks comments the way the scorer
does (Lean-lexer aware, only the files that `Main` reaches, `Statements.lean` left out), so it is the like-for-like column.

{{TABLE2}}

The authors' readable edition (`grh`, about 300,000 lines of code) and the community repository's `main`, which is that edition, are far larger; the size tracker
<https://rh-shrink.github.io> (source: `rh-shrink/rh-shrink.github.io`) lists `main` at `a710bb6` (2026-12-08 15:50:45 UTC) with 809 files, 30,270,215 bytes and 299,360 lines of code.

{{SEC2B}}

## 3. The tree, and when it was made and checked

Folder `riemann-lean/grh-record-src/src`, git tree id `{{TREE_ID}}` (`git rev-parse <commit>:riemann-lean/grh-record-src/src`), first published in commit `{{PUB_COMMIT}}`. It is the tree of the second round of shortening
(`COMPACT_LOG_ROUND2.md`); the tree of the first round (4,502,928 characters, tree id `cf10bd74183483e2e6fc1d5b8964aa66b8f300a6`, commit `57f0565`) stays in the history. All times are UTC on 2026-12-09, from the commit times and the logs in `compact-log/round2/`
(the first round's logs: `compact-log/final-verify/`, `compact-log/final_result.txt`):

{{TIMELINE}}

Details of the method and the weaknesses of the checking that I found on the way: `COMPACT_LOG.md`, `COMPACT_LOG_ROUND2.md` section 6, `KERNEL_CHECK.md` section 8 and 9.

## 4. What I searched, when, and what I found

{{SEARCH}}

**What this search cannot show.** It covers GitHub's repository search for names, descriptions and READMEs (default branch, pushed after the dates above), the six repositories, the challenge's public pages and web search.
Not covered: other hosting sites (GitLab, Codeberg, Gitee), private or unpublished work, repositories that GitHub's search does not index or whose text does not match, social media. The open pull request's tree I measured and read, and I built and judged it with the challenge's own verifier (accepted, section 5),
but the challenge's CI has not run for it. A shorter edition that I could not find would make the claim false; the user's rule for this task was that this is excusable if I did my best.

## 5. The shorter entries, in detail

* **Leaderboard #1, 49,372** (`0640434`, challenge pull request #2, checked by the challenge's CI and merged 2026-11-30): the compact edition "laid out again", that is the same text packed onto long lines.
  Its non-whitespace count ({{LB1_CHARS_N}}) is {{D_LB1_N}} above this tree's; its token score is {{LB1_TOK}} above the authors'.
* **Open pull request #3, 36,970** (`18efe4c`; head `c09d42d`, opened 2026-12-06): the method is in section 1, "Not claimed" item 2. Its README says it was built and kernel-replayed by its author (52,315 constants) and that the challenge's own `verify.py` was not run;
  the author's comment on the pull request says the challenge's CI check fails at startup under GitHub's default policy for `pull_request_target`, and that the same workflow passes on the author's fork. I re-counted its tree with the challenge's scorer
  (36,970, equal to the claim) and, on 2026-12-09, ran the challenge's `verify.py` on it here (without network, 4 cores): the build took 139.2 min (the CI limit is 280), all 52,315 constants were replayed through the kernel (45.5 min),
  the judge printed `ACCEPTED for #[rh, grh]`, and the five theorems use only `propext`, `Classical.choice`, `Quot.sound`. Record: `s-vlaude-netizen/grh`, `VERIFICATION_PR3.md`. That is one run of mine, not the CI; so this entry is valid by the challenge's own scripts and, if merged, would lead the board.
* **Astra** (`ellazhangca/grh-lean-astra`): changes in seven proof bodies, 1,731 characters (0.04 %) below the authors' compact edition, the only content-level shortening by anyone that I found among the first six editions. **The second round merged them** into this tree (`COMPACT_LOG_ROUND2.md` section 2).
* **`mhuisi/grh-lean-formatted`** (`205386b7`): the authors' text laid out again, with {{MHUISI_SEMI}} `;` against {{AUTH_SEMI}} in the authors' edition ({{MHUISI_LINES}} lines). Same text otherwise: {{D_MHUISI_TOK}} tokens, {{D_MHUISI_CHARS}} characters. **This edition showed me that the first definition of my token score was wrong:** it counted every `;`, so replacing
  a `;` by a line break lowered the count. A separator that a line break can replace must not count; since 2026-12-09 it does not, and every figure here uses that definition (`tokenscore.py` selftest has the case).
  Its idea, a line break for a `;`, is a layout change; the next round of this tree (`COMPACT_LOG_ROUND3.md`, when it exists) does the same with a syntax-tree check.
* **`dimatr/grh-lean`** (`ff976ed3`): a restructuring kit for the Bohrium challenge "Riemann Hypothesis - Season 2: 76k Compact Proof Compression", which merges every module that only one other module imports into its importer (792 files into {{DIMATR_FILES}}) and re-folders the rest.
  {{D_DIMATR_CHARS}} characters, {{D_DIMATR_TOK}} tokens: a gain of file boundaries (import lines, `noncomputable section` and `open` headers), not of proofs. Excluded for this tree by the owner's decision on 2026-12-09 (no merging of files). I did not measure that challenge's own score.
* **`Ahalikai/AI-evolution-Riemann-grh-Lean`** (`34891e23`): {{AHALIKAI_FILES}} files and {{AHALIKAI_LONG}} of the text on lines of more than 100 characters: merging and packing. {{D_AHALIKAI_CHARS}} characters, {{D_AHALIKAI_TOK}} tokens (the nearest edition by tokens: section 1).
* **`computerality/trailmark-grh-lean`** (`8c828ed0`): twelve files consolidated and one proof shortened (`AmplitudeSums`, 127 characters, 56 tokens). {{D_COMPUTERALITY_CHARS}} characters, {{D_COMPUTERALITY_TOK}} tokens. The one shortened proof is a content idea that this tree did not have.
* `RobertDavidson1/grh-lean` and `jagg-ix/grh-lean-zil` are the authors' `grh-compact` tree unchanged (same tree id `dba7a002d386`); the other forks of `lsernau/grh-lean` that I looked at changed nothing in `grh-compact` or added only other material (audits, size trackers, readers' guides, lemma extensions).
* Repeats inside single declarations, measured with `compact-tools/within.py`, are small (0.2 to 0.8 % of the characters), and the second round's further searches (dead declarations, unused arguments, deprecated names, type ascriptions, library substitutions) gave a few thousand characters at most, so mechanical shortening of this kind is nearly exhausted (`COMPACT_LOG.md` section 4, `COMPACT_LOG_ROUND2.md` section 5).

## 6. Doubts that remain about the claim itself

* The margins are small ({{LEAD_AUTH_PCT}} in tokens over the authors' edition, {{LEAD_NEXT_PCT}} over the nearest edition, {{VS_AUTHORS_PCT}} in characters over the authors' edition) and depend on the measure. Identifier length is a large lever for non-whitespace characters (27 % in the open pull request); the character claim holds only because renaming and file merging are excluded.
  The token score is meant to be free of those levers; it is my own measure, computed with a regular-expression lexer rather than Lean's parser (a dotted name counts as one token, as in Lean; `∘ₗ` counts as two), and I know of nobody else who uses it. **Its first definition was wrong** (it counted `;`), found on 2026-12-09 with `mhuisi formatted`; I do not know that no other layout lever is left in the current one (the table in section 2b lists `<|`, `$`, `|>`, which a writer can use for parentheses: `f <| g x` for `f (g x)` has one token fewer).
* The measure counts this project's own source (793 files). Mathlib (about 2.34 million lines) and Lean's core are used by every edition and counted by none.
* Sizes in section 2 are my own measurements of other people's trees, made with the challenge's scorer. They reproduce the published scores of the leaderboard entry (49,372), the baseline (76,194) and the open pull request's claim (36,970), which is some evidence that the scorer was used correctly; the character and token counts have no published counterpart to compare with.
* "Complete, machine-checked" for the other editions rests on their authors and the challenge's CI. I built and kernel-checked only this tree.
* The checking of this tree has the limits listed in `COMPACT_LOG_ROUND2.md` section 6: the isolated per-file certificate cannot see simp sets, instances or notations (the full rebuild is what covers them), and the build was interrupted once by a restart of the container and resumed by Lake.

## 7. Renewing the claim

```bash
# 1. look for new work: the heads of the repositories in section 4, the challenge's leaderboard and pull requests, GitHub search, web search
git ls-remote https://github.com/open-challenges/shortest-riemann-hypothesis-proof HEAD
# 2. measure each edition found (each in its own folder; labels are free text, paths may start with ~)
python3 -I riemann-lean/compact-tools/compare_editions.py \
  --counter ~/open-challenges/shortest-riemann-hypothesis-proof/scripts/count_lines.py \
  "this tree=riemann-lean/grh-record-src/src" "authors' compact=~/lsernau/grh-lean/grh-compact/src" "other=~/path/to/other/src"
# 3. the token score, with the same trees (first label = reference unless --reference says otherwise):
python3 -I riemann-lean/compact-tools/tokenscore.py --reference "authors' compact" \
  "authors' compact=~/lsernau/grh-lean/grh-compact/src" "this tree=riemann-lean/grh-record-src/src" "other=~/path/to/other/src"
# 4. edit the date and time, sections 1, 2 and 2b in this file, and the marked blocks (RECORD-S) in README.md, riemann-lean/README.md, riemann-lean/grh-record-src/README.md
```
