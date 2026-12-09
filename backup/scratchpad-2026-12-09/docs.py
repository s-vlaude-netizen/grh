#!/usr/bin/env python3
"""docs.py : (re)writes the documentation blocks about the record tree. Idempotent: inserted blocks carry markers, table rows are found by their first cell.
Edit the texts in STATUS below, then run:  python3 -I docs.py   (REPO defaults to /home/user/math)"""
import os, re, sys
REPO = os.environ.get('REPO', '/home/user/math')
R = os.path.join(REPO, 'riemann-lean')

# ---- the only things that change between "in progress" and "final" ------------------------------------------------------------------
STATUS = os.environ.get('STATUS', 'interim')
if STATUS == 'interim':
    KERN_SHORT = ("the statement comparison and axiom check of `lake comparator`, nanoda 0.4.33, Lean's own kernel, con-ron, con-leche and lean4lean accepted it; "
                  "only the complete one-run comparator with all six kernels was still running when this was written")
    KERN_LONG = ("`lake comparator` (statement comparison, axiom check, nanoda 0.4.33, Lean's own kernel): `Your solution is okay!`; con-ron, con-leche and lean4lean, "
                 "each on the export file: accepted (204,577, 204,577 and 204,574 declarations); the complete comparator run with all kernels in one: still running when this was written. |")
    D5 = "checked 204,574 declarations, exit 0 (2,574 s, peak 7.1 GB; lean4lean counts three records fewer than the other checkers, as it did on the compacter's export)"
    FULL = "still running when this was written"
else:
    exec(open(os.environ['FINAL_TEXTS']).read())      # defines KERN_SHORT, KERN_LONG, D5, FULL

def rw(path, fn):
    s = open(path, encoding='utf8').read()
    t = fn(s)
    if t != s:
        open(path + '.tmp', 'w', encoding='utf8').write(t); os.replace(path + '.tmp', path)
        print('updated', os.path.relpath(path, REPO))
    else:
        print('unchanged', os.path.relpath(path, REPO))

def block(s, bid, text, after_pat):
    """put `text` between markers `bid`; if the markers exist replace the content, else insert after the first line matching after_pat (regex, whole line)"""
    b, e = f'<!-- {bid}-BEGIN -->', f'<!-- {bid}-END -->'
    new = f'{b}\n{text.strip()}\n{e}'
    if b in s:
        return re.sub(re.escape(b) + r'.*?' + re.escape(e), lambda m: new, s, flags=re.S)
    m = re.search(after_pat, s, flags=re.M)
    assert m, after_pat
    return s[:m.end()] + '\n\n' + new + s[m.end():]

def row(s, first_cell, text, after_first_cell=None):
    """replace the table row that starts with first_cell, or insert it after the row that starts with after_first_cell"""
    lines = s.split('\n')
    for i, l in enumerate(lines):
        if l.startswith(first_cell):
            lines[i] = text; return '\n'.join(lines)
    for i, l in enumerate(lines):
        if l.startswith(after_first_cell):
            lines.insert(i + 1, text); return '\n'.join(lines)
    raise AssertionError(after_first_cell)

# ---- riemann-lean/README.md ----------------------------------------------------------------------------------------------------------
A = (f"**Further compacted source, kept in git (2026-12-08):** `grh-record-src/` is `grh-compacter` shortened once more, with Lean as the judge of every edit: "
     "4,511,710 to 4,503,490 non-whitespace characters (0.18 % fewer; 20.7 % fewer than the authors' own `grh-compact`, nearly all of that being the comments that "
     "`grh-compacter` had already dropped), 76,309 lines (150 more, because of added `noncomputable section` lines), about 1,526 pages at 50 lines per page (1,272 at 60). "
     "Notation edits only: the same declarations, the same five statements. It was rebuilt in full (0 errors), the axioms are unchanged, and the comparator's kernels were run "
     f"again on its own export: {KERN_SHORT}. Account, including two weaknesses of the checking method that I found on the way: `COMPACT_LOG.md`.")
B = ("**Further compacted copy (2026-12-08, `COMPACT_LOG.md`).** The same chain was run on a copy that is shorter by another 0.18 % of the non-whitespace characters "
     f"(4,503,490; 20.7 % below the authors' `grh-compact`): {KERN_SHORT}. By that measure it is the smallest edition of this proof that I know of; it is not a shorter proof, and the gain over "
     "`grh-compacter` is small enough that \"record\" mostly means \"comments gone\" (`COMPACT_LOG.md`, sections 2 and 7).")
C = ("| Further compaction (2026-12-08) | `grh-record-src/`: 341 of 794 files changed by notation edits found with Lean as the oracle (namespace prefixes dropped where the namespace is already open, "
     "one `noncomputable section` per file, two `end`s, one `open`): 4,511,710 to 4,503,490 non-whitespace characters (-0.18 %), 76,159 to 76,309 lines. The first full rebuild failed in a file "
     "that no edit had touched, because an edit in another file had silently changed the simp set that file registers; 60 such hunks in 50 files were reverted (`COMPACT_LOG.md` section 6a). "
     "Then: `lake build` ok (9,843 jobs, 0 errors, no `sorry`), axioms unchanged (all five `[propext, Classical.choice, Quot.sound]`), the `Challenge` export byte-identical, the `Main` export "
     "different from the compacter's only in 52 auxiliary constant names of 10 declarations (`compact-log/export_names_diff.txt`). Kernels on the new export: " + KERN_LONG)

