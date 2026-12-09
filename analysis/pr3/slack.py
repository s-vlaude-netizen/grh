# usage: COMPACT_TOOLS=<math>/riemann-lean/compact-tools python3 -I slack.py SRC_FOLDER names.tsv   (SRC_FOLDER holds Main.lean; names.tsv is maps/names.tsv of the entry)
# Where the characters of an entry go: identifiers split into names the entry renamed, aliases, Lean keywords and other identifiers.
import sys, os, re, collections
sys.path.insert(0, os.environ.get('COMPACT_TOOLS', 'compact-tools'))  # riemann-lean/compact-tools of s-vlaude-netizen/math
import tokenscore as ts
root = sys.argv[1]; names_tsv = sys.argv[2]
new = {}
for line in open(names_tsv, encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    f = line.rstrip('\n').split('\t')
    new[f[0]] = f[2] if len(f) > 2 else '?'
files = [f for f in sorted(os.listdir(root)) if f.endswith('.lean') and f != 'Statements.lean']
kindchars = collections.Counter(); kindn = collections.Counter()
ren = collections.Counter(); ali = collections.Counter(); other = collections.Counter(); keyw = collections.Counter()
lenhist = {'ren': collections.Counter(), 'ali': collections.Counter(), 'other': collections.Counter()}
total_chars = 0
for f in files:
    txt = open(os.path.join(root, f), encoding='utf-8').read()
    st = ts.strip_comments(txt)
    total_chars += len(re.sub(r'\s', '', st))
    for kind, t in ts.tokens(st):
        kindn[kind] += 1; kindchars[kind] += len(t)
        if kind != 'id': continue
        for comp in t.split('.'):
            if comp in new:
                (ren if new[comp] == 'renamed' else ali)[comp] += 1
                lenhist['ren' if new[comp] == 'renamed' else 'ali'][len(comp)] += 1
            elif comp in ts.KEYWORDS:
                keyw[comp] += 1
            else:
                other[comp] += 1; lenhist['other'][len(comp)] += 1
print('non-whitespace chars', total_chars)
for k in kindn: print('  kind %-5s tokens %8d chars %9d' % (k, kindn[k], kindchars[k]))
def cs(c): return sum(len(k) * v for k, v in c.items())
print('renamed-name components: distinct %d, uses %d, chars %d; by length:' % (len(ren), sum(ren.values()), cs(ren)), sorted(lenhist['ren'].items()))
print('alias components:        distinct %d, uses %d, chars %d; by length:' % (len(ali), sum(ali.values()), cs(ali)), sorted(lenhist['ali'].items()))
print('keywords:                distinct %d, uses %d, chars %d' % (len(keyw), sum(keyw.values()), cs(keyw)))
print('other identifiers:       distinct %d, uses %d, chars %d; by length:' % (len(other), sum(other.values()), cs(other)), sorted(lenhist['other'].items())[:14])
print('--- top renamed names by uses (len, name, uses):')
print([(len(k), k, v) for k, v in ren.most_common(12)])
two = [(v, k) for k, v in ren.items() if len(k) == 2]; two.sort(reverse=True)
one = [(v, k) for k, v in ren.items() if len(k) == 1]; one.sort()
print('1-char renamed names: %d, least used: %s' % (len(one), one[:5]))
print('2-char renamed names: %d, most used: %s' % (len(two), [(k, v) for v, k in two[:8]]))
gain = sum(v for v, k in two[:100])
print('uses of the 100 most-used 2-char names: %d (each moved to 1 char saves 1 char per use)' % gain)
print('--- top unaliased non-keyword identifier components by chars saved if renamed to 1 char ((len-1)*uses):')
top = sorted(((len(k) - 1) * v, v, k) for k, v in other.items() if len(k) > 2)
print([(k, v, c) for c, v, k in top[::-1][:40]])
