# Independent check of the challenge's pull request #3 (36,970 lines)

Pull request #3 of `open-challenges/shortest-riemann-hypothesis-proof` (author `user8485720`, "the compact edition with short names and merged files") claims
36,970 lines on both tracks, `rh` and `grh`. This folder records what was checked here independently, with dates, and how to repeat it. It makes no claim
against the entry.

**State of 2026-12-10:** the static checks and the challenge's own `scripts/verify.py` have run (2026-12-09, 18:14 UTC): the entry was built, all 52,315
constants were replayed and the judge printed `ACCEPTED for #[rh, grh]` (numbers in the section "Build and judge" below and in
[`../../VERIFICATION_PR3.md`](../../VERIFICATION_PR3.md)). One run on one machine; the challenge's CI has not run on this entry.

## What the entry is

* The pull request changes one file, `submissions/user8485720/SUBMISSION.md`, which already held the author's earlier entry (49,372 lines, merged 2026-11-30).
  Its `code` field pins `https://github.com/user8485720/grh-golf-entry/tree/18efe4cdfb90f3a4d895aca766377f3c61f831dc/src`. That commit is the head of the
  author's repository; the repository has NOTICE, LICENSE (Apache 2.0) and ATTRIBUTION.md, and publishes its renaming and layout tools under `tools/`.
* The submission text says that `scripts/verify.py` itself was not run before submitting; the build (`tools/build_direct.py`) and the kernel replay
  (`tools/JudgeReplay.lean`) were done with the author's own scripts.
