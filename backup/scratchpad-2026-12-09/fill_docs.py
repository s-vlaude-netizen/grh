#!/usr/bin/env python3
"""fill_docs.py --tree SRC --out DIR [--now 'YYYY-MM-DD HH:MM UTC'] [--pipeline-log LOG]

Measures the editions again (compare_editions.py with the challenge's counter, tokenscore.py) and fills the numeric placeholders of the three drafts
(RECORD_STATUS.new.md, RECORD_2b.draft.md, COMPACT_LOG_ROUND2.draft.md) in the scratchpad.  Placeholders that need a human sentence ({{SEARCH}},
{{SECTION6}}, {{TREE_ID}}, {{PUB_COMMIT}}) are left in place and listed at the end.  Writes DIR/RECORD_STATUS.md, DIR/COMPACT_LOG_ROUND2.md, DIR/numbers.json."""
import argparse, io, json, os, re, subprocess, sys, tempfile, time

SP = os.path.dirname(os.path.abspath(__file__))
TOOLS = '/home/user/math/riemann-lean/compact-tools'
sys.path.insert(0, TOOLS)
import tokenscore as ts

H = os.path.expanduser('~')
F = SP + '/forks/full'
TREES = [
    ("authors' compact", H + '/lsernau/grh-lean/grh-compact/src'),
    ('this tree', None),
    ('Astra', '/home/user/ellazhangca/grh-lean-astra/grh-compact/src'),
    ('leaderboard #1', SP + '/ts/lb1/src'),
    ('pull request #3', '/home/user/user8485720/grh-golf-entry/src'),
    ('Lean v4.33 backport', '/home/user/extra-clones/joseantoniovegaruiz2_grh-lean-port/src'),
    ('mhuisi formatted', F + '/mhuisi_grh-lean-formatted/grh-compact/src'),
    ('dimatr', F + '/dimatr_grh-lean/grh-compact/src'),
    ('Ahalikai', F + '/Ahalikai_AI-evolution-Riemann-grh-Lean/grh-compact/src'),
    ('computerality', F + '/computerality_trailmark-grh-lean/grh-compact/src'),
]
# what each edition is (for the tables); the heads are those measured on 2026-12-09
WHO = {
    "authors' compact": "`lsernau/grh-lean` `72fead10`, folder `grh-compact` (the challenge's baseline)",
    'this tree': 'this repository, `riemann-lean/grh-record-src/src`',
    'Astra': '`ellazhangca/grh-lean-astra` `a57c374`: seven proof bodies shortened by hand',
    'leaderboard #1': '`user8485720/grh-golf-entry` `0640434`, merged 2026-11-30: the text packed onto long lines, `λ` for `fun`',
    'pull request #3': '`user8485720/grh-golf-entry` `18efe4c`, open, claims 36,970 lines, not run by the CI of the challenge, accepted by the verifier of the challenge in my run of 2026-12-09 (`s-vlaude-netizen/grh`, `VERIFICATION_PR3.md`): names shortened, theorems aliased, 792 files merged into 270, lines packed',
    'Lean v4.33 backport': '`joseantoniovegaruiz2/grh-lean-backport` `dd8ae2d` and `-port` `3e4b40f` (same text): the compact edition ported to Lean v4.33',
    'mhuisi formatted': '`mhuisi/grh-lean-formatted` `205386b7`: the authors\' text laid out again (4,400 `;` turned into line breaks)',
    'dimatr': '`dimatr/grh-lean` `ff976ed3`: 792 files merged into 473 (the kit for the Bohrium "Season 2" challenge)',
    'Ahalikai': '`Ahalikai/AI-evolution-Riemann-grh-Lean` `34891e23`: files merged into 487, lines packed (47 % of the text on lines of more than 100 characters)',
    'computerality': '`computerality/trailmark-grh-lean` `8c828ed0`: 12 files consolidated, one proof shortened',
}
ROUND1 = SP + '/ts/round1/src'          # git archive of tree cf10bd741834 (the first round's tree)
COUNTER = '/home/user/open-challenges/shortest-riemann-hypothesis-proof/scripts/count_lines.py'


def n(x):
    return f'{x:,}'


