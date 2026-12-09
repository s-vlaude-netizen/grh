import sys, os, re, difflib, collections
sys.path.insert(0, '/home/user/open-challenges/shortest-riemann-hypothesis-proof/scripts')
import count_lines as cl
BASE, OTHER = sys.argv[1], sys.argv[2]
TOK = re.compile(r"[A-Za-z_À-˿Ͱ-Ͽᴀ-ᶿ₀-₟ἀ-῿][\wÀ-˿Ͱ-Ͽᴀ-ᶿ₀-₟ἀ-῿'!?.]*|\d+(?:\.\d+)?|\S", re.U)
def toks(path):
    t = open(path, encoding='utf-8').read()
    return TOK.findall(cl.strip_comments(t))
classes = collections.Counter(); chars = collections.Counter(); ex = {}
tot_b = tot_o = 0
missing = 0
for root, _, fs in os.walk(BASE):
    for f in fs:
        if not f.endswith('.lean'): continue
        rel = os.path.relpath(os.path.join(root, f), BASE)
        po = os.path.join(OTHER, rel)
        if not os.path.exists(po):
            missing += 1; continue
        a, b = toks(os.path.join(root, f)), toks(po)
        tot_b += sum(map(len, a)); tot_o += sum(map(len, b))
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal': continue
            old, new = ' '.join(a[i1:i2]), ' '.join(b[j1:j2])
            key = (old[:40], new[:40]) if len(old) < 40 and len(new) < 40 else ('<long>', '<long>')
            classes[key] += 1
            chars[key] += sum(map(len, a[i1:i2])) - sum(map(len, b[j1:j2]))
            ex.setdefault(key, (rel, old[:100], new[:100]))
print('files in base not in other:', missing, '| token chars base', tot_b, 'other', tot_o, 'diff', tot_b - tot_o)
print('top classes by net characters saved (old -> new, count, chars):')
for k, v in sorted(chars.items(), key=lambda kv: -abs(kv[1]))[:25]:
    print(f'{v:+7d} chars  x{classes[k]:5d}   {k[0]!r} -> {k[1]!r}   e.g. {ex[k][0]}')
