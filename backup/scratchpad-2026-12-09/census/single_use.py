import os, sys, re, collections
sys.path.insert(0, '/home/user/math/riemann-lean/compact-tools')
import hoist, patchdecl, tokenscore as ts
root = os.path.expanduser('~/lsernau/grh-lean/grh-compacter/src')
files = ts.reachable(root)
KW = {'lemma', 'theorem'}
decls = []          # (module, name, start tok, end tok, text)
allids = collections.Counter()
per_file = {}
for mod, p in files.items():
    text = patchdecl.blank_comments(open(p, encoding='utf-8').read())
    toks = hoist.lex(text)
    per_file[mod] = (text, toks)
    for t in toks:
        if re.match(r"[A-Za-z_Ͱ-Ͽἀ-῿℀-⅏][\w'!?.₀-₟]*$", t.t):
            allids[t.t] += 1
    starts = [i for i, t in enumerate(toks) if t.t in patchdecl.DECL and (i == 0 or toks[i - 1].t != 'deriving')]
    for k, i in enumerate(starts):
        if toks[i].t in KW and i + 1 < len(toks):
            j = starts[k + 1] if k + 1 < len(starts) else len(toks)
            for q in range(i + 1, j):
                if toks[q].t in patchdecl.CUT:
                    j = q; break
            while j > i + 1 and toks[j - 1].t in hoist.MODS: j -= 1
            decls.append((mod, toks[i + 1].t, i, j, text, toks))
print('files', len(files), 'lemma/theorem decls', len(decls), 'distinct id tokens', len(allids))
# usage count by last component
last = collections.Counter()
for idt, c in allids.items():
    parts = idt.split('.')
    for k in range(len(parts)):
        last[parts[k]] += c if k == 0 else 0
    # dotted use `foo.symm`, `X.foo`: count each component once as an occurrence
    for part in set(parts):
        if part != parts[0]:
            last[part] += c
names = collections.Counter(d[1].split('.')[-1] for d in decls)
single = []
for mod, name, i, j, text, toks in decls:
    short = name.split('.')[-1]
    uses = last[short] - 1     # minus the declaration itself
    if uses == 1 and names[short] == 1:
        # statement tokens: from name to first top-level := (or `by` / `|`)
        depth = 0; stmt_end = j
        for q in range(i + 2, j):
            tt = toks[q].t
            if tt in '([{⟨⦃': depth += 1
            elif tt in ')]}⟩⦄': depth -= 1
            elif depth == 0 and tt in (':=', '|'):
                stmt_end = q; break
        single.append((mod, name, stmt_end - (i + 2), j - stmt_end, j - i))
print('single-use lemma/theorem decls', len(single))
print('statement tokens (name excluded):', sum(s[2] for s in single), ' proof tokens:', sum(s[3] for s in single), ' total tokens:', sum(s[4] for s in single))
import statistics
print('median statement tokens', statistics.median(s[2] for s in single))
big = sorted(single, key=lambda s: -s[2])[:5]
for s in big: print('  ', s)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'single_use.tsv'), 'w').write('\n'.join('\t'.join(map(str, s)) for s in single))
