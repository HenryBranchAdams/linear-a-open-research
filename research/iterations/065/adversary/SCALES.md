# What an exact consolidation would cost

Suppose HT 86a lists **selected whole postings** from HT 95 grouped by
exact row label. Permit unknown units and avoid using a direction of
movement. The stronger hypothesis that *all* the postings contributed
will emerge as a special case. Treat a variant-name match as a separate
experiment.

The baseline assignments follow the [edition ledger](READING.md).
Call the unit of 95a one, the unit of 95b y, that of 86a above the
rule p (A584), below it q (A580). All are positive reals. The labels
on the two sides of HT 95 line up by spelling, not position.

| Row order on 86a | 95a units | 95b units | 86a units |
|---|---:|---:|---:|
| KU-NI-SU | 10 | 10 | 20 p |
| SA-RU | 20 | 10 | 20 p |
| DI-DE-RU | 10 | 10 | 20 p |
| QA-RA₂-WA | 7? | 10? | 10 p |
| DA-ME | 10 | 10 | 20 q |
| MI-NU-TE | 10 | 10 | 20 q |

The question marks in this table concern identity only. On **both**
95 faces the fourth label in this alignment is actually **QE-RA₂-U**.
Exclude all three fourth-row amounts from the exact-spelling test.
In the merger test assume both spellings represent the same unit or
party. No inference that either is a person is needed.

## Exhausting the histories

For each participating row choose 95a alone, 95b alone or both.
The two written amounts are a and b, the new numeral c. For choices
i,j in {0,1} with i+j ≥ 1 require

    c × p  or  c × q   =   i × a + j × b × y.

There are no hidden quantities, split postings or mixed signs within
the equation. Only the chosen earlier entries are subject to it.
A reverse reconstruction from disaggregating rather than combining
uses the same equations. The number of omissions is a transparent
cost in unobserved membership decisions. It is not a probability.

**Strict consolidation fails even with free units.** KU-NI-SU and
SA-RU would both measure 20 p while their sums differ by ten plain
units for every y. The same contradiction appears with DI-DE-RU.
An independent measure for the 95b amount before its break is examined
below.

[ledger.py](ledger.py) divides each row by c, obtaining an affine
function of y. Equal functions within each block impose no restriction,
parallel unequal ones are impossible, different slopes fix y uniquely.
Intersect these conditions with y > 0. This exhausts 3⁵ and 3⁶ masks.
Whole classes can remain free in y. All SAT witnesses are substituted
into their original rows. The two minimum omissions are checked by
blocking the full projected solution in Z3.

| Matching | Feasible selections | Omitted postings among participating rows | Minimum |
|---|---:|---|---|
| Five exact labels | 28 of 243 | 1 in one selection, 3 in nine, 5 in eighteen | omit only SA-RU 10 on 95b |
| Also match QE to QA | 8 of 729 | 2 in one selection, 4 in five, 6 in two | also omit QE-RA₂-U 7 on 95a |

Both minima force **p=q=y=1**. In the merger case the eight surviving
selections have only five possible scale triples.

| y | p | q | Number of selections | What is used |
|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 1 | Both for the four regular labels. SA-RU from a, QE from b |
| 1 | 1 | 1/2 | 4 | Same upper block. One face per DA-ME and MI-NU-TE independently |
| 7/5 | 7/10 | 6/5 | 1 | First three from b, QE from a. Both for each lower label |
| 7/5 | 7/10 | 1/2 | 1 | Same upper block. Lower pair from a |
| 7/5 | 7/10 | 7/10 | 1 | Same upper block. Lower pair from b |

In particular p ≥ 7/10 and q ≥ 1/2. A literal conversion by small
fractions K+L₂ and B would fail if, for example, each were at most
one quarter of the 95a unit. Without the name merger both scales
below half force **every 95a posting out**. Even a single 10 cannot
be included in a target strictly below 20 × 1/2. The result is a
scaled copy of 95b with p=q=y/2. In neither case can two genuine
instalments be combined at such rates.

## A direct confrontation with a different physical tablet