* The pull request's own comment says that the repository's proof check fails at start-up on it (GitHub's default policy blocking `pull_request_target`);
  that is the author's report, not checked here.

## Static checks, 2026-12-09 (the challenge's scripts at commit `c656ca4`, Python only)

`python3 scripts/verify.py --src <the pinned folder, extracted with git archive> --count-only`:

* score **36,970**, 271 files, 652 lines of code, 306 of them longer than 100 characters (the claim is the same);
* `flags.py` (code run while elaborating, macros and elaborators, hand-built declarations, input and output, unsafe code, long literals): **no finding**.

Text scan of the 271 counted files: no `sorry`, `unsafe`, `native_decide`, `implemented_by`, `initialize`, `run_cmd`, `#eval`, `macro`, `syntax` or `notation`;
`elab_as_elim` four times (an attribute); `axiom` three times, all `axiomOfChoice` (Mathlib's theorem); `set_option` 45 times, all
`backward.isDefEq.respectTransparency false`, `synthInstance.maxHeartbeats 200000`, `synthInstance.maxSize 999` or `warning.simp.varHead false`;
`alias` 1,585 times (the Batteries/Mathlib command: short names for library theorems), `abbrev` 785. The five theorems of `Main.lean` keep their names; the file
is one line after two comment lines. Module names are one or two lowercase characters (`a`, `a0` to `a9`, `b`, ...; 270 of them), `Main` and `Statements`: none is the name of a top-level
module of Lean, Mathlib or its packages (`Init`, `Std`, `Lean`, `Lake`, `Mathlib`, `Batteries`, `Aesop`, `Qq`, ...: all capitalised).

## Where its characters are (`slack.py`)

3,287,304 non-whitespace characters in 271 files (the author's table: 3.67 million code characters with spaces; layout floor, one line per 100 characters,
36,652, so the layout is 318 lines, 0.9 %, above what its characters allow).

| | tokens | characters |
|---|---:|---:|
| identifiers | 705,465 | 2,434,148 |
| symbols | 738,691 | 781,590 |
| numerals | 19,637 | 20,502 |
| tuple projections (`.1`) | 25,532 | 51,064 |

Of the identifier components: names the entry renamed 4,696 distinct, 47,442 uses, 75,840 characters (19,044 uses of one character, 28,398 of two); library
theorems used through the entry's aliases 1,585 distinct, 12,945 uses, 22,461 characters; Lean keywords and tactics 163 distinct, 115,744 uses, 488,451
characters; **everything else 20,274 distinct, 595,783 uses, 1,780,947 characters**, of which 405,149 uses are single-character local names and 190,634
are longer (library names that are not aliased, field names, namespaces, longer local names).

## Where more could be saved (estimates, not trials)

* Lean v4.35.0 accepts 935 characters as the start of an identifier (53 ASCII, 882 others in 11 ranges: `idscan.lean` asks Lean itself). The author took its
  one- and two-character names from 92 letters that occur in no source of the entry, Mathlib or Lean; the 313 one-character renamed names are used between 27
  and 400 times each.
* Library names that are not aliased: `alias_potential.py` counts, for each such identifier token of four or more characters, what a two-character alias
  would save (`(len - 2) * uses - (len + 10)`, if positive). Upper bound, ignoring where an alias cannot go (simp lists, `to_additive`, tactic names such as
  `fun_prop`): 6,288 library-looking tokens, 458,919 characters in all; the 100 best 148,775, the 300 best 231,907. Many of the best are classes and types
  (`Fintype`, `Matrix`, `CommRing`, `Field`, `Algebra`), which need an `abbrev` or a `local notation` rather than `alias`.
* Content: the own-rules edits of this project (library lemmas instead of own proofs, shared lemmas) are worth about 0.2 to 0.5 % of the characters.

## Repeat it

```bash
git clone https://github.com/open-challenges/shortest-riemann-hypothesis-proof
git clone https://github.com/user8485720/grh-golf-entry && git -C grh-golf-entry checkout 18efe4cdfb90f3a4d895aca766377f3c61f831dc
mkdir tree && git -C grh-golf-entry archive 18efe4cdfb90f3a4d895aca766377f3c61f831dc src | tar -x -C tree
python3 -I shortest-riemann-hypothesis-proof/scripts/verify.py --src tree/src --count-only --work /tmp/w          # count and flags
COMPACT_TOOLS=<s-vlaude-netizen/math>/riemann-lean/compact-tools python3 -I slack.py tree/src grh-golf-entry/maps/names.tsv
```

The full verification (`verify.py --src tree/src --work W`, without Docker) is wrapped for this machine by `riemann-lean/compact-tools/verify_entry.sh` of
`s-vlaude-netizen/math`: the trusted harness is built from a copy of the challenge's `harness/` on the local Mathlib build, and the entry is built, exported and
judged inside bubblewrap without network.

## Build and judge

Done (2026-12-09, 15:09 to 18:14 UTC, 184 min wall clock): `ok=True` on tracks `rh` and `grh`.

* count: 36,970 lines in 271 files (652 code lines, 306 of them over 100 characters), flags none;
* build: 139.2 min for 9,319 jobs, 0 errors, 301 warnings; slowest modules (s): a6 798, d2 772, r 726, l 462, o 460, g 409, h8 372, k9 369;
* export: 52,315 constants from 271 entry modules (3.2 GB of ndjson);
* judge: all 52,315 replayed through the kernel in 2,375 s (45.5 min), `ACCEPTED for #[rh, grh]`; each of the five theorems proved with axioms `propext`, `Classical.choice`, `Quot.sound` only;
* memory: biggest Lean process 8,847 MB RSS, inside a 10 GiB cgroup (sum over processes 30,746 MB, which double counts shared mapped files).

Files: [`run/verify_entry.log`](run/verify_entry.log), [`run/verdict.json`](run/verdict.json), [`run/mem.log`](run/mem.log). Verdict page: [`VERIFICATION_PR3.md`](../../VERIFICATION_PR3.md).

## Plan: develop readable, pack at the end (idea from the human, 2026-12-09)

**Correction (2026-12-09, after reading the author's `README.md` and `tools/README.md`):** an earlier version of this section called PR #3 "the original compact edition plus mechanical changes only" and the two directions "cheap and mechanical". That was too strong. PR #3 is the compact edition with renamed and aliased names (`maps/names.tsv`, 11,290 entries), merged files (`maps/modules.tsv`, 794 original modules), the packed layout (`;`, brackets, `λ`), **and some proofs adjusted by hand**: the author's README says "where the new names or the merged files changed how Lean elaborates a proof, the proof was adjusted" (`simp` orders rewrites by comparing names; a merged file has more instances and section variables in scope). Only the layout scripts (`tools/run_stage3.sh`: `join_tactics.py`, `pack_commands.py`, `squeeze_ws.py`, `parse_check.py`) and a *first version* of the renamer (`rename_consts.py`, `round_names.sh`; dry run on 100 modules: about 16 % fewer lines) are published. The scripts that made the final names and merged the files are not (`tools/README.md`); `maps/` records what they did.

What follows from that:

1. **Expand** the tree by inverting the two maps, to read what its structure is (names and files as in the original edition). This gives a readable approximation for reading only: the hand-adjusted proofs stay as they are, so it is not guaranteed to equal the original edition nor to build.
2. **Work on the readable tree** (ours already is one: original names, normal layout, built and checked in six kernels), and simplify there: shared lemmas, strands, the proof map.
3. **At the end, make the line-score variants** (credited, NOTICE kept): the layout with the author's published layout tools works on our tree as it is (estimate about 49,260 lines, not yet trialled). Renaming and merging need our own run of their first-version renamer, or a translation through their maps, plus hand fixes where elaboration changes; each full build and judge takes about three hours here. Every variant is then built and replayed with the official verifier.

That a readable tree helps a language model is an assumption, not something measured here.

### Which tree is checked how (point raised by the human, 2026-12-09)

Expanding or packing a tree changes the artifact, so every tree we submit or claim needs its own check; a kernel-accepted tree is correct however it was produced, and the official judge also fixes the five theorem types to the challenge's statement constants.

| Tree | Purpose | Check |
|---|---|---|
| PR #3, pinned (packed) | the entry under review | official `verify.py`: build, kernel replay of every constant, statements, axioms (**done, accepted, 2026-12-09**) |
| PR #3 expanded with the inverse maps | reading only | text checks only (inverse of `maps/names.tsv`, layout identity against the original compact edition; the author's hand-adjusted proofs remain as differences); not built |
| Our readable tree | where we simplify | our six-kernel pipeline (round 2 done; each new round repeats it) |
| Our packed variant (readable tree + the author's tools) | line-score entry | official `verify.py` again. Before it, to avoid wasted hours, the author's transformation checks: `text_identity_check.py`, `rename_check.py`, `parse_check.py`, and `ConstHashes.lean` (hashes of type and value of every constant, to compare the readable and the packed build with names mapped). These lower the risk; they do not replace the official run |

We apply the author's tools to our already verified readable tree instead of building on his expansion, so the expansion direction is only used to read his structure. None of his checks has been run by us yet; his README describes them.
