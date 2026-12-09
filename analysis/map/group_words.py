#!/usr/bin/env python3
"""Which words distinguish each group of modules? (what a strand is about, judged by the names it declares)

    group_words.py SRC [DEPTH] [TOP] > words.md

Reads every .lean file under SRC (comments ignored), collects the names of declarations (theorem, lemma, def, structure, class, instance, ...),
splits them into lower-case words at `_`, `.` and camelCase boundaries, and groups modules by the first DEPTH components of their name (default 2).
For every group it prints the TOP (default 8) words with the highest score  count_in_group * ln(groups / groups_containing_the_word),
that is, frequent in the group and rare elsewhere. Words of one or two letters and a short list of generic words (le, eq, mem, ...) are skipped.
This is a reading aid, not a result: it says what the names talk about, not what the group proves.
"""
import collections
import math
import os
import re
import sys

DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec)\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure|class(?:\s+inductive)?|inductive|instance|axiom|opaque)\s+([^\s:({\[]+)")
GENERIC = set("""le lt ge gt eq ne iff mem of the and or not def apply mono add sub mul div neg pos nonneg zero one two succ self comp map
 fun to from is has exists exist some all any with without ext congr symm trans left right fst snd val coe aux auto inst eval ofnat nat int real
 complex mk out inj injective surjective bijective mp mpr lemma theorem sum prod set finset fin le_of lt_of le_trans of_le of_lt""".split())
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


def words(name):
    out = []
    for part in re.split(r"[_.]", name):
        for w in WORD.findall(part):
            w = w.lower()
            if len(w) > 2 and w not in GENERIC and not w.isdigit():
                out.append(w)
    return out


def main():
    src = sys.argv[1]
    depth = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    counts = collections.defaultdict(collections.Counter)
    chars = collections.Counter()
    files = collections.Counter()
    for root, _, fs in os.walk(src):
        for f in sorted(fs):
            if not f.endswith(".lean"):
                continue
            path = os.path.join(root, f)
            mod = os.path.relpath(path, src)[:-5].replace(os.sep, ".")
            g = ".".join(mod.split(".")[:depth])
            with open(path, encoding="utf-8") as fh:
                text = strip_comments(fh.read())
            chars[g] += len("".join(text.split()))
            files[g] += 1
            for line in text.splitlines():
                m = DECL.match(line)
                if m:
                    counts[g].update(words(m.group(1)))
    groups = sorted(counts, key=lambda g: -chars[g])
    df = collections.Counter(w for g in groups for w in counts[g])
    print(f"Groups (first {depth} name components): {len(groups)}. Score = count in group * ln(groups / groups containing the word).\n")
    print("| Group | Files | Characters | Words that distinguish the group (count) |")
    print("|---|---|---|---|")
    for g in groups:
        sc = {w: c * math.log(len(groups) / df[w]) for w, c in counts[g].items() if c >= 3}
        best = sorted(sc, key=lambda w: -sc[w])[:top]
        print(f"| {g} | {files[g]} | {chars[g]:,} | " + ", ".join(f"{w} ({counts[g][w]})" for w in best) + " |")


if __name__ == "__main__":
    main()
