#!/bin/bash
# chain3.sh: PR #3 verification first (attempt 1 at 15:07 UTC failed in the sandbox wrapper: the source folder was hidden by the tmpfs on /tmp), then round 3 as in chain2.sh.
# Resumable (markers in $C). Relaunch: setsid nohup bash chain3.sh >> $C/chain.log 2>&1 < /dev/null &
S=/tmp/claude-0/-home-user/d2b279bd-d4f4-5072-be7f-ccaf61d9a5f6/scratchpad
C=$S/chain; mkdir -p "$C"
L=$HOME/lsernau
R3=$L/grh-lean/final-verify-r3
CT=/home/user/math/riemann-lean/compact-tools
say() { echo "== $* ($(date -u +%F\ %T))" | tee -a "$C/chain.log"; }
say "chain3 start"
[ -e "$C/snap.done" ] || { say "no snapshot of round 2: chain stops"; exit 1; }
if [ ! -e "$C/pr3b.done" ]; then
  t0=$(date +%s)
  say "verifying PR #3's entry (verify_entry.sh, attempt 2)"
  bash "$CT/verify_entry.sh" "$S/pr3/tree/src" "$S/pr3/work" >> "$C/chain.log" 2>&1
  el=$(( ($(date +%s) - t0) / 60 ))
  say "PR #3 verification ended after $el min (see $S/pr3/work/verify_entry.log)"
  if ! grep -q 'SUMMARY: ok=True' "$S/pr3/work/verify_entry.log" && [ "$el" -lt 20 ]; then say "failed within $el min: tool problem, chain stops for a human look"; exit 1; fi
  touch "$C/pr3b.done"
fi
bash "$S/round3_driver.sh" >> "$C/chain.log" 2>&1
if [ ! -e "$S/r3run/stage_omit.done" ]; then say "round-3 edit stages did not all finish: chain stops"; exit 1; fi
say "round-3 edit stages done; starting the full pipeline"
LOG=$R3 COMPACT_LOG_DIR=/home/user/math/riemann-lean/compact-log/round3 bash "$CT/final_pipeline.sh" >> "$C/chain.log" 2>&1
say "round-3 pipeline ended (see $R3/final_result.txt)"