def fewer(own, other, nd=2):
    d = other - own
    return f'{n(d)} fewer ({100.0 * d / other:.{nd}f} %)' if d >= 0 else f'{n(-d)} MORE ({100.0 * -d / other:.{nd}f} %)'


def pc(a, b, nd=2):
    return f'{100.0 * a / b:.{nd}f} %'


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def ensure_round1():
    if os.path.isdir(ROUND1):
        return
    os.makedirs(os.path.dirname(ROUND1), exist_ok=True)
    tmp = tempfile.mkdtemp(dir=os.path.dirname(ROUND1))
    arch = subprocess.run(['git', '-C', '/home/user/math', 'archive', 'cf10bd74183483e2e6fc1d5b8964aa66b8f300a6'], capture_output=True).stdout
    subprocess.run(['tar', '-x', '-C', tmp], input=arch, check=True)
    os.rename(tmp, ROUND1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tree', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--now', default=time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()))
    ap.add_argument('--pipeline-log')
    ap.add_argument('--drafts', default=SP, help='folder with RECORD_STATUS.new.md, RECORD_2b.draft.md, COMPACT_LOG_ROUND2.draft.md')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ensure_round1()
    trees = [(l, a.tree if p is None else p) for l, p in TREES]
    for l, p in trees + [('round 1', ROUND1)]:
        assert os.path.isdir(p), (l, p)

    # --- the challenge's scorer and raw counts
    cmp_trees = trees + [('this tree, first round', ROUND1)]
    out = sh([sys.executable, '-I', TOOLS + '/compare_editions.py', '--counter', COUNTER] + [f'{l}={p}' for l, p in cmp_trees])
    table2 = out.strip()
    cmp = {}
    for line in table2.split('\n')[2:]:
        c = [x.strip() for x in line.strip('|').split('|')]
        cmp[c[0]] = dict(files=int(c[1].replace(',', '')), raw=int(c[4].replace(',', '')), score=int(c[5].replace(',', '')), blanked=int(c[6].replace(',', '')))

    # --- the token score
    rows = [(l, ts.measure(p)) for l, p in trees]
    t1, t2, t3, t4, info = ts.tables(rows, "authors' compact")
    r = dict(rows)
    A, O, AS, L1, P3, PT = (r[k] for k in ("authors' compact", 'this tree', 'Astra', 'leaderboard #1', 'pull request #3', 'Lean v4.33 backport'))
    r1 = ts.measure(ROUND1)
    for l, m in rows:                    # the blanked count of compare_editions must equal the token score's character count (same stripping)
        assert cmp[l]['blanked'] == m.chars, (l, cmp[l]['blanked'], m.chars)
    own_cmp = cmp['this tree']
    base_score = cmp["authors' compact"]['score']

    # --- the other editions, by tokens
    others = sorted([(l, m) for l, m in rows if l != 'this tree'], key=lambda x: x[1].tokens)
    next_l, next_m = others[0]
    tok_rows = ['| edition | files | token score | this tree has | non-whitespace characters | this tree has |', '|---|---:|---:|---:|---:|---:|']
    for l, m in sorted(rows, key=lambda x: x[1].tokens):
        if l == 'this tree':
            tok_rows.append(f'| **{l}** | {m.files} | **{n(m.tokens)}** | - | **{n(m.chars)}** | - |')
        else:
            tok_rows.append(f'| {l} | {m.files} | {n(m.tokens)} | {fewer(O.tokens, m.tokens, 3)} | {n(m.chars)} | {fewer(O.chars, m.chars)} |')
    who_rows = ['| edition | what it is |', '|---|---|'] + [f'| {l} | {WHO[l]} |' for l, _ in rows]
    n_same = [l for l, m in rows if l != 'this tree' and m.files >= 780]       # keeps the authors' file structure (793 or 794 files; computerality merged 12)
    char_rows = ['| edition | files | non-whitespace characters | this tree has |', '|---|---:|---:|---:|']
    for l, m in sorted(rows, key=lambda x: x[1].chars):
        if l == 'this tree':
            char_rows.append(f'| **{l}** | {m.files} | **{n(m.chars)}** | - |')
        else:
            char_rows.append(f'| {l} | {m.files} | {n(m.chars)} | {fewer(O.chars, m.chars)} |')
    smaller = [l for l, m in rows if l != 'this tree' and m.chars < O.chars]
    smaller_same = [l for l in smaller if l in n_same]

    # --- values
    V = dict(
        NOW=a.now, TS_DATE=a.now[:10],
        OWN_TOKENS=n(O.tokens), N_TREES=str(len(rows)), N_OTHERS=str(len(rows) - 1),
        NEXT_LABEL=next_l, NEXT_TOK=n(next_m.tokens), NEXT_TOK_DIFF=fewer(O.tokens, next_m.tokens, 3),
        TOK_TABLE='\n'.join(tok_rows), WHO_TABLE='\n'.join(who_rows), CHAR_TABLE='\n'.join(char_rows),
        SMALLER_CHARS=', '.join(smaller) or 'none', SMALLER_SAME=', '.join(smaller_same) or 'none',
        D_AUTH_TOK=fewer(O.tokens, A.tokens, 3), D_ASTRA_TOK=fewer(O.tokens, AS.tokens, 3), D_LB1_TOK=fewer(O.tokens, L1.tokens, 3),
        D_PR3_TOK=fewer(O.tokens, P3.tokens, 3), D_PORT_TOK=fewer(O.tokens, PT.tokens, 3),
        AUTH_TOK=n(A.tokens), ASTRA_TOK_N=n(AS.tokens), LB1_TOK_N=n(L1.tokens), PR3_TOK_N=n(P3.tokens), PORT_TOK_N=n(PT.tokens),
        LEAD_AUTH_PCT=pc(A.tokens - O.tokens, A.tokens, 3), LEAD_ASTRA_PCT=pc(AS.tokens - O.tokens, AS.tokens, 3), LEAD_NEXT_PCT=pc(next_m.tokens - O.tokens, next_m.tokens, 3),
        R1_TOK=n(r1.tokens), R1_VS_AUTH=fewer(r1.tokens, A.tokens, 3), R1_VS_ASTRA=fewer(r1.tokens, AS.tokens, 3), R1_CHARS=n(r1.chars),
        R2_REMOVED_TOK=n(r1.tokens - O.tokens), R2_REMOVED_CHARS=n(r1.chars - O.chars), R1_REMOVED_TOK=n(A.tokens - r1.tokens), R1_REMOVED_CHARS=n(A.chars - r1.chars),
        OWN_CHARS=n(O.chars), OWN_CHARS_RAW=n(own_cmp['raw']), OWN_CHARS_LEAD=n(A.chars - O.chars),
        OWN_STYLE=info['this tree']['share'],
        D_AUTH=fewer(O.chars, A.chars), D_ASTRA=fewer(O.chars, AS.chars), D_LB1=fewer(O.chars, L1.chars),
        D_LB1_N=n(L1.chars - O.chars), AUTH_CHARS=n(A.chars), ASTRA_CHARS=n(AS.chars), LB1_CHARS_N=n(L1.chars), PR3_CHARS_N=n(P3.chars),
        OWN_SCORE=n(own_cmp['score']), OWN_SCORE_DELTA=n(own_cmp['score'] - base_score), OWN_CODE_LINES=n(O.lines), AUTH_CODE_LINES=n(A.lines),
        # RECORD_2b
        TS_TABLE1='\n'.join(t1), TS_TABLE2='\n'.join(t2), TS_TABLE3='\n'.join(t3), TS_TABLE4='\n'.join(t4),
        LB1_CHARS=pc(A.chars - L1.chars, A.chars) + ' fewer than the authors\' edition',
        LB1_TOK=pc(L1.tokens - A.tokens, A.tokens), LB1_LONG=pc(L1.overchars, L1.chars, 1), LB1_LONGEST=n(L1.longest) + ' characters',
        PR3_CHARS=pc(A.chars - P3.chars, A.chars), PR3_TOK=pc(P3.tokens - A.tokens, A.tokens),
        PR3_CPT=pc(A.chars / A.tokens - P3.chars / P3.tokens, A.chars / A.tokens, 1),
        PR3_ID='%.2f' % (P3.idlen / P3.idn), BASE_ID='%.2f' % (A.idlen / A.idn),
        PR3_DEV=n(P3.flags['devices']), PR3_LONG=pc(P3.overchars, P3.chars, 1), PR3_DICE=info['pull request #3']['dice'].replace(' %', ' %'),
        PR3_CRUDE=('%.2f %% below' if P3.crude < A.crude else '%.2f %% above') % abs(100.0 * (P3.crude / A.crude - 1)),
        ASTRA_TOK=f'{n(A.tokens - AS.tokens)} ({pc(A.tokens - AS.tokens, A.tokens)})',
        OWN_TOK=f'{n(A.tokens - O.tokens)} ({pc(A.tokens - O.tokens, A.tokens)})',
        # COMPACT_LOG_ROUND2
        TREE_COUNT=n(O.chars), SAVED_TOTAL=n(r1.chars - O.chars), SAVED_PCT=pc(r1.chars - O.chars, r1.chars),
        VS_AUTHORS=n(A.chars - O.chars), VS_AUTHORS_PCT=pc(A.chars - O.chars, A.chars),
        TABLE2=table2,
    )
    for l, key in (('mhuisi formatted', 'MHUISI'), ('dimatr', 'DIMATR'), ('Ahalikai', 'AHALIKAI'), ('computerality', 'COMPUTERALITY')):
        m = r[l]
        V[key + '_TOK'] = n(m.tokens); V[key + '_CHARS'] = n(m.chars); V[key + '_FILES'] = str(m.files); V[key + '_SEMI'] = n(m.semi)
        V[key + '_LINES'] = n(m.lines); V[key + '_LONG'] = pc(m.overchars, m.chars, 1)
        V['D_' + key + '_TOK'] = fewer(O.tokens, m.tokens, 3); V['D_' + key + '_CHARS'] = fewer(O.chars, m.chars)
    V['AUTH_SEMI'] = n(A.semi); V['OWN_SEMI'] = n(O.semi)
    # the same placeholder name means two things in RECORD_STATUS (the count) and in RECORD_2b ("12,020 (0.27 %)"):
    V2b = dict(V, OWN_CHARS=f'{n(A.chars - O.chars)} ({pc(A.chars - O.chars, A.chars)})')

    # --- timeline from the pipeline log
    if a.pipeline_log and os.path.exists(a.pipeline_log):
        V['TIMELINE'] = timeline(a.pipeline_log)

    # --- checks against numbers that are hard-coded in the drafts (the trees of the other editions do not change; a change here means that the tool changed)
    expect = {"authors' compact": (1453147, 4511148), 'Astra': (1452577, 4509417), 'leaderboard #1': (1459937, 4509489),
              'pull request #3': (1465727, 3287304), 'Lean v4.33 backport': (1454959, 4517679), 'mhuisi formatted': (1453107, 4506695),
              'dimatr': (1453682, 4496064), 'Ahalikai': (1452458, 4414186), 'computerality': (1452899, 4509974)}
    bad = {k: (r[k].tokens, r[k].chars) for k, (tk, ch) in expect.items() if (r[k].tokens, r[k].chars) != (tk, ch)}
    assert not bad, ('measured differs from the hard-coded values', bad)
    assert (r1.tokens, r1.chars) == (1452999, 4502928), (r1.tokens, r1.chars)
    assert base_score == 76194, base_score
    assert cmp['leaderboard #1']['score'] == 49372 and cmp['pull request #3']['score'] == 36970, (cmp['leaderboard #1']['score'], cmp['pull request #3']['score'])

    # --- fill
    sec2b = fill(open(a.drafts + '/RECORD_2b.draft.md', encoding='utf-8').read(), V2b)
    V['SEC2B'] = sec2b
    status = fill(open(a.drafts + '/RECORD_STATUS.new.md', encoding='utf-8').read(), V)
    log2 = fill(open(a.drafts + '/COMPACT_LOG_ROUND2.draft.md', encoding='utf-8').read(), V)
    open(a.out + '/RECORD_STATUS.md', 'w', encoding='utf-8').write(status)
    open(a.out + '/COMPACT_LOG_ROUND2.md', 'w', encoding='utf-8').write(log2)
    json.dump({k: v for k, v in V.items() if not k.startswith('TS_TABLE') and k not in ('TABLE2', 'SEC2B')}, open(a.out + '/numbers.json', 'w'), indent=1, ensure_ascii=False)
    left = sorted(set(re.findall(r'{{[A-Z0-9_]+}}', status + log2)))
    print('own: tokens', O.tokens, 'chars', O.chars, 'raw', own_cmp['raw'], 'score', own_cmp['score'], 'code lines', O.lines, 'files', O.files)
    print('next:', next_l, next_m.tokens, '; smaller in chars:', V['SMALLER_CHARS'])
    print('placeholders left for hand-filling:', ' '.join(left) or 'none')


