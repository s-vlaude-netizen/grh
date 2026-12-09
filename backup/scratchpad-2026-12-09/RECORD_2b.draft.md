## 2b. A measure that renaming and packing cannot move

Characters and lines can be changed without changing the proof: a name can be spelled shorter (`Finset.sum_comm` to `a1`), code can be packed onto long lines, `fun` can be written `λ`.
`compact-tools/tokenscore.py` counts what none of that touches: the number of Lean tokens over the files that `Main` reaches (a name, a numeral, a string or an operator counts one, whatever
its length; comments and whitespace do not count). It goes down when text is really gone (a dropped import, simp argument, lemma, `have`) and up when something is added (an alias, a
notation, a bracket that packing needs). A `;` is not counted: it is a separator that a line break replaces. `python3 -I compact-tools/tokenscore.py --selftest` checks these invariances on a small sample. The lexer is a regular expression, not Lean's
parser, and the same code measures every edition, so differences between editions mean something, absolute values are only roughly Lean's.

**History of the definition.** The first version counted every `;`. The formatted edition of `mhuisi` (the authors' text laid out again) showed that this made the score depend on layout: a `;` between two tactics became a line break and the count fell, or the other way round. Since 2026-12-09 a `;` is not a token, and all figures in this file and in `RECORD_STATUS.md` use the corrected definition. `<|`, `$` and `|>`, which stand for parentheses (`f <| g x` for `f (g x)` has one token fewer), are still counted; the last-but-three column of the layout table counts them, so that a lead made with them can be seen.

Measured {{TS_DATE}}, reference the authors' compact edition. First the size, then how much of each lead is content (fewer tokens) and how much is spelling (shorter tokens),
ln(chars / chars_ref) = ln(tokens / tokens_ref) + ln((chars per token) / (chars per token)_ref):

{{TS_TABLE1}}

{{TS_TABLE3}}

Layout, and constructs worth a look (counts of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `ofReduceBool`, `skipKernelTC`; of `run_cmd`, `#eval`, `initialize`, `include_str`,
`IO.`; of `macro`, `notation`, `syntax`, `alias`, `elab`):

{{TS_TABLE2}}

{{TS_TABLE4}}

Reading:

* **Leaderboard #1** has no lead in characters ({{LB1_CHARS}}) and {{LB1_TOK}} more tokens than the authors' edition (the brackets that packing needs); {{LB1_LONG}} of its text lies on lines of more than 100 characters,
  the longest of {{LB1_LONGEST}}. Its 49,372 lines are layout.
* **Pull request #3** has {{PR3_CHARS}} fewer characters and {{PR3_TOK}} more tokens: its tokens are {{PR3_CPT}} shorter (mean identifier length {{PR3_ID}} characters against {{BASE_ID}}), it carries {{PR3_DEV}} aliases and notations against 8,
  and {{PR3_LONG}} of its text lies on long lines. As text it is the authors' edition with names, layout and synonyms changed ({{PR3_DICE}} of its 8-grams are the authors'; the rest is merged files, aliases and brackets).
* **Astra** has {{ASTRA_TOK}} fewer tokens and as many characters per token: all its lead is content (seven proofs).
* **This tree** has {{OWN_TOK}} fewer tokens than the authors' edition. Of its {{OWN_CHARS}} fewer characters, {{OWN_STYLE}} is spelling (namespace prefixes dropped where the namespace is open, one `noncomputable section` for many
  modifiers, ...), which is what `COMPACT_LOG.md` says in words ("notation only"). By this measure the first round ({{R1_REMOVED_CHARS}} characters fewer than the authors' edition) took out {{R1_REMOVED_TOK}} tokens, that is, it was almost entirely spelling; the second round took out another {{R2_REMOVED_TOK}} tokens
  ({{R2_REMOVED_CHARS}} characters), which is content.
* None of the {{N_TREES}} trees contains one of the unsound or compile-time constructs listed above. (This is a scan of the text; what decides whether a proof is accepted is the challenge's comparator.)

I do not call any of these entries cheating. The challenge's scorer counts lines; it does not forbid renaming or packing, and the entries follow it. The token score does not judge them; it shows how much of their lead is
layout or spelling and how much is less text, and it applies to this tree in the same way (the paragraph above). A cruder count, every word and punctuation mark separately (so that `Finset.sum_comm` counts three, the last
column of the first table), gives the same order among the trees that keep the authors' names; it puts pull request #3 {{PR3_CRUDE}} the authors' edition, which is no lead of anything like 27 %.
