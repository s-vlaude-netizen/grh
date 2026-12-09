# Round 3 plan and resume notes (written 2026-12-09 08:10 UTC)

State at writing: round-2 `full` stage (complete comparator run, 6 kernels) is running; 1st kernel (nanoda 0.4.33) accepted, 2nd running.
Expected end of round 2: about 10:30-10:45 UTC (the Lean kernel runs last, ~70 min).  Success marker: `~/lsernau/grh-lean/final-verify-r2/final_result.txt`
ends with `COMPLETE COMPARATOR RUN ok: Your solution is okay!`.  Watcher: background shell `bk1c36d2q` (S/watch_pipeline.sh); re-arm if it expired.

RULE: nothing that imports Mathlib and nothing memory-heavy next to the kernel stages (cgroup ~10 GB; lean4lean was OOM-killed once).
Pure-Python analysis is fine.

## Order
1. Round 2 verified -> PUBLISH ROUND 2 FIRST (task #62), because make_record_src.sh copies the working copy's current src/:
   (1) compact-tools/make_record_src.sh  (2) `git -C ~/lsernau/grh-lean/grh-compacter branch round2-verified`  (3) fresh competitor check (git ls-remote of the challenge +
   competitor repos incl. refs/pull/*, README leaderboard, `gh api -X GET search/...`, web search)  (4) fill_docs.py -> S/filled, hand-fill {{SEARCH}} {{SECTION6}} {{AUTOHAVE}}
   {{TREE_ID}} {{PUB_COMMIT}}  (5) publish_docs.py preview then --apply  (6) copy round-2 logs to riemann-lean/compact-log/round2/final-verify/ (+ direct_d5.oom_killed.log)
   (7) commit (two trailers) and push to ccr-dc987561-gkuljz.  No PR unless the user asks.
2. Round 3 driver: `bash S/round3_driver.sh` (branch round3 in the working copy; stages adopt -> hoist -> omit; commit per stage; resumable via S/r3run/stage_*.done;
   STOP file S/r3run/STOP ends it before the next stage).  Logs: S/r3run/driver.log, hoist.log, omit.log, hoist.tsv, omit.tsv.
   - adopt: three computerality proofs, re-staged in our layout in S/r3stage (-68 tokens, -167 chars; made by exact replacement, NOT by patchdecl.py, whose
     multi-line replacements glue tokens / break tactic-block layout; old staged copies in S/r3stage_old).
   - hoist: `hoist.py run --kind hoist` (plan: 175 files, 228 candidates, up to 1,464 tokens; 601 contiguous only)
   - omit: `hoist.py run --kind omit` (plan: 43 files, 53 candidates, 403 tokens; open/set_option/attribute prefixes add nothing: checked)
3. Full verification of round 3: `LOG=~/lsernau/grh-lean/final-verify-r3 COMPACT_LOG_DIR=compact-log/round3 compact-tools/final_pipeline.sh` (5-8 h; resumable).
   Disk: delete S/forks/full (clones) and old exports if the export stage needs room (4.3 GB free; export rewritten in place).
4. Publish round 3 (COMPACT_LOG_ROUND3.md, RECORD_STATUS etc.), push, honest report.

## Checked and rejected this window (no work needed)
- single-use lemma inlining: 1,044 single-use lemma/theorem declarations, 75.5K statement tokens, but inlining saves only name/keyword tokens (~3 each) and needs
  a certificate that allows removed constants: not pursued.
- `open ... in` prefixes: only 52 commands / 197 tokens in the whole tree (16 tokens redundant): not worth a pass.
- declaration-level comparison with every other edition (declcmp3): Astra/authors/dimatr have nothing shorter left; computerality 3 decls (adopted in stage adopt),
  Ahalikai 36 decls -264 tokens (the binder part = hoist stage), mhuisi -39 and leaderboard #1 -731 are layout/lexer effects (`,` in structure instances etc.), not content.

## Not applied (layout levers)
semisplit.py (`;` -> line break: ~ -7.6K chars, 0 tokens, ~ +7.6K lines); renaming, merging files, line packing, fun/lambda swaps (owner's decision: content ideas only).

## Line-score variant (task #67), added 2026-12-09 08:20 UTC after the user's message
User: "variants for those leaderboard rules each additionally to our own rules one ... just line breaks away and ... single python script"; own-rules shortening keeps priority.
Facts (checked today):
- Challenge rule (scripts/count_lines.py): comments blanked, each non-blank line costs ceil(width/100), width = code points without trailing spaces (leading spaces count);
  a longer line saves nothing, floor = one line per 100 characters.  Wrapping at 100 is NOT needed; what counts is total width incl. spaces and the tail waste per file.
- Leaderboard #1 = 49,372 (PR #2 merged 2026-11-30, user8485720), baseline 76,194.  Their tree: 1,152 non-blank lines in 794 files, total width 4,884,980, waste ~53K chars.
- PR #3 (36,970, renamed + merged files): OPEN, unmerged, no review/labels, idle since 2026-12-06; the author's comment says the repo's Lean proof check fails at start-up on the PR
  (GitHub's default policy blocks pull_request_target on public repos) and passes on their fork.  I re-counted its tree to 36,970; not built by me.
- Their layout tools (Apache-2.0) are in ~/user8485720/grh-golf-entry/tools (clone at /home/user/user8485720/grh-golf-entry): `run_stage3.sh IN_SRC WORK LEAN PACKAGES --lambda`
  = join_tactics.py (newlines -> `;`, parens for open blocks, fields `(x : T)`), pack_commands.py, squeeze_ws.py (drop optional spaces, fun -> lambda), parse_check.py with
  ParseCmp.lean (parse-only fingerprints, nothing elaborated; needs Mathlib oleans on LEAN_PATH, 3 Lean processes).  Our tree has NO custom notation/macro/syntax commands, so parse-only is sound.
  Use them unchanged (attribute: Apache-2.0, user8485720/grh-golf-entry, commit 18efe4c), do not copy them into our repo; or write our own.
- Estimate (from char counts, not a trial): packed variant of our round-2 tree ~ 49,260 (about -110 vs 49,372); thin lead, and only if PR #3 is not merged.  Beating 36,970 needs renaming + merging (excluded
  by the owner; would be a separate large job, not started).
- Schedule: after round 3's edit stages produce the final content tree: layout (parse-only, ~1 h) -> parse check -> build + challenge + axioms + export + kernels for the variant (final_pipeline.sh,
  LOG=final-verify-lb) -> official count_lines.py score -> docs.  Nothing runs next to the kernel stages.  Variant is labelled as a line-score variant; owner opens any PR (my GitHub scope excludes the challenge repo).
