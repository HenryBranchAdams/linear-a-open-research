# Independent challenge · HT 123a

31 December 2026. [Original criteria](CRITERIA.md) and [complement test](COMPLEMENT_DESIGN.md).
The comparisons are retrospective. The rates and the compensation test are
subsequent analytical challenges. A query is a logical test. A physical
object supplies at most one independent replication.

**Decision.** The position favors another closing field on the same account.
I cannot demonstrate that its 6[ directly adds the four KI-RO amounts. With
the second count at most two, direct addition to at least six would require
two and every row, even allowing any selection of signed lines. This is a
conditional recovery of scope. A smaller second count could instead point to
whole-unit crediting, a number carried from elsewhere, a different rule or
another entry. A count of three removes the requirement for all four rows.

## Rival reading with both faces exposed

The grouping below uses [GORILA I, pp. 210–213](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=246)
and [C056 corrections](../../056/evidence/READING.md). OLIV and *308 label
separate fields. The signs conventionally read PU-*131a appear as PU-VIN in
the discovery layer. Brackets mark breakage. Reading through the damaged
second and third rows remains conditional.

| Registration | OLIV | *308 | KI-RO |
|---|---|---|---|
| KI-TA-I | 31 | 8 E | 1 X? |
| PU-*131a | 31 J? | 8 E? J? | X? / 1? A? / 2? X? / further alternatives |
| SA-RU | 16 | 4 A?[ or 4 X?[ | J E |
| DA-TU | 15 | 4 E | J E |
| Closing group | KU-RO 93 J | *308 · KU-RO [2]5 H | KI-RO 6[ |

**Literal functional reading under the whole-credit rival.** Four labels,
each followed by olive registration, *308 registration, balance. Close
olives, close *308, register the balance after crediting whole *308 units
separately per label. The holder recorded what was entered for each of four
accounts and what would remain unsettled if only each account's whole units
counted. The written fractional *308 sum could still serve as the exact
quantity handled. Which party owes anything, whether any delivery took
place, and whether these labels identify people are all inferred or open.

On the [C049 rival](../../049/rival/REPORT.md) branch with q = 2,
J = ½, E = ¼, X = 1/12 in all three places, H = ⅓, the four balances
sum to 4⅔. If they and *308 share one unit they define a gross of 30.
The closing balance is 30 − 24 = **6** by row or 30 − 25 = **5** if
pooled first. A positive fraction after six refutes the first prediction on
this calibration. A free carried amount of 1⅓ instead gives six under
exact addition. That quantity has no independent source. The alternative
[compensation across faces](OFFSET.md) constrains the carry, with different
predictions for missing marks. All these readings could describe an office
issuing amounts against allowances or collecting them against assessments.

An **additional individual entry** of the same size range as the rows would
be below four for q ≤ 3, incompatible with at least six. An unconstrained
new account need not obey that bound. It requires its own unmarked change
of reference or scope. A hidden carry likewise needs one new value. Whole
credit needs a common unit and a local rounding convention. A prior version
of an entry left in a closing total needs an actual revision event and a
previous value. Equal word counts or equally good fits do not equalize
these costs. The rates audit [here](AUDIT.md) can reject a proportional
adjustment on the basis of a.4 alone even if the final number is separate.

## Exact sensitivity

[scope.py](scope.py) starts with k = (1+x, q+y, C, C), proper positive
tails, q in 0…3, C free or ¾, x and y free or equal. Each row may enter
positively, negatively or be omitted. For a fixed assignment combine the
coefficients of identical variables. The constant plus all negative
coefficients and the constant plus all positive ones give the two open
endpoints, or a singleton for zero variation. Interpolating each variable
from the minimizing to maximizing end gives a witness for every interior
point. Every positive decision reconstructs an explicit choice and checks
the original signed sum. No target value was used to select a row.

| q | Exact 6 or any ≥ 6, all four tail settings | Exact 7 | Count within ½ of 6, C free / ¾ |
|---|---|---|---|
| 0 | none | none | 0 / 0 |
| 1 | none | none | 1 / 0 |
| 2 | ++++ | none | 3 / 3 |
| 3 | ++++, ++0+, +++0 | ++++ | 10 / 6 |

A zero omits the corresponding named registration. The five variant,
one-unit tolerance, full inclusion and opening balances are in the
[results](results.jsonl). In the open C model even a carry up to one unit
permits three q = 2 selections. At C = ¾ dropping either last row needs
more than ¼ extra. Any nonnegative carry without a ceiling can fit a bare
six somewhere for every one of the 81 selections at every q. This includes
an empty subtotal. The test gives the credit rule no independent gross or
nonnegativity condition on its pre-carry subtotal.

Rounding the full sum uses its continuous range. Individual whole-unit
floor, nearest with ties up and ceiling depend only on whether the proper
tail lies below, at or above ½. The script checks witnesses in all three
regions. With q = 2 and x = y, per-entry nearest can give 3, 5 or 7
(5 or 7 at C = ¾). Unequal tails reopen six. An ordinary half-unit
ceiling can fit six on the illustrative calibration but misses the *308
closing. See [C055](../../055/formal/sources/ROUNDING.md) for the finer
grid and HT 104 control. A close fit after changing the accounting unit
only for the disputed closing supplies no independent validation.

## Evidence ledger for ellipsis and controls

[screen.py](screen.py) uses all 1,721 records of the
[C049 offline reader](../../049/reader/read.py) from the
[mwenge/lineara.xyz](https://github.com/mwenge/lineara.xyz) discovery
derivative. See [C049 comparison](../../049/comparison/REPORT.md) for
source credits and caveats. Preserve the checksum, count the HT 123+124
join once, collapse a/b suffixes for provisional carrier counts. Exclude
erased HT 86b and KH 105 as in [C049](../../049/pairs/NOTES.md), leaving
433 tablet-coded records. Other genres remain eligible for cue discovery.
A line break or divider can separate a label from an amount. Erasures,
damage and editorial marks are not silent restorations. Bare KI stays
distinct. The index contains overlapping reports and occasionally misses
an apparatus qualification.

The broad screen has 37 KU-RO tokens, 30 without a gap character. Twenty
have later labelled amounts before another cue, counting across boundaries
for discovery. A resource can intervene before the first amount. Exact
grapheme identity with a labelled amount before the cue gives just three
same-face repetitions, shown first. A second traversal tests the other
face. These wider searches allow combinations ineligible for primary
scoring. Printed page references below use [GORILA I](https://lineara.xyz/papers/GORILA-Vol1.pdf)
unless indicated.

| Passage | Indexed lead and plate check | Decision |
|---|---|---|
| HT 118.1–5 p. 201 | KI 10, 4, 1 then KU-RO 30 KI 15[. No fourth KI group. Main 15, 6, 4 or 5, 10. Overwriting. | Predict KI 15 on the three visible entries. Compatible at the break. Exact main 30 only by omitting the second row with alternate 5. That subset predicts KI 11, short of even 15. A further KI value on the fourth row would be supplied. |
| HT 123a.1–9 pp. 210–211 | KI-RO repeated four times, KU-RO twice, final KI-RO uncued. | Exposed target with disputed tails and broken end. |
| PH(?) 31a.1–4 p. 319 | *21M 1 before KU-RO, *21M 5 after. Initial and internal damage, final *21F 3[. | Only one direct earlier pair. No secure exhaustive coverage. |
| HT 116a/b pp. 193, 195 | Reverse KU-RO GRA 100[ followed by *304 15? and A 302 17. *304 12 and 3 on a. | Conditional 15 without a second KU-RO. A 302 needs family pooling and the reported microscopic 5. [C049 review](../../049/pairs/NOTES.md). |
| HT 123b.6–7 p. 213 | KU-RO 20 KI-RO 5[. Opposite-face screen would count all five KI-RO entries on a. | That would include the very closing under test. No evidence for treating both as rows. |

The remaining opposite-face repetitions each have only one direct earlier
pair in that search. No other same-face candidate with two or more visible
antecedents passes the prespecified complete-reading criteria. **Zero
primary scores**, including zero secure falsifications of ellipsis. Pairs
and line assignments must be checked independently of this screen.

Five same-label final controls without a KU-RO anywhere on the face show
the danger of treating last position alone as a closure.

| Passage | Candidate numbers | Why the simple rule fails or is unresolved |
|---|---|---|
| HT 27b p. 51 | RE 14, 70 → 40 | Gap, vacant space, PA-SE section, uncertainty before the last count |
| HT 28a p. 53 | OLE+DI 1, 3 → 10 | Clean indexed integers disagree, I-TA-JA opens a distinct entry |
| HT 28b p. 53 | VIN 4, 6 → 3 and possibly E[ | Different headings and a further broken sign |
| HT 45b p. 87 | KU E, E → E | A ruling divides the groups |
| HT 140 pp. 236–237 | OLE+U 3, 1, 2 then KA-PA J[ and ]OLE+U 6 J | Visible explicit labels alone miss J |

HT 140 is a **conditional uncued match**. If KA-PA's amount is exactly J
in that same unit, the gap adds nothing, and neither KA 1 enters the sum,
then 3 + 1 + 2 + J works. Either extra 1 would break it. The reading of
the end, the KA entries and the inferred unit matter. Compare
[GORILA V p. 75](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=128)
and Montecchi 2019 pp. 132, 150, 284. This is a post-selection test.

## A correction can look like a discrepancy

On [HT 127b pp. 218–219](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=254)
after vacant space the sequence KU-RO *307 156, KU 72, *572 24, KI+MU 15,
*301? 11 adds to 278. Including the erased KI+MU? 14? before KU-RO 292
gives exactly 292. [Montecchi 2009, pp. 38–39 n. 39](https://www.academia.edu/420496/Le_frazioni_gli_errori_di_calcolo_e_le_unit%C3%A0_di_misura_nella_documentazione_in_lineare_A)
discusses the erasure and credits Consani and Negri 1999 p. 108.
[C028](../../../history/022-031/iterations/028/REPORT.md) gets 291 by
including the earlier 13[ across the break but excluding the erased 14.
Crossing that break and raising the prior amount to 14 is an arithmetical
alternative. Counting another erased ten on b.5 yields 288 before any
other additions. A stale subtotal is possible, but chronology needs
separate evidence. The index identifies explicit double-bracket erasures
on six records and only this one with KU-RO. It misses known palimpsests,
so that count cannot estimate how often errors follow revisions.

## Replay

Run `python3 -B research/iterations/061/challenge/check.py` from the root.
[results.jsonl](results.jsonl) contains one named result per line. In
screen.cues the fields are record, token, gap-free cue, amount position,
then later labels. Repeats and controls list earlier label positions then
amounts, null for unscored numbers. Across records include the other face.
Kiro lists token, gap-free flag, directly following amount and two prior
amount positions. In scopes, counts give signed then unsigned assignments.
Rounded values are down, nearest, up. [COMPLEMENT.md](COMPLEMENT.md) covers
the triplet profiles. [OFFSET.md](OFFSET.md) documents all 56 further SMT
tests and [AUDIT.md](AUDIT.md) the four continuous rate branches.