def fill(text, V):
    """replace {{NAME}} by V[NAME]; a placeholder alone on an indented line gets all its lines indented the same way"""
    def rep_line(m):
        ws, k = m.group(1), m.group(2)
        if k not in V:
            return m.group(0)
        return '\n'.join((ws + l) if l.strip() else l for l in str(V[k]).split('\n'))
    text = re.sub(r'(?m)^([ \t]+){{([A-Z0-9_]+)}}[ \t]*$', rep_line, text)

    def rep(m):
        k = m.group(1)
        return str(V[k]) if k in V else m.group(0)
    return re.sub(r'{{([A-Z0-9_]+)}}', rep, text)


STAGE_WHAT = {
    'commit': 'tree committed in the working copy (`~/lsernau/grh-lean/grh-compacter`, branch `astra-merge`)',
    'build': '`lake build` of the whole project from the cached build (9,843 jobs)',
    'challenge': 'statement comparison with the challenge\'s `Statements.lean` (`lake build Challenge`)',
    'axioms': '`#print axioms` of the five theorems',
    'export': 'export of the closure of the five theorems (`lean4export`; the two export files are the comparator\'s input)',
    'k1': '`lake comparator`: statement comparison, axiom check, nanoda 0.4.33, Lean\'s own kernel',
    'd3': 'con-ron on the export file',
    'd4': 'con-leche on the export file',
    'd5': 'lean4lean on the export file',
    'full': 'the complete `lake comparator` run: nanoda 0.4.33, nanoda_bin 0.4.19, con-ron, con-leche, lean4lean and Lean\'s own kernel',
}


