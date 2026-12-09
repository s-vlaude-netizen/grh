# usage: COMPACT_TOOLS=<math>/riemann-lean/compact-tools python3 -I alias_potential.py SRC_FOLDER names.tsv
# Upper bound for what more short aliases of library names could save (each name: (len-2)*uses-(len+10) characters, if positive).
import sys, os, re, collections
sys.path.insert(0, os.environ.get('COMPACT_TOOLS', 'compact-tools'))  # riemann-lean/compact-tools of s-vlaude-netizen/math
import tokenscore as ts
root = sys.argv[1]; names_tsv = sys.argv[2]
new = set()
for line in open(names_tsv, encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    new.add(line.split('\t')[0])
files = [f for f in sorted(os.listdir(root)) if f.endswith('.lean') and f != 'Statements.lean']
full = collections.Counter()
for f in files:
    st = ts.strip_comments(open(os.path.join(root, f), encoding='utf-8').read())
    for kind, t in ts.tokens(st):
        if kind == 'id' and t not in ts.KEYWORDS and not all(c in new for c in t.split('.')):
            full[t] += 1
def libish(t):
    first = t.split('.')[0]
    return len(t) >= 4 and (first[:1].isupper() or '_' in t or '.' in t and first[:1].isupper())
print('distinct full identifier tokens (not keyword, not entirely entry-renamed):', len(full), ' total chars', sum(len(k) * v for k, v in full.items()))
for label, pred in (('all, len>=4', lambda t: len(t) >= 4), ('library-looking (capital first part or underscore)', libish)):
    for cost_len in (2,):
        rows = []
        for t, u in full.items():
            if not pred(t): continue
            L = len(t)
            g = (L - cost_len) * u - (L + 10)
            if g > 0: rows.append((g, u, t))
        rows.sort(reverse=True)
        cum = 0; marks = {}
        for i, (g, u, t) in enumerate(rows):
            cum += g
            if i + 1 in (50, 100, 300, 1000, 3000, len(rows)): marks[i + 1] = cum
        print('%-52s 2-char alias: %d names with positive gain; cumulative gain by top-N:' % (label, len(rows)), marks)
        print('   top 25:', [(t, u, g) for g, u, t in rows[:25]])