def readme(s):
    s = block(s, 'RECORD-A', A, r'^\*\*Compacter source, kept in git \(2026-12-07\):\*\*.*$')
    s = block(s, 'RECORD-B', B, r'^\(the authors\' README says so\)\.$')
    s = row(s, '| Further compaction (2026-12-08) |', C, '| Compacter copy (2026-12-06) |')
    return s
rw(os.path.join(R, 'README.md'), readme)

# ---- top-level README -------------------------------------------------------------------------------------------------------------
T = ("A further-compacted copy (`riemann-lean/grh-record-src/`: 4,503,490 non-whitespace characters, 20.7 % fewer than the authors' compact edition, of which 0.18 % from this run's own edits, "
     f"the rest from removing comments) was rebuilt and re-checked: {KERN_SHORT}.")
def top(s):
    marker = '<!-- RECORD-T-BEGIN -->'
    new = f'{marker} {T} <!-- RECORD-T-END -->'
    if marker in s:
        return re.sub(re.escape(marker) + r'.*?<!-- RECORD-T-END -->', lambda m: new, s, flags=re.S)
    anchor = "is kept in `riemann-lean/grh-compacter-src/`."
    assert anchor in s
    return s.replace(anchor, anchor + ' ' + new, 1)
rw(os.path.join(REPO, 'README.md'), top)

# ---- grh-compacter-src/README.md ------------------------------------------------------------------------------------------------------
def csrc(s):
    b, e = '<!-- RECORD-P-BEGIN -->', '<!-- RECORD-P-END -->'
    new = (f"{b}\nA copy of this one that is shortened once more (notation edits only, 8,220 non-whitespace characters fewer, 0.18 %) is `../grh-record-src/`; account and checks: `../COMPACT_LOG.md`.\n{e}")
    if b in s: return re.sub(re.escape(b) + r'.*?' + re.escape(e), lambda m: new, s, flags=re.S)
    return s.rstrip('\n') + '\n\n' + new + '\n'
rw(os.path.join(R, 'grh-compacter-src', 'README.md'), csrc)

# ---- KERNEL_CHECK.md ---------------------------------------------------------------------------------------------------------------
K8 = f"""## 8. The further compacted tree (2026-12-08)

`grh-record-src/` (see `COMPACT_LOG.md`) is `grh-compacter` with 8,220 non-whitespace characters fewer. Editing a file shifts the macro-scope counters of its elaboration, so the
export of `Main` is not byte-identical to the compacter's and the kernels had to be run again. This section records those runs; the log lines are in `compact-log/final_result.txt`, the
driver is `compact-tools/final_pipeline.sh`.

Exports (comparator style, `leanexport`, `kernel-check/scripts/export_record.sh`). `Challenge`: 354,827,875 bytes, sha256 `20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694`,
**identical** to the stored one. `Main`: 5,172,303,047 bytes, 94,888,739 lines, sha256 `fb0458d66e3a076854eb6d21bf11f0180e4ffd521c3bf5757dcda1c1ebf7c741`; the compacter's is 5,172,274,527 bytes,
94,888,225 lines, `6edf436ec099902b16121dd7cd193fc0a3c871e311d479ee053f5ac47596749b`. Both declare the same constants except for 52 auxiliary ones (29 only in the compacter's file, 23 only in the
new one: `_simp_N_M`, `_proof_N_M`, `match_N_M` of 10 declarations; `compact-log/export_names_diff.txt`); definitions, inductives, opaques, quotients and axioms agree in number, the new file has 6 fewer
theorem records. From the first place where they differ the two files are shifted against each other, so a line diff is of no use (the earlier 99-line comparison of section 5 worked because
those two files had the same number of lines).

| run | what ran | result |
|---|---|---|
| `lake comparator` (1) | statement comparison and axiom check (about 3 min), nanoda 0.4.33 built here (about 9 min, peak about 6.2 GB), Lean's own `leanchecker --from-export` (about 43 min, peak about 6.9 GB) | `Your solution is okay!` (03:54 to 04:49 UTC) |
| con-ron `--verified`, on the export file | | accepted 204,577 declarations (185 s, peak 6.0 GB) |
| con-leche `--verified`, on the export file | | accepted 204,577 declarations (384 s, peak 5.7 GB) |
| lean4lean `--import`, on the export file | | {D5} |
| `lake comparator` (full) | all five external kernels (nanoda 0.4.33, nanoda_bin 0.4.19, con-ron, con-leche, lean4lean) and Lean's own kernel, in one run | {FULL} |

The kernels were run singly because the container restarted three times in 24 hours, which a three-hour run does not survive. `lake comparator` always runs Lean's own kernel after the external
ones (about 43 minutes each time), so the other kernels were started directly on the export file; the statement comparison and the axiom check happen once, in the first run, and in the full run at the end.
The 204,577 declarations are 6 fewer than for the compacter (204,583), the same 6 auxiliary theorem records as in the name comparison above.
"""
def kc(s):
    b, e = '<!-- RECORD-K-BEGIN -->', '<!-- RECORD-K-END -->'
    new = f'{b}\n{K8.strip()}\n{e}'
    if b in s: return re.sub(re.escape(b) + r'.*?' + re.escape(e), lambda m: new, s, flags=re.S)
    return s.rstrip('\n') + '\n\n' + new + '\n'
rw(os.path.join(R, 'KERNEL_CHECK.md'), kc)
def kc_row(s):
    return row(s, '| Record tree (2026-12-08) |',
               "| Record tree (2026-12-08) | `grh-compacter` with 8,220 non-whitespace characters fewer (`COMPACT_LOG.md`): the same chain run again on its own export, section 8. |", '| Compacter source |')
rw(os.path.join(R, 'KERNEL_CHECK.md'), kc_row)
