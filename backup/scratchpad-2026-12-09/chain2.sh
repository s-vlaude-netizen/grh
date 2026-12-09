#!/bin/bash
# chain2.sh (auto_chain.sh plus the PR #3 check): unattended chain after the round-2 verification.  Resumable (markers in $C); relaunch with: setsid nohup bash auto_chain.sh >> $C/chain.log 2>&1 < /dev/null &
#  1 wait for the round-2 pipeline to end; continue only if it says COMPLETE COMPARATOR RUN ok
#  2 snapshot of the verified round-2 tree (git archive of branch round2-verified) in $C/r2/src, for publishing later (PROJ=$C/r2 make_record_src.sh)
#  2b verification of PR #3 (verify_entry.sh on $S/pr3/tree/src, work folder $S/pr3/work); it does not stop the chain whatever it finds
#  3 round-3 edit stages (round3_driver.sh: adopt, hoist, omit)
#  4 round-3 full pipeline (final_pipeline.sh, LOG=final-verify-r3, COMPACT_LOG_DIR=compact-log/round3)
S=/tmp/claude-0/-home-user/d2b279bd-d4f4-5072-be7f-ccaf61d9a5f6/scratchpad
C=$S/chain; mkdir -p "$C"
L=$HOME/lsernau
P=$L/grh-lean/grh-compacter
R2=$L/grh-lean/final-verify-r2
R3=$L/grh-lean/final-verify-r3
CT=/home/user/math/riemann-lean/compact-tools
say() { echo "== $* ($(date -u +%F\ %T))" | tee -a "$C/chain.log"; }
say "chain start"
while pgrep -f 'final_pipeline.sh' > /dev/null; do sleep 60; done
if ! grep -q 'COMPLETE COMPARATOR RUN ok' "$R2/final_result.txt"; then say "round 2 not complete (no COMPLETE COMPARATOR RUN ok): chain stops, needs a human look"; exit 1; fi
say "round 2 verified"
if [ ! -e "$C/snap.done" ]; then
  git -C "$P" branch round2-verified 2>/dev/null
  rm -rf "$C/r2"; mkdir -p "$C/r2"
  git -C "$P" archive round2-verified src | tar -x -C "$C/r2" && touch "$C/snap.done" && say "snapshot of round 2 in $C/r2/src ($(git -C "$P" rev-parse --short round2-verified))"
fi
[ -e "$C/snap.done" ] || { say "snapshot failed"; exit 1; }
sleep 30
if [ ! -e "$C/pr3.done" ]; then
  say "verifying PR #3's entry (verify_entry.sh)"
  bash "$CT/verify_entry.sh" "$S/pr3/tree/src" "$S/pr3/work" >> "$C/chain.log" 2>&1
  touch "$C/pr3.done"
  say "PR #3 verification ended (see $S/pr3/work/verify_entry.log)"
fi
bash "$S/round3_driver.sh" >> "$C/chain.log" 2>&1
if [ ! -e "$S/r3run/stage_omit.done" ]; then say "round-3 edit stages did not all finish: chain stops"; exit 1; fi
say "round-3 edit stages done; starting the full pipeline"
LOG=$R3 COMPACT_LOG_DIR=/home/user/math/riemann-lean/compact-log/round3 bash "$CT/final_pipeline.sh" >> "$C/chain.log" 2>&1
say "round-3 pipeline ended (see $R3/final_result.txt)"