[HT 120, GORILA I pp. 204–205](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=240)
has DA-QE-RA · DA-ME A584 74 A574 62 JA,
DA-U-*49 · A517 20, KI-RE-TA-NA A580 60 A574 48,
PA-I?-TO? 3 D. The final label is disputed. Its value is unnecessary.
[V pp. 274–275](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=327)
assigns A584 and A580 to the same forms as on HT 86. This is an
external **stress test**. Neither the two pairings nor a conversion
between their columns is given by an equation on the tablet.

Suppose the next A574 entry is proportional to the preceding marked
grain on both occasions, at the same rate in physical units. Set
x = JA with 0 < x < 1. Equal scales would predict 74 × 48/60 =
59 1/5 for the first A574. Even the written integer 62 is too large.
A fixed absolute deduction would predict 74−12 = 62. The tail defeats
it unless one ignores the fraction. A general rate requires

    (62+x) / (74 p) = 48 / (60 q)
    p/q = 5(62+x)/296,    155/148 < p/q < 315/296.

**The permitted ratio is strictly greater than one.** If p=K+L₂
and q=B, all fraction charts with K+L₂ ≤ B fail this proportional
test. Conversely each ratio in the displayed interval gives an actual
proper tail x = 296(p/q)/5 − 62 and the common rate 48/(60q).

* **Merged account.** All eight solutions fail. Their p/q values
  are 7/12, 1, 7/5 and 2. This still holds for symmetric errors up
  to 1/2 in all four quantities or up to one in the two A574 amounts
  alone. The program checks the worst-case bounds. Truncating only
  the A574 amounts is covered by the second bound. Truncating all
  four amounts independently by less than one also cannot reach
  equality. Even 60 × 62 exceeds 75 × 49. The upper ratio is less
  than 61 × 64 / (74 × 48), itself below 7/5.
* **Five exact labels.** Exactly one mask works. KU-NI-SU, SA-RU
  and DI-DE-RU take 95b alone. DA-ME and MI-NU-TE take 95a alone.
  So p=y/2, q=1/2 and y=p/q. For instance x=1/2 gives y=625/592,
  p=625/1184 and q=1/2. No label combines amounts. Moreover the
  upper block of 86a then comes from the A-DU side under A-KA-RU,
  and the lower A-DU block from the DA-DU-MA-TA side. This conflicts
  with a requirement that the heading stay fixed. It does not
  interpret the heading or restore the gap on 95b.

**If SA-RU 10 on 95b uses its own unit z** before the damaged sign,
the exact five-label sum without the HT 120 constraint becomes possible.
It requires y=1+z and p=q=(1+y)/2 > 1. For example z=1/2, y=3/2
gives 5/4 for both scales. The merged sum still fails. Even permitting
omissions and a separate z, no merged mask passes the HT 120 comparison.
A split may remove uniqueness in the unmerged comparison. However
p,q < 1/2 still requires p=q by KU-NI-SU and DA-ME, precluding the
proportional constraint.

### What changes the HT 120 test

These are scope changes, not readings of the clay. Count A517 as
A574 at par only in the relevant alternatives. The label DA-U-*49
separates its 20 from the earlier pair. A distinct label also precedes
3 D at the end.

* Add 20 to the first A574. The only surviving merged ratio is 7/5,
  requiring JA=22/25. Add it to the second A574 instead and none works.
* Add 3+D to the second A574, with 0 < D < 1. Now p/q=1 is possible
  only if 60 JA−74 D=54, hence JA > 9/10 and D < 3/37. A witness
  is JA=19/20, D=3/74. Adding the extra 20 to either side as well
  leaves no surviving ratio.
* If A574 on HT 120 is an independent product, these constraints
  disappear. The example demonstrates a cost of combining the two
  hypotheses. The clay alone requires neither one.

### Audit

`python3 -B research/iterations/065/adversary/ledger.py` regenerates
the queries privately, compares the 25 results and replays the archives,
including five reduced conflicts and 44 deletion witnesses. Pass a
new directory as an argument for regeneration. Query labels *exact*
refer to the five exact spellings. *merged* adds the QE/QA assumption.
The letter Q in a row ID denotes that disputed row. Lower-case q is
always the lower-block unit. Membership variables a0,b0 etc. follow
the table, skipping that row when absent. Inactive variables do no work.
