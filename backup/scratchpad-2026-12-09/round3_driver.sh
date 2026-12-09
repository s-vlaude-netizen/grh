#!/bin/bash
# round3_driver.sh: the edit stages of round 3, in the working copy (branch round3 of grh-compacter), each stage verified file by file with the isolated compile and the
# olean certificate against the round-2 build and committed.  Start it only when no kernel stage runs (the container's memory cannot hold both).
#   A  adopt computerality's three shorter proofs (files prepared with patchdecl.py in $S/r3stage)
#   B  repeated binder lists into `variable` lines (hoist.py --kind hoist)
#   C  runs of identical `omit/include ... in` prefixes written once in a section (hoist.py --kind omit)
# The `;` -> line break tool (semisplit.py) is NOT run: it would lower the character count by layout alone (see COMPACT_LOG_ROUND3.md).
S=/tmp/claude-0/-home-user/d2b279bd-d4f4-5072-be7f-ccaf61d9a5f6/scratchpad
P=$HOME/lsernau/grh-lean/grh-compacter
CT=/home/user/math/riemann-lean/compact-tools
R=$S/r3run
mkdir -p "$R"
export PROJ=$P
JOBS=${JOBS:-3}
say() { echo "== $* ($(date -u +%F\ %T))" | tee -a "$R/driver.log"; }
commit() { git -C "$P" add -A src; git -C "$P" commit -q -m "$1" && say "committed: $1 ($(git -C "$P" log --oneline | head -1 | cut -c1-12))" || say "nothing to commit: $1"; }
count() { python3 -I - <<EOF
import os, sys
sys.path.insert(0, '$CT')
import tokenscore as ts
m = ts.measure('$P/src', shape=False)
print(f'tree: {m.tokens:,} tokens, {m.chars:,} non-whitespace characters (comments blanked), {m.files} files')
EOF
}
stage() { local n=$1; shift
  if [ -e "$R/stage_$n.done" ]; then say "stage $n: done before, skipped"; return 0; fi
  if [ -e "$R/STOP" ]; then say "STOP file found: ending before stage $n"; exit 0; fi
  say "stage $n: start"
  if "$@"; then touch "$R/stage_$n.done"; say "stage $n: ok"; count | tee -a "$R/driver.log"; return 0; else say "stage $n: FAILED"; return 1; fi; }

if pgrep -f 'nanoda_bin|con-ron|con-leche|lean4lean|leanchecker|final_pipeline' > /dev/null; then say "a kernel stage is running: not starting"; exit 1; fi
if ! git -C "$P" rev-parse --abbrev-ref HEAD | grep -q '^round3$'; then
  git -C "$P" status --short | head -3
  git -C "$P" branch round2-verified 2>/dev/null
  git -C "$P" checkout -q -b round3 || exit 1
fi
say "round 3 driver start (branch $(git -C "$P" rev-parse --abbrev-ref HEAD), start tree $(git -C "$P" rev-parse --short HEAD:src))"
count | tee -a "$R/driver.log"

st_adopt() {
  python3 -I - <<EOF
import os, sys, shutil, io
sys.path.insert(0, '$CT')
import golf
stage = '$S/r3stage'
ok = bad = 0
for dp, _, fs in os.walk(stage):
    for f in sorted(fs):
        if not f.endswith('.lean'):
            continue
        cand = os.path.join(dp, f)
        rel = os.path.relpath(cand, stage)[:-5]
        dst = os.path.join('$P/src', rel + '.lean')
        text = open(cand, encoding='utf-8').read()
        log = io.StringIO()
        if golf.whole_file_verify(dst, text, log=log, rel=rel):
            open(dst, 'w', encoding='utf-8').write(text)
            ok += 1
            print('adopted', rel)
        else:
            bad += 1
            print('REJECTED', rel, log.getvalue()[-300:].replace('\n', ' | '))
print(f'{ok} adopted, {bad} rejected')
EOF
  git -C "$P" add -A src; git -C "$P" commit -q -m "round 3: computerality's shorter proofs of three declarations (patchdecl.py)" && say "committed adopt"; true; }

st_hoist() { python3 "$CT/hoist.py" run "$P/src" --kind hoist --jobs "$JOBS" --results "$R/hoist.tsv" >> "$R/hoist.log" 2>&1; local rc=$?; tail -n 1 "$R/hoist.log" | tee -a "$R/driver.log"
  commit "round 3: repeated binder lists of a file moved into one variable line (hoist.py)"; return $rc; }

st_omit() { python3 "$CT/hoist.py" run "$P/src" --kind omit --jobs "$JOBS" --results "$R/omit.tsv" >> "$R/omit.log" 2>&1; local rc=$?; tail -n 1 "$R/omit.log" | tee -a "$R/driver.log"
  commit "round 3: runs of identical omit/include prefixes written once in a section (hoist.py)"; return $rc; }

stage adopt st_adopt
stage hoist st_hoist
stage omit st_omit
say "round 3 driver end"
