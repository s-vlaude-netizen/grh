#!/usr/bin/env python3
"""Mechanical map of a Lean source tree: strands (directories), their sizes, where they sit in the import order and how they depend on each other.

    proof_map.py SRC [DEPTH]  > data.md

Reads every .lean file under SRC (comments ignored), takes the `import` lines between the project's own modules, and groups modules by the first DEPTH
components of their name (default 2, e.g. `Lib.Adelic`). Prints, in markdown: size per group (files, non-whitespace characters, declarations); the depth of the group's
modules in the import order (a module's depth is the length of its longest chain of imports of project modules; the module graph is acyclic, so this is well defined);
what each group imports and is imported by; the longest import chain from `Main`; the modules imported most.
It says nothing about what a group means: that comes from reading the definitions.
"""
import collections
import os
import re
import statistics
import sys

sys.setrecursionlimit(20000)
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure|class(?:\s+inductive)?|inductive|instance|axiom|opaque)\s+(\S+)")
IMPORT = re.compile(r"^\s*import\s+(\S+)", re.M)


def strip_comments(text):
    out, i, n, depth = [], 0, len(text), 0
    while i < n:
        if text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif text.startswith("--", i):
            while i < n and text[i] != "\n":
                i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def main():
    src = sys.argv[1]
    depth = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    mods = {}
    for root, _, files in os.walk(src):
        for f in files:
            if f.endswith(".lean"):
                path = os.path.join(root, f)
                name = os.path.relpath(path, src)[:-5].replace(os.sep, ".")
                with open(path, encoding="utf-8") as fh:
                    text = strip_comments(fh.read())
                mods[name] = {"chars": len("".join(text.split())),
                              "decls": sum(1 for line in text.splitlines() if DECL.match(line)),
                              "imports": [m for m in IMPORT.findall(text) if m != name]}
    own = set(mods)
    for d in mods.values():
        d["imports"] = [i for i in d["imports"] if i in own]
    dep, via = {}, {}

    def depth_of(m):
        if m not in dep:
            best, who = -1, None
            for i in mods[m]["imports"]:
                x = depth_of(i)
                if x > best:
                    best, who = x, i
            dep[m], via[m] = best + 1, who
        return dep[m]

    for m in mods:
        depth_of(m)
    group = lambda m: ".".join(m.split(".")[:depth])
    g = collections.defaultdict(lambda: {"files": 0, "chars": 0, "decls": 0, "depths": []})
    edges = collections.defaultdict(collections.Counter)
    imported = collections.Counter()
    for m, d in mods.items():
        a = group(m)
        g[a]["files"] += 1
        g[a]["chars"] += d["chars"]
        g[a]["decls"] += d["decls"]
        g[a]["depths"].append(dep[m])
        for i in d["imports"]:
            imported[i] += 1
            if group(i) != a:
                edges[a][group(i)] += 1
    rev = collections.defaultdict(list)
    for a in g:
        for b in edges[a]:
            rev[b].append(a)
    total = sum(v["chars"] for v in g.values())
    top = max(dep.values())
    print(f"Modules: {len(mods)}; groups (first {depth} name components): {len(g)}; non-whitespace characters: {total:,}; declarations: {sum(v['decls'] for v in g.values()):,}; longest import chain: {top + 1} modules.\n")
    for pre in sorted({a.split('.')[0] for a in g}):
        sub = [v for a, v in g.items() if a.split('.')[0] == pre]
        print(f"- `{pre}`: {sum(v['files'] for v in sub)} modules, {sum(v['chars'] for v in sub):,} characters ({100.0 * sum(v['chars'] for v in sub) / total:.1f} %), {sum(v['decls'] for v in sub):,} declarations")
    print("\n| Group | Files | Characters | Share | Declarations | Depth min / median / max | Imports (group:edges) | Imported by |")
    print("|---|---|---|---|---|---|---|---|")
    for a in sorted(g, key=lambda x: (statistics.median(g[x]["depths"]), -g[x]["chars"])):
        v = g[a]
        ds = v["depths"]
        imp = ", ".join(f"{b}:{c}" for b, c in edges[a].most_common(5)) or "-"
        by = ", ".join(sorted(rev[a])[:6]) + (" …" if len(rev[a]) > 6 else "") if rev[a] else "-"
        print(f"| {a} | {v['files']} | {v['chars']:,} | {100.0 * v['chars'] / total:.1f} % | {v['decls']:,} | {min(ds)} / {statistics.median(ds):g} / {max(ds)} | {imp} | {by} |")
    print("\nLongest import chain, from the module with the greatest depth down to a module that imports no project module:\n")
    m = max(dep, key=dep.get)
    chain = []
    while m:
        chain.append(m)
        m = via[m]
    for k, m in enumerate(chain):
        print(f"{k + 1}. `{m}` (depth {dep[m]}, {mods[m]['chars']:,} characters)")
    print("\nMost imported modules (fan-in):\n")
    for m, c in imported.most_common(12):
        print(f"- `{m}`: imported by {c} modules, {mods[m]['chars']:,} characters")
    print("\nLargest modules (characters):\n")
    for m in sorted(mods, key=lambda x: -mods[x]["chars"])[:10]:
        print(f"- `{m}`: {mods[m]['chars']:,} characters, {mods[m]['decls']} declarations")


if __name__ == "__main__":
    main()
