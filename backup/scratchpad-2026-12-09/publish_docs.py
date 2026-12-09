#!/usr/bin/env python3
"""publish_docs.py --filled DIR --repo REPO --log FINAL_VERIFY_DIR --now 'YYYY-MM-DD HH:MM UTC' [--apply]

Edits the repository documents for the second round from the numbers fill_docs.py wrote (DIR/numbers.json, DIR/RECORD_STATUS.md,
DIR/COMPACT_LOG_ROUND2.md) and the logs of the verification (FINAL_VERIFY_DIR).  Without --apply everything is done on a copy in DIR/repo_preview/ so that the
diff can be read first.  Every replaced passage must occur exactly once, otherwise the script stops before writing anything."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('--filled', required=True)
ap.add_argument('--repo', default='/home/user/math')
ap.add_argument('--log', default=os.path.expanduser('~/lsernau/grh-lean/final-verify-r2'))
ap.add_argument('--now', required=True)
ap.add_argument('--apply', action='store_true')
ap.add_argument('--incomplete', action='store_true', help='TEST ONLY: do not require a finished verification (unknown figures are printed as ??)')
ap.add_argument('--tree-src', default=None, help='the src folder to measure (default: REPO/riemann-lean/grh-record-src/src)')
a = ap.parse_args()

RL = 'riemann-lean'
root = a.repo if a.apply else os.path.join(a.filled, 'repo_preview')
N = json.load(open(os.path.join(a.filled, 'numbers.json'), encoding='utf-8'))
src = a.tree_src or os.path.join(a.repo, RL, 'grh-record-src/src')


def n(x):
    return f'{x:,}'


# ---- measured here
L = Nb = C = W = F = 0
for dp, _, fs in os.walk(src):
    for f in fs:
        if f.endswith('.lean'):
            s = open(os.path.join(dp, f), encoding='utf-8').read()
            F += 1; L += s.count('\n'); Nb += sum(1 for l in s.split('\n') if l.strip()); C += len(s); W += len(''.join(s.split()))
hl = subprocess.run("cd '%s' && find . -type f -name '*.lean' -print0 | xargs -0 sha256sum | LC_ALL=C sort | sha256sum" % src, shell=True, capture_output=True, text=True).stdout.split()[0]
pages50, pages60 = round(L / 50), round(L / 60)

# ---- the verification
pl = open(os.path.join(a.log, 'pipeline.log'), encoding='utf-8').read()
fp = os.path.join(a.log, 'final_result.txt')
fin = open(fp, encoding='utf-8').read() if os.path.exists(fp) else ''
if not a.incomplete:
    assert 'COMPLETE COMPARATOR RUN ok: Your solution is okay!' in fin, 'the verification is not complete'


def grab(pat, default='??'):
    m = re.search(pat, fin)
    if m:
        return m.group(1)
    assert a.incomplete, ('not found in final_result.txt', pat)
    return default


def stage(name):
    """(start, end) of a stage: the first start for the build (interrupted by a restart of the container and resumed), the last start for the others
    (a stage that FAILED is run again; the failed attempt is not part of the elapsed time)"""
    st = [m.group(2) for m in re.finditer(r'== stage %s: start \((\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)\)' % name, pl)]
    en = re.findall(r'== stage %s: ok \((\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)\)' % name, pl)
    return ((st[0] if name == 'build' else st[-1]) if st else None), (en[-1][1] if en else None)


def dur(b, e):
    if not b or not e:
        return '??'
    f = lambda t: sum(int(x) * m for x, m in zip(t.split(':'), (3600, 60, 1)))
    d = f(e) - f(b)
    return f'{d // 3600}:{d % 3600 // 60:02d}:{d % 60:02d}'


k1, d3, d4, d5, full = (stage(x) for x in ('k1', 'd3', 'd4', 'd5', 'full'))
build, exp = stage('build'), stage('export')
sol_hash = grab(r'([0-9a-f]{64})\s+comparator_solution_export\.ndjson')
chal_hash = grab(r'([0-9a-f]{64})\s+comparator_challenge_export\.ndjson')
CHAL_STORED = '20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694'  # round 1, compact-log/final_result.txt
assert chal_hash == CHAL_STORED or a.incomplete, ('the export of Challenge differs from the stored one', chal_hash)
sol_file = os.path.expanduser('~/lsernau/kernel/record/comparator_solution_export.ndjson')
sol_bytes = os.path.getsize(sol_file)
sol_lines = int(subprocess.run(['wc', '-l', sol_file], capture_output=True, text=True).stdout.split()[0])
assert hashlib.sha256(open(sol_file, 'rb').read()).hexdigest() == sol_hash or a.incomplete, 'the stored export is not the one that was checked'
decl_ron = grab(r'con-ron: accepted (\d+) declarations')
decl_leche = grab(r'con-leche: accepted (\d+) declarations')
decl_l4l = grab(r'checked (\d+) declarations')
fmtn = lambda x: n(int(x)) if x.isdigit() else x
CMP_DECL_RAW = decl_ron
decl_ron, decl_leche, decl_l4l = fmtn(decl_ron), fmtn(decl_leche), fmtn(decl_l4l)
last_ok = k1[1] if False else full[1]
CMP_DECL = '??' if not CMP_DECL_RAW.isdigit() else ('larger' if int(CMP_DECL_RAW) > 204577 else 'smaller' if int(CMP_DECL_RAW) < 204577 else 'the same as')

NOW = a.now
DAY = NOW[:10]
T = dict(
    OWN_TOKENS=N['OWN_TOKENS'], OWN_CHARS=N['OWN_CHARS'], OWN_CHARS_RAW=n(W), OWN_SCORE=N['OWN_SCORE'], OWN_LINES=n(L),
    D_AUTH_TOK=N['D_AUTH_TOK'], D_ASTRA_TOK=N['D_ASTRA_TOK'], D_LB1_TOK=N['D_LB1_TOK'], D_AUTH=N['D_AUTH'], D_ASTRA=N['D_ASTRA'], D_LB1=N['D_LB1'],
    NOW=NOW,
)
PCT_UP = f'{100.0 * (5676486 - W) / 5676486:.1f}'   # against the authors' raw tree (5,676,486 non-whitespace characters, comments included)
assert PCT_UP == '20.7' or a.incomplete, ('the percentage against the authors raw tree changed: fix the docs', PCT_UP)
TIE = (f"{N['NEXT_TOK_DIFF']} than the nearest ({N['NEXT_LABEL']}, {N['NEXT_TOK']}), {N['D_ASTRA_TOK']} than the Astra edition and {N['D_AUTH_TOK']} than the authors' own compact edition ({N['AUTH_TOK']})")
CHAIN = ('the complete `lake comparator` run (statement comparison against `Challenge`, axiom check, then nanoda 0.4.33, nanoda 0.4.19, con-ron, con-leche, lean4lean and '
         "Lean's own kernel) ended with `Your solution is okay!`")

# ---- copy / locate files
files = ['README.md', 'HANDOFF.md', f'{RL}/README.md', f'{RL}/grh-record-src/README.md', f'{RL}/KERNEL_CHECK.md', f'{RL}/COMPACT_LOG.md', f'{RL}/RECORD_STATUS.md',
         f'{RL}/COMPACT_LOG_ROUND2.md']
if not a.apply:
    for f in files:
        d = os.path.join(root, f)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        if os.path.exists(os.path.join(a.repo, f)):
            shutil.copy(os.path.join(a.repo, f), d)
text = {f: open(os.path.join(root, f), encoding='utf-8').read() if os.path.exists(os.path.join(root, f)) else '' for f in files}


def sub_block(f, tag, new):
    """replace the text between <!-- tag-BEGIN --> and <!-- tag-END --> of file f"""
    pat = re.compile(r'(<!-- %s-BEGIN -->)(.*?)(<!-- %s-END -->)' % (tag, tag), re.S)
    assert len(pat.findall(text[f])) == 1, (f, tag)
    text[f] = pat.sub(lambda m: m.group(1) + new + m.group(3), text[f])


def sub_once(f, old, new):
    assert text[f].count(old) == 1, (f, old[:80], text[f].count(old))
    text[f] = text[f].replace(old, new)


def sub_span(f, start, end, new, keep_end=True):
    """replace from the unique string `start` up to (not including) the unique string `end` after it"""
    t = text[f]
    assert t.count(start) == 1, (f, start[:60])
    i = t.index(start)
    j = t.index(end, i)
    text[f] = t[:i] + new + t[j:]


# ---- the S block (README.md of riemann-lean and of grh-record-src)
S_BLOCK = (f"\n**Record status, dated: {NOW}** (when the public sources were last checked; the tree was made, rebuilt in full and kernel-checked earlier the same day: "
           f"last edit {stage('commit')[1] or '03:39'} UTC, last kernel verdict {full[1]} UTC). Two statements, each with its own measure, and both narrow. "
           f"**(1) Lean tokens** (`compact-tools/tokenscore.py`: a name, numeral, string or operator counts one; comments, whitespace and `;` do not count, so renaming, packing lines, "
           f"line breaks for `;` and `fun`/`λ` swaps cannot move it): `grh-record-src/` has **{T['OWN_TOKENS']}**, the lowest of the {N['N_TREES']} trees I measured, but by a margin that I read as a tie "
           f"(my own measure, computed with a regular-expression lexer): {TIE}. The first place of the public \"Shortest Riemann Hypothesis Proof\" challenge ({N['LB1_TOK_N']}) and the open "
           f"pull request that claims 36,970 lines ({N['PR3_TOK_N']}) have more tokens than the authors' edition. "
           f"**(2) Fewest non-whitespace characters among the editions that keep the authors' file structure and identifiers** (comments blanked): **{T['OWN_CHARS']}**, "
           f"{T['D_AUTH']} than the authors' edition ({N['AUTH_CHARS']}), {T['D_ASTRA']} than Astra and {T['D_LB1']} than the first place; {N['SMALLER_CHARS']} have fewer, by merging files, packing lines or "
           f"renaming, which this project's rules exclude (`COMPACT_LOG.md`, section 1). "
           f"**Not claimed:** the challenge's own score (lines of at most 100 characters, comments free): this tree has {T['OWN_SCORE']}, the first place 49,372 (merged 2026-11-30) and an open pull request, "
           f"not yet verified by the challenge, 36,970; the tree of that pull request has {N['PR3_CHARS']} fewer non-whitespace characters but {N['PR3_TOK']} more tokens than the authors' edition: its lead is spelling "
           f"(9,704 renamed identifiers, 1,585 aliased Mathlib theorems, merged files, packed lines). This is not a shorter proof, and nothing was submitted anywhere. "
           f"Table, sources, search method, limits and how to renew the claim: `RECORD_STATUS.md`.\n")
sub_block(f'{RL}/README.md', 'RECORD-S', S_BLOCK)
sub_block(f'{RL}/grh-record-src/README.md', 'RECORD-S', S_BLOCK.replace('`RECORD_STATUS.md`', '`../RECORD_STATUS.md`').replace('`COMPACT_LOG.md`', '`../COMPACT_LOG.md`')
          .replace('`compact-tools/', '`../compact-tools/'))

# ---- RECORD-A and RECORD-B in riemann-lean/README.md
A_BLOCK = (f"\n**Further compacted source, kept in git (2026-12-08 and 2026-12-09):** `grh-record-src/` is `grh-compacter` shortened further in two rounds, with Lean as the judge of every edit: "
           f"4,511,710 to {n(W)} non-whitespace characters ({100.0 * (4511710 - W) / 4511710:.2f} % fewer; {PCT_UP} % fewer than the authors' own `grh-compact`, nearly all of that being the comments "
           f"that `grh-compacter` had already dropped), {n(L)} lines ({L - 76159} more than `grh-compacter` had at the start: `noncomputable section` lines added in the first round, minus lines that the second round removed with unused imports), about {n(pages50)} pages at 50 lines per page ({n(pages60)} at 60). "
           f"The first round (2026-12-08) made notation edits only; the second (2026-12-09) merged seven proof bodies of the Astra edition and removed unused imports, `open` names, simp arguments "
           f"and superfluous `noncomputable` modifiers (`COMPACT_LOG_ROUND2.md`): the same declarations, the same five statements. It was rebuilt in full (0 errors), the axioms are unchanged, and the "
           f"comparator's kernels were run again on its own export: {CHAIN}. Account, including weaknesses of the checking method that I found on the way: `COMPACT_LOG.md`, `COMPACT_LOG_ROUND2.md`.\n")
sub_block(f'{RL}/README.md', 'RECORD-A', A_BLOCK)
B_BLOCK = (f"\n**Further compacted copy (2026-12-09, `COMPACT_LOG_ROUND2.md`).** The same chain was run on a copy that is shorter by another {n(4502928 - int(T['OWN_CHARS'].replace(',', '')))} non-whitespace "
           f"characters than the one of 2026-12-08 ({T['OWN_CHARS']} with comments blanked; {PCT_UP} % below the authors' `grh-compact`, counting their comments): {CHAIN}. On {NOW} it had the lowest token count of the {N['N_TREES']} editions I "
           f"measured, by a margin that is a tie within the error of the measure, and the fewest non-whitespace characters of those that keep the authors' file structure and names, of those I could find "
           f"(the dated status, with the shorter entries that exist by other measures: `RECORD_STATUS.md`); it is not a shorter proof, and the gain over `grh-compacter` is small enough that \"record\" mostly means "
           f"\"comments gone\" (`COMPACT_LOG.md`, sections 2 and 7).\n")
sub_block(f'{RL}/README.md', 'RECORD-B', B_BLOCK)

# ---- grh-record-src/README.md: title, intro, table, paragraphs, hash
f = f'{RL}/grh-record-src/README.md'
sub_once(f, '# grh-record: `grh-compacter` shortened once more', '# grh-record: `grh-compacter` shortened further (two rounds)')
sub_once(f, 'two dropped `end`s, one merged `open`).\n',
         'two dropped `end`s, one merged `open`). A second round (2026-12-09, `../COMPACT_LOG_ROUND2.md`) merged seven proof bodies of the Astra edition and removed unused imports, `open` names,\n'
         'simp arguments and superfluous `noncomputable` modifiers, 3,800 further characters in 86 files; the tree of the first round stays in the git history (tree `cf10bd741834`, commit `57f0565`).\n')
old_row = '| **this copy** | 794 | **76,309** | 76,300 | **5,581,372** | **4,503,490** | **1,526 / 1,272** |'
sub_once(f, old_row, '| this copy, first round (2026-12-08) | 794 | 76,309 | 76,300 | 5,581,372 | 4,503,490 | 1,526 / 1,272 |\n'
         f'| **this copy** | {F} | **{n(L)}** | {n(Nb)} | **{n(C)}** | **{n(W)}** | **{n(pages50)} / {n(pages60)}** |')
sub_span(f, '(Characters are Unicode code points;', 'Build: `lake exe cache get',
         f"(Characters are Unicode code points; whitespace is whatever Python's `str.isspace()` accepts.) Against `grh-compacter` this is {n(4511710 - W)} non-whitespace characters fewer "
         f"({100.0 * (4511710 - W) / 4511710:.2f} %) and {L - 76159} lines more (`noncomputable section` lines added in the first round, minus lines that the second round removed with unused imports); against the upstream `grh-compact` it is 20.7 % fewer non-whitespace characters, almost all of that from deleting\n"
         "the comments, which `grh-compacter` already did. It is the same proof: the same 794 files, the same declarations, the same five theorem statements (`src/Statements.lean`,\n"
         "`src/Main.lean` and `Challenge.lean` are byte-identical to `grh-compacter`'s). It is not a shorter proof and not a new mathematical argument.\n\n"
         "Checks (details, numbers and the kernel verdict: `../COMPACT_LOG_ROUND2.md`, `../compact-log/round2/final-verify/`, `../compact-log/round2/final_result.txt`): `lake build` with Lean v4.35.0 and Mathlib `56a00585`:\n"
         "`Build completed successfully (9843 jobs)`, no errors, no `sorry`; `#print axioms` on the five theorems: `propext`, `Classical.choice`, `Quot.sound` only; the comparator-style\n"
         f"export of `Challenge` is byte-identical to the stored one, the export of `Main` is not the compacter's (sha256 `{sol_hash}`), so the independent kernels were run on it: {CHAIN} "
         "(`../KERNEL_CHECK.md` section 9, logs in `../compact-log/round2/final-verify/`). The build was interrupted once by a restart of the container and resumed by Lake.\n\n"
         f"`src/` tree hash (sha256 of the sorted list of `sha256sum` lines of the {F} files): `{hl}`.\n\n")

# ---- KERNEL_CHECK.md section 9
sec9 = (f"\n## 9. The tree of the second round (2026-12-09)\n\n"
        f"`grh-record-src/` after `COMPACT_LOG_ROUND2.md` ({n(4502928 - int(T['OWN_CHARS'].replace(',', '')))} characters fewer than the tree of section 8). Same procedure as in section 8, the driver is "
        f"`compact-tools/final_pipeline.sh` with `COMPACT_LOG_DIR=compact-log/round2`; the logs are in `compact-log/round2/final-verify/`, the result lines in `compact-log/round2/final_result.txt`. "
        f"The build ran from {build[0]} to {build[1]} UTC; a restart of the container at 04:26 UTC killed it at module 9,550 of 9,843, Lake resumed from the finished modules and ended with `Build completed successfully (9843 jobs)`, no errors.\n\n"
        f"Exports. `Challenge`: sha256 `{chal_hash}`, **identical** to the stored one. `Main` (solution): {n(sol_bytes)} bytes, {n(sol_lines)} lines, sha256 `{sol_hash}`; it differs from the compacter's "
        f"(`6edf436ec099902b16121dd7cd193fc0a3c871e311d479ee053f5ac47596749b`), as expected after changing proofs.\n\n"
        f"| run | what ran | result |\n|---|---|---|\n"
        f"| `lake comparator` (1) | statement comparison and axiom check, nanoda 0.4.33 built here, Lean's own `leanchecker --from-export` | `Your solution is okay!` ({k1[0]} to {k1[1]} UTC, {dur(*k1)}) |\n"
        f"| con-ron `--verified`, on the export file | | accepted {decl_ron} declarations ({dur(*d3)}) |\n"
        f"| con-leche `--verified`, on the export file | | accepted {decl_leche} declarations ({dur(*d4)}) |\n"
        f"| lean4lean `--import`, on the export file | | checked {decl_l4l} declarations ({dur(*d5)}; see the note below) |\n"
        f"| `lake comparator` (full) | all five external kernels (nanoda 0.4.33, nanoda_bin 0.4.19, con-ron, con-leche, lean4lean) and Lean's own kernel, in one run | `Your solution is okay!` ({full[0]} to {full[1]} UTC, {dur(*full)}) |\n\n"
        f"The count of accepted declarations ({decl_ron}) is {CMP_DECL} than in section 8 (204,577): the proofs changed, and with them the closure of the five theorems. The checkers' counts differ among themselves as in section 8.\n\n"
        f"Note on lean4lean. The first attempt (06:44:31 to 06:48:59 UTC) was **killed by the container's memory limit** after 4 minutes (peak resident size 7,079 MB, exit 137; log `direct_d5.oom_killed.log`): "
        f"I had a search job (`autohave.py`, one Lean process) running next to it, which I should not have, because the pipeline's own check only looks for golf campaigns. That is not a verdict of the checker. "
        f"The stage was run again alone at 06:50:28 and is the one in the table; the other stages and the full run were not affected, and no search job ran during them.\n")
t = text[f'{RL}/KERNEL_CHECK.md']
assert t.count('<!-- RECORD-K-END -->') == 1
text[f'{RL}/KERNEL_CHECK.md'] = t.replace('<!-- RECORD-K-END -->', sec9.lstrip('\n') + '<!-- RECORD-K-END -->')

# ---- top README, RECORD-T
T_BLOCK = (f" A further-compacted copy (`riemann-lean/grh-record-src/`: {n(W)} non-whitespace characters, {PCT_UP} % fewer than the authors' compact edition, of which "
           f"{100.0 * (4511710 - W) / 4511710:.2f} % from this project's own edits, the rest from removing comments) was rebuilt and re-checked in two rounds (2026-12-08 and 2026-12-09): {CHAIN}. "
           f"**Record status ({NOW}):** the lowest Lean token count ({T['OWN_TOKENS']}), but a tie within the error of the measure ({N['NEXT_TOK_DIFF']} than the nearest edition), and the fewest non-whitespace characters "
           f"({T['OWN_CHARS']}, comments blanked) among the public editions that keep the authors' file structure and names; "
           f"not the shortest by the public challenge's line score ({T['OWN_SCORE']}, against 49,372 for its first place, re-laid-out, and 36,970 claimed in an open pull request that also renames and merges); "
           f"nothing was submitted anywhere: `riemann-lean/RECORD_STATUS.md`. ")
sub_block('README.md', 'RECORD-T', T_BLOCK)

# ---- COMPACT_LOG.md pointer
sub_once(f'{RL}/COMPACT_LOG.md', '# Compacting the Lean proof of the Riemann hypothesis further (2026-12-07/08)\n',
         '# Compacting the Lean proof of the Riemann hypothesis further (2026-12-07/08)\n\n'
         '**A second round followed on 2026-12-09: `COMPACT_LOG_ROUND2.md`. The figures on this page are those of the first round.**\n')

# ---- HANDOFF.md
h = text['HANDOFF.md']
i = h.index('**Record tree (2026-12-08):**')
j = h.index(' | `riemann-lean/README.md`, `riemann-lean/KERNEL_CHECK.md`, `riemann-lean/RECORD_STATUS.md`', i)
new18 = (f"**Record tree (2026-12-09, second round):** `riemann-lean/grh-record-src/`, {n(W)} non-whitespace characters (-{100.0 * (4511710 - W) / 4511710:.2f} % against `grh-compacter`, -20.7 % against the authors' `grh-compact`), "
         f"{n(L)} lines; rebuilt in full (0 errors), axioms unchanged, and the complete `lake comparator` run with all six kernels ended with `Your solution is okay!`; accounts `riemann-lean/COMPACT_LOG.md` (round 1) and "
         f"`riemann-lean/COMPACT_LOG_ROUND2.md`. **Record status, dated ({NOW}), at the request of the owner:** lowest Lean token count ({T['OWN_TOKENS']}; `riemann-lean/compact-tools/tokenscore.py`, `;` not counted) and fewest non-whitespace characters "
         f"({T['OWN_CHARS']}, comments blanked) of the public editions that keep the authors' file structure and names, a tie in tokens ({TIE}) and {T['D_ASTRA']} (characters) below Astra; **not** the lowest score of the public challenge "
         f'"Shortest Riemann Hypothesis Proof" (this tree {T["OWN_SCORE"]} lines; its first place 49,372, merged; an open pull request 36,970, accepted by the verifier of the challenge when I ran it, not yet merged, which renames, merges and re-lays-out: 27 % fewer characters, '
         f"{N['PR3_TOK']} more tokens); nothing submitted anywhere; search, table and renewal: `riemann-lean/RECORD_STATUS.md`.")
h = h[:i] + new18 + h[j:]
text['HANDOFF.md'] = h
sub_once('HANDOFF.md', '* **Lean RH record run (2026-12-07/08), finished; nothing to resume.** The record claim is dated and must be renewed, not trusted, after 2026-12-08 16:10 UTC:',
         f'* **Lean RH record run (2026-12-07 to 2026-12-09, two rounds), finished; nothing to resume.** The record claim is dated and must be renewed, not trusted, after {NOW}:')
sub_once('HANDOFF.md', '(b) merge the seven proof-body edits of the Astra edition (1,731 characters, 0.04 %), which costs one more full verification round of 7 to 8 hours.',
         '(b) the seven proof-body edits of the Astra edition were merged in the second round (`riemann-lean/COMPACT_LOG_ROUND2.md`); the claim now also rests on the token score, my own measure (`riemann-lean/RECORD_STATUS.md` section 2b).')
sub_once('HANDOFF.md', "Open questions for the owner, not blocking: (a) keep the narrow claim as it is, or also go for the challenge's line score by re-layout and renaming, which the rules of the task exclude "
         "(my unmeasured estimate: re-laying out this tree like the leaderboard's first place would probably give about 49,300 lines, i.e. about 70 fewer than its 49,372; this follows from the 6,561 fewer "
         "non-whitespace characters, not from a trial); (b)",
         "Decided by the owner on 2026-12-09: content ideas only, no renaming, no merging of files, no line packing, no `fun`/`λ` swaps, so the challenge's line score is not pursued (this tree "
         f"{T['OWN_SCORE']} lines against 49,372 for the first place). Open, not blocking: the owner asked whether the tree goes onto the default branch `claude/open-math-problems-47rwoa` directly or by pull request; "
         "the repository has no `main`, a pull request from `ccr-dc987561-gkuljz` is what it would take, and none was opened; (b)")
sub_once('HANDOFF.md', 'stage markers in `~/lsernau/grh-lean/final-verify/`', 'stage markers in `~/lsernau/grh-lean/final-verify/` (round 1) and `final-verify-r2/` (round 2)')

# ---- the two filled documents
text[f'{RL}/RECORD_STATUS.md'] = open(os.path.join(a.filled, 'RECORD_STATUS.md'), encoding='utf-8').read()
text[f'{RL}/COMPACT_LOG_ROUND2.md'] = open(os.path.join(a.filled, 'COMPACT_LOG_ROUND2.md'), encoding='utf-8').read()
left = [(k, sorted(set(re.findall(r'{{[A-Z0-9_]+}}', v)))) for k, v in text.items() if re.search(r'{{[A-Z0-9_]+}}', v)]
print('placeholders still open:', left or 'none')

for fn, v in text.items():
    p = os.path.join(root, fn)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(v)
print('written to', root)
print(f'measured: files={F} lines={L} nonblank={Nb} chars={C} nonws={W} pages={pages50}/{pages60} hash={hl}')
print(f'timeline: build {build} export {exp} k1 {k1} d3 {d3} d4 {d4} d5 {d5} full {full}')
