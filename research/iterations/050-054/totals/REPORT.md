# B and the two possible DA-I endings

**A fifth appears once, only when the scan ignores damage.** No gap-free sum in this search picks it. The exceptional result joins two possible end-of-list amounts at separate sites. Both fit rounding after pooling, but the rounding choice changes what B can be.

## Search without a proposed word for a total

The 049 normalized glyph tokens contain 41 B signs on 28 records, counting repeated signs and expanded spellings. This differs from a count of raw characters and from a count of quantities. Of these records, only HT 27a has KU-RO. Its two B amounts follow the integer ending. They do not enter a preceding sum. Putting them after a proposed leading total fails by hundreds, whether that total is 335 or 355.

I decoded whole numeral glyphs, kept fractional signs symbolic, joined a fractional tail to a preceding numeral, expanded DD and JE, and searched every contiguous group of at least three amounts in each parsed run. Either end was allowed to be the sum of the others. Runs stop at a section rule, doubled-bracket deletion, unsupported numerical glyph, and in the strict scan any token bearing the gap mark. The relaxed scan removes gap marks and can mistakenly join quantities on opposite sides of a gap. Signs other than B use the working assignments in scope.py drawn from [Corazza et al., table 8](https://www.sciencedirect.com/science/article/pii/S0305440320301357). The usual test interval 0 < B < ¼ is a modeling choice.

| Screen | Directed comparisons | Nonzero B coefficient | Solvable with other assignments | B inside interval |
|---|---:|---:|---:|---|
| Strict | 2,844 | 175 from 11 faces | 175 | ⅛ twice, 3/16 once |
| Relaxed | 5,984 | 409 from 23 faces | 385 | Same three plus 3/20, 1/15, ⅕ and 5/24 |

The 24 unresolved relaxed comparisons need additional signs on KH 9, KH 12 or KH 61. Neither direction yields a sixth in the solvable set. None of the three strict candidates is a labeled KU-RO sum. HT 23a permits selecting two or three of five consecutive H amounts against the preceding B. PE 2 permits setting 1 + F equal to E + E + J + B. These choices have no independently marked endpoints. Comparisons overlap and often mix different commodities. They are an intentionally generous search for hypotheses.

**Positive control.** With J left free and all other fractions required to cancel, HT 104 gives 45 + J + 20 + J + 29 = 95, hence J = ½. Three unmarked windows also give that value (HT 32, HT 50a and HT 115b). Numerical coincidence alone cannot identify a total. In particular, the exact consecutive quantities J, J, 1 can occur in an ordinary list.

## Why the KH 13 result matters and why it is unsafe

[KH 13](https://www.lineara.eu/documents/KH-13/) has surviving quantities 2 J, E L₂, B and 3. The reading ]-DA-I is insecure, as [the printed discussion](https://www.bruna.nl/images/active/InkijkPDF/cb/9789402158052.pdf#page=34) makes clear. DA-I and 3 sit on separate damaged lines. The raw transcription has A304 before B, the normalized tokens include *303 as well. Consult GORILA III pp. 42–43 for that discrepancy. Neither encoding proves all entries share a measure. Even a missing initial whole numeral before E L₂ would upset this fit.

If the first three surviving quantities alone form an exact sum, J = ½ and E = ¼ imply **B + L₂ = ¼**. The pair ⅕ and 1/20 fits. So do 5/24 and 1/24. A fixed 1/20 is necessary to infer a fifth from this equation.

The only other bare DA-I alias in the index is [HT 12](https://lineara.eu/documents/HT-12/). Its visible amounts before 50 are 5, 5, 1, 30, 5, 3, 1 and K. The first seven already make 50 and K is positive. Exact pooling fails. A [published online interpretation](https://linear-a.ai/lexicon/DA-I/) already associates DA-I with an aggregate. I do not adopt that site's language identification. Longer forms include A-RE-DA-I on HT 29 and TE-ME-DA-I on THE tab. 5. A longer word is a live alternative at KH 13.

| Common rule | HT 12 | KH 13 assuming no loss |
|---|---|---|
| All terms exact | Fails for positive K | B + L₂ = ¼ |
| Add then retain whole part | Works for 0 < K < 1 | ¼ ≤ B + L₂ < 5/4 |
| Round nearest with halves upward | Works for 0 < K < ½ | −¼ ≤ B + L₂ < ¾ |
| Discard fractional parts before adding | Gives 50 | Gives 2 and fails |

For L₂ = 1/20, pooling then flooring imposes B ≥ ⅕. Nearest-integer rounding admits both ⅕ and ⅙. If 0 < B < ¼ and 0 < L₂ < ⅛ the rounding condition holds automatically. Another rival is to count only whole-bearing entries. Such a selection would discard K on HT 12 but also E L₂ and B on KH 13. No identified procedure licenses keeping just the KH fractions.

## Control for selecting convenient endpoints

After finding the pair, I fixed a single comparison per face for the main test. Require exactly one run containing any amounts in the relaxed parse, at least three amounts, and a final integer preceded by a multi-sign label without a plus sign. Take the last intervening label after the previous amount. Use the published working numbers including B = ⅕ and L₂ = 1/20. All rows below are retrospective.

| Last label | Faces | Exact | Pool then floor | Nearest | Floor rows first | Previous amount | Largest prior |
|---|---:|---:|---:|---:|---:|---:|---:|
| KU-RO | 8 | 4 | 4 | 4 | 3 | 0 | 0 |
| DA-I | 2 | 1 | 2 | 2 | 1 | 0 | 0 |
| Other | 40 | 0 | 0 | 0 | 0 | 10 | 8 |

HT 9b and HT 11b have marked damage in the opening labels, outside their summands. HT 85a has a break at KU-RO and 66. HT 104 has no gap mark. Misses are HT 25b (prior 16, then 28 + 24 = 52), HT 88 (20 + 6 + 7 before the six ones), HT 102 (gap at the first 33, residual +10) and HT 119 (residual −1). Resetting the scope before 28 or before the six ones fixes the first two. HT 88 has an independent blank and KI-RO, documented in 049 reader/README.md. No ad hoc reset is counted in the table.

Dropping every gap-marked face leaves KU-RO 1/3, DA-I 1/1 and others 0/8 with pooled floor. The last DA-I is HT 12 alone. Permitting separate runs on one face adds HT 117a, giving KU-RO 5/9 and others 0/45 in the relaxed test. Allowing single signs or compounds gives three other pooled-floor hits in 108 cases (HT 45a, HT 63, KN 2). The multi-sign filter matters. Face labels, commodity types, list lengths and preservation differ, so these controls provide no calibrated significance level.

**Decision.** Keep DA-I as a possible list-ending label. Keep pooled arithmetic, alternate scopes, and separate categories live. Do not use KH 13 as independent confirmation of a particular B, or assign receipt, issue or debt to either ending.

## Reproduce

Run from this folder with Python 3.10 or later.

```sh
python scope.py > scope.txt
python sensitivity.py > sensitivity.txt
```

scope_inputs.json freezes the 437 records selected from iterations/049/reader/annotated.jsonl, retaining tablets and all normalized B records. To recreate it, supply the path to that JSONL as the argument to scope.py. strict.json and loose.json retain KU-RO target and B-containing windows, with offsets and signed equation coefficients. terminal.json records all 50 main comparisons. The six columns printed by sensitivity.py are exact, pooled floor, row floor, nearest, maximum and previous. The fractional-ending sensitivity there uses the residual interval [0,1) as an exploratory tolerance only. In the main integer test that interval is exactly equivalent to flooring. These are tests on the inherited index, not a critical edition.
