import os, re, sys, collections
sys.path.insert(0, '/home/user/math/riemann-lean/compact-tools')
import lintfix
src = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/lsernau/grh-lean/grh-compacter/src')
files = {}
for dp, _, fs in os.walk(src):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(dp, f); files[p] = open(p, encoding='utf-8').read()
tok = re.compile(r"[^\s.()\[\]{}⟨⟩,:;=<>+\-*/|&!?∀∃λ↦→←↔∧∨¬≤≥≠∈∉⊆∑∏·@#$%^~\"'`\\]+(?:'+)?")
IDENT = re.compile(r"[A-Za-z_Ͱ-Ͽἀ-῿℀-⅏\U0001d400-\U0001d7ff][\w'!?₀-₉₀-₟ᵢ-ᵪᴬ-ᵪ]*")
cnt = collections.Counter()
masks = {}
for p, t in files.items():
    m = lintfix.code_mask(t); masks[p] = m
    for w in re.findall(r"[\w'][\w'!?]*", m): cnt[w] += 1
DECL = re.compile(r"(?m)^((?:@\[[^\]\n]*\][ \t]*\n?)*)((?:private[ \t]+|protected[ \t]+|noncomputable[ \t]+|nonrec[ \t]+)*)(lemma|theorem|def|abbrev)[ \t]+([^\s:({\[⟨]+)")
out = []; tot = 0
for p, m in masks.items():
    t = files[p]
    for d in DECL.finditer(m):
        attrs, mods, kw, name = d.groups()
        if attrs.strip(): continue
        name = name.rstrip('.')
        last = name.split('.')[-1]
        if not last: continue
        # attribute on the line before (separate line), or `attribute [..] name` elsewhere counts as a mention anyway
        ls = m.rfind('\n', 0, d.start()) 
        prev = m[m.rfind('\n', 0, max(ls, 0)) + 1: ls] if ls > 0 else ''
        if prev.lstrip().startswith('@['): continue
        if cnt[last] > 1: continue
        # extent of the declaration: until the next column-0 token that starts a command
        nxt = re.compile(r"(?m)^(?=[^\s\-/])").search(m, d.end())
        end = nxt.start() if nxt else len(m)
        n = lintfix.nonws(t[d.start():end])
        tot += n
        out.append((n, os.path.relpath(p, src), name, kw))
out.sort(reverse=True)
print(len(out), 'unreferenced attribute-free declarations,', tot, 'non-ws chars')
for r in out[:40]: print(r)
open(os.path.expanduser('~') + '/../tmp/dead_candidates.tsv', 'w') if False else None
import json
json.dump(out, open('/tmp/claude-0/-home-user/d2b279bd-d4f4-5072-be7f-ccaf61d9a5f6/scratchpad/dead_candidates.json', 'w'))
