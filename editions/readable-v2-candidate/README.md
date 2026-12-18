# Readable edition, version 2 (candidate: NOT verified yet)

Second round of functional names on top of the verified readable edition v1 (`../readable`): 523 declarations (Hecke 129, Weil 113, Bessel 171, Tate 61, Hodge 49) get names that say what the object is
(`heckeCoset` -> `doubleCosetOperator`, `weilRep` -> `oscillatorRep`, `tateModule` -> `rootsOfUnityModule`, `hodgeFil` -> `tAdicFil`, `IsBesselFunction` -> `IsEquivariantFunction`, ...).
Rules: `riemann-lean/maps/functional_glossary_v2.tsv` and `rename_fixups_v2.tsv` in the `math` repository; the old/new table is `names.table.tsv` (first sentence of each declaration's doc comment included).
Names that are the standard name of a different, precisely defined object stay (Siegel-Weil formula, Weil pairing, the objects of Tate's thesis), and so do the Bessel names whose meaning the doc comments do not settle.

**State (2026-12-18 12:52 UTC): the build of this tree has started; nothing is verified.** The edition becomes `../readable` only after its own full build, the axiom check of the five theorems, the export
(the `Challenge` export has to stay byte-identical) and the six-kernel comparator run have passed; until then `../readable` (v1) is the verified edition. The tree was made by the exact renaming of
`riemann-lean/compact-tools/rename_consts.py` from the references of the v1 build, checked by `check_name_map.py` (no duplicate, no clash with an existing name, no capture, no hit in Mathlib's sources) and by
`leftover_scan.py` (no old name left in the code).
