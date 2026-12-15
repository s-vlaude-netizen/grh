# Shortening the Alpöge–Anonymous–Claude sources: what the numbers say

Text level only: **nothing was compiled**. Sources: the 14 MIT tarballs (SHA-256 checked), unpacked outside the repositories and not
redistributed here. Tools (math repo, `riemann-lean/compact-tools/`): `alpoge_shorten.py`, `alpoge_dead.py`, `alpoge_clones.py`,
`alpoge_closure.py`, `alpoge_mirrorcheck.py`, `alpoge_build.sh` (written, not run: see section 7). Raw outputs are in this folder.

## 1. Size

| | files | lines | characters |
|---|---:|---:|---:|
| as published (15 projects, each self-contained) | 100,481 | 14,689,412 | 751,357,492 |
| distinct file contents (61 % of the files are byte copies of a file in another project) | 39,600 | 6,044,132 | 315,497,891 (234,463,017 non-whitespace) |

The distinct text is the better measure of how much mathematics was written. Where it sits (share of all characters): declarations
94.8 % (92.0 % in declarations of at least 150 characters), `variable` 1.1 %, `open` 1.0 %, `namespace`/`end` 0.9 %, `import` 0.4 %,
`set_option` 0.1 %. Boilerplate is small, so merging files (the trick of the line-score entries) would gain almost nothing here.

## 2. Numbered identifiers and a shorter numbering

282,309 distinct numbered names, 6,466,176 occurrences = 45,263,232 characters (**14.3 % of all characters**). Embedded forms exist and must be
renamed with their parent: `to<id>` (19,597), `?<id>` (51), `'<id>` (49), `<id>_assoc` (31). Frequency-ordered renaming, saving counted on every occurrence:

| Scheme | Saves | Share of characters | Share of non-whitespace |
|---|---:|---:|---:|
| `w0`, `w1`, ... by decimal rank (keeps "numbers") | 14,155,707 | 4.5 % | 6.0 % |
| ASCII letters and digits, at least 2 characters, avoiding the 6,046 short tokens of the corpus | 29,083,583 | 9.2 % | 12.4 % |
| hard cap, every id one character | 38,797,056 | 12.3 % | |

With the ASCII scheme 52 % of the occurrences get 2 characters, 45 % get 3, 2 % get 4. The estimate ignores Lean's and Mathlib's own tokens
(a name that equals a notation token is not an identifier any more), so a real renaming needs the token table of the pinned Mathlib and a
compile. It changes no content: it is shortening in the sense of the line-score entries, not a shorter proof.

## 3. Dead modules: almost none

Modules not reachable by imports from the project's `Statements/*Proved*.lean` files: 154 of 100,481 files (0.2 %), 0.1 % of the characters;
142 distinct contents are unreachable in every project (440,958 characters). `project-zeros` has 117 of them, `project-zilber-pink` 21, the other
projects one or two. The authors' projects are already pruned at module level (`dead_summary.txt`, `dead_modules.tsv`).

## 4. Copies

* **Between files** (distinct contents, declaration blocks of at least 150 characters): exact copies could remove 23.5 M characters (7.45 %);
  11.0 M of that is one module existing in different versions in different projects, 12.4 M is under different module names (`shorten_summary.txt`).
  3,946 module names have several distinct contents (4,087 extra files, 30.9 M characters, 62 % of whose lines already occur in the first variant).
  That is redundancy of the release, not of any single project.
* **Inside a project** (what a project-level compaction could remove, bytes): 10.1 M of 793.7 M = **1.3 %** (0.2 % to 2.4 % per project), 57 % of it
  *private* lemmas pasted into several modules, for example `private lemma w885829 (A : Matrix (Fin g) (Fin g) ℝ) (hA : A.PosDef)`, 1,859
  characters, 11 times in project-01 and in project-03. Whole duplicate modules: none (24 k characters in project-06). By block size:
  3.1 M in blocks under 500 characters, 4.4 M under 2,000, 2.3 M under 10,000, 0.26 M above. These are upper bounds: a copy can be replaced
  by an import only if its namespace, `variable`, `open` and `omit` context agrees, which needs a compile.

## 5. How big is one proof? Import closure of every `*Proved.lean` file (56 files, 41 statements)

Smallest: `AbcInequalityRationalsProved` (project-11) with **2,511 modules, 327,076 lines, 17.1 M characters**; then `EffectiveRothProved` 2,564,
`MordellPlaneCurvesProved` 2,696, `EffectiveSubspaceProved` 2,716, `SkolemPositivityProved` 2,869 modules. Median 3,873 modules; largest
`ZilberPinkHeightsProvedC` / `ZilberPinkConjectureProvedC` with 12,525 / 12,518 modules and about 1.89 M lines (`closures.tsv`). For comparison the
compact GRH edition has 793 modules and 76 k lines.

## 6. Mirror and screenshot

* `github.com/Deicyde/alpoge-dec14` (tag `source-2026-12-12`) is an unmodified mirror of the MIT release, as its README says. Checked: all 100,526
  files under `Arithmetic/` equal the unpacked tarballs by git blob id (nothing different, nothing missing, no clashes between archives);
  `tarballs.sha256` equals the MIT list; only `.gitattributes`, `README.md` and `tarballs.sha256` are extra. Its README dates the files: 7 Dec
  statements without proofs, 12 Dec proofs sent to Sutherland, posted as received.
* The screenshot fragment (a number-field / `Fact p.Prime` setting with thresholds `l T s δ : ℝ`) is from `P/M01690.lean` (present in: project-01 project-02 project-03 project-04 project-05 project-06 project-07 project-08 project-09 project-10 project-11 project-12 project-13 project-zilber-pink ).
  What it shows: the declarations the authors wrote (`def w516496`, `theorem w201001`, also `private theorem w046215`) and their own types (`v129527`,
  `w158898`) are numbered; binders (`p K m r l T s δ`), Mathlib names (`Submodule.span`, `Submodule.mem_iInf`, `Fact`, `Iff.rfl`) and tactics are not;
  there are no docstrings. That is a renaming of the project's global declarations and a removal of comments. It makes the code hard to read, which is a fair
  complaint. Why it was done (hiding, shrinking, anonymising) is not visible in any file.

## 7. Why this was not compiled here

The smallest closure has 2,511 modules. On the GRH tree (Lean 4.35, 795 modules) the build output is 7.6 GB: 2.6 GB `.olean` (3.3 MB per module) and
5.1 GB `.setup.json` (6.4 MB per module, each lists the module's whole import closure). Extrapolated to 2,511 modules that is on the order of 20 GB,
plus about 7 GB for the pinned Mathlib packages (`rev d13f23b7`, Lean v4.34.1), against 12 GB free on this machine. The extrapolation is not
measured on these sources. `alpoge_build.sh` (copy, sandbox, memory fence, disk guard, resumable) is untested and meant for a machine with at least 40 GB free.

## 8. What this says about shortening

The mechanical levers are the renaming (9 to 12 % of the characters, content unchanged), copies inside projects (at most 1.3 %) and dead modules (0.1 %).
None of them touches the mathematics, and none can be claimed without a compile. A proof that is really shorter has to come from the arguments
themselves, for example the master theorem of the abc proof (README section 8).