def timeline(path):
    st = {}
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'== stage (\w+): (start|ok|FAILED|done before, skipped) \((\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)\)', line)
        if not m:
            continue
        name, what, d, t = m.groups()
        s = st.setdefault(name, {'starts': [], 'failed': []})
        if what == 'start':
            s['starts'].append(t)
        elif what == 'ok':
            s['end'] = t
        elif what == 'FAILED':
            s['failed'].append((s['starts'][-1] if s['starts'] else '-', t))
    def secs(t):
        h, mi, s = map(int, t.split(':'))
        return h * 3600 + mi * 60 + s
    rows = ['| stage | what | started | finished | elapsed |', '|---|---|---|---|---:|']
    for name in ['commit', 'build', 'challenge', 'axioms', 'export', 'k1', 'd3', 'd4', 'd5', 'full']:
        s = st.get(name)
        if not s or 'end' not in s:
            continue
        what = STAGE_WHAT[name]
        if not s['starts']:
            b, dur = '-', '-'
        else:
            if s['failed']:
                # an attempt that ended in FAILED and was run again: the elapsed time is that of the last attempt
                b = s['starts'][-1]
                fa = ', '.join(f'{x} to {y}' for x, y in s['failed'])
                what += (f' (the first attempt, {fa}, was killed by the container\'s memory limit because a search job of mine ran next to it; run again alone)'
                         if name == 'd5' else f' (earlier attempt, {fa}, failed; run again)')
            else:
                b = s['starts'][0]
                if len(s['starts']) > 1:
                    what += ' (interrupted by a restart of the container, resumed at ' + ', '.join(s['starts'][1:]) + ')'
            e = secs(s['end']) - secs(b)
            dur = f'{e // 3600}:{e % 3600 // 60:02d}:{e % 60:02d}'
        rows.append(f'| {name} | {what} | {b} | {s["end"]} | {dur} |')
    return '\n'.join(rows)


if __name__ == '__main__':
    main()
