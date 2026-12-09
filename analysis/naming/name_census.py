#!/usr/bin/env python3
"""Census of declared names in a Lean source tree: how many contain a mathematician's name?

    name_census.py SRC [TOP]

Reads every .lean file under SRC, ignores comments, and collects the names of declarations
(theorem, lemma, def, abbrev, structure, class, inductive, instance, axiom, opaque). A name is split into
words at `.`, `_` and camelCase boundaries. A declaration is counted as an eponym if one of its words is a
surname from the list below (exact word match, so `abelian` and `euclidean` are not caught unless listed).

This is a rough measure of how much of a tree is named after people rather than after what it states.
It sees only names declared in SRC, not the Mathlib names the proofs use.
"""
import collections
import os
import re
import sys

EPONYMS = set("""
riemann dirichlet hecke tate weil dedekind hadamard euler gauss gaussian mellin fourier hurwitz selberg artin
galois langlands jacobi poisson cauchy hilbert lebesgue schwartz bruhat haar pontryagin frobenius chebotarev
minkowski kronecker weierstrass liouville stirling legendre hankel laplace plancherel parseval weyl siegel
iwasawa brauer landau kummer hasse grothendieck ostrowski cartan bernoulli chebyshev tchebychev mertens perron
phragmen lindelof hardy littlewood vinogradov noether lipschitz banach hausdorff borel baire cantor bolzano
heine holder riesz fubini tonelli fatou lagrange newton leibniz taylor laurent gram schmidt hensel ramanujan
bessel eisenstein lucas fermat wilson mobius bertrand stieltjes abel tamagawa tannaka shimura taniyama gelfand
kolmogorov carleson bochner paley wiener tauber hermite hermitian euclid euclidean zorn cohen jensen rouche
blaschke nevanlinna ahlfors montel caratheodory dirac heaviside maass petersson kloosterman lerch bohr
mollerup wielandt mordell faltings baker roth thue bombieri korobov montgomery odlyzko turan polya lehmer
""".split())

DECL = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec)\s+)*"
    r"(?:theorem|lemma|def|abbrev|structure|class(?:\s+inductive)?|inductive|instance|axiom|opaque)\s+"
    r"([^\s:({\[⦃]+)")
WORD = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+")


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
    top = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    names = []
    for root, _, files in os.walk(src):
        for f in sorted(files):
            if f.endswith(".lean"):
                with open(os.path.join(root, f), encoding="utf-8") as fh:
                    for line in strip_comments(fh.read()).splitlines():
                        m = DECL.match(line)
                        if m:
                            names.append(m.group(1))
    words = lambda nm: [w.lower() for part in re.split(r"[._]", nm) for w in WORD.findall(part)]
    eponym_decls, hits, first = 0, collections.Counter(), collections.Counter()
    for nm in names:
        ws = words(nm)
        hit = {w for w in ws if w in EPONYMS}
        if hit:
            eponym_decls += 1
            hits.update(hit)
        if ws:
            first[ws[0]] += 1
    total = len(names)
    print(f"declarations: {total}")
    print(f"with an eponym word: {eponym_decls} ({100.0 * eponym_decls / max(total, 1):.1f} %)")
    print(f"\ntop {top} eponym words (declarations containing it):")
    for w, c in hits.most_common(top):
        print(f"  {c:6d}  {w}")
    print(f"\ntop {top} first words of all names:")
    for w, c in first.most_common(top):
        print(f"  {c:6d}  {w}")


if __name__ == "__main__":
    main()
