# Could the two faces absorb one another's differences?

**Retrospective supplementary challenge.** [Montecchi 2009, pp. 37–38](https://www.academia.edu/420496/Le_frazioni_gli_errori_di_calcolo_e_le_unit%C3%A0_di_misura_nella_documentazione_in_lineare_A)
raises possible compensation. [Montecchi 2019, p. 146 n. 553](https://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=157)
cites that discussion and gives 27 + J + E + F + L₂ + A on b. Her discussion
leaves the item *308 or *188 in doubt. The printed sum differs from adding
all the groups in [GORILA I, pp. 211–213](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=247)
by J + E if the disputed ten is included. I checked the printed sum and the
running copies. Preserve both inputs. This comparison takes no view on the
cause of the difference. See [C049 on the divider](../../049/analysis/REVERSE.md)
and [C056 on E? J?](../../056/evidence/READING.md).

**Operational rival.** Record a balance for each of the four registrations
on a. Carry a variance on b into the last KI-RO on a. The final amount can
then exceed the sum of all four balances while accounting for quantities on
both faces. That needs a shared unit, shared operation and a reason for
pooling. It is silent on whether the institution owes the balance.

## Test and premise key

In [crossface.py](crossface.py) and the [SMT files](offset/queries/full_two_or_more.smt2),
each assertion is named in a preceding comment.

* J, E, JE, F, L2, A, H, x, y and t are proper positive fractions. JE is
  c = J + E by add_JE. Calibration HT104 uses 45 J + 20 J + 29 = 95 to
  set J = ½. E_value takes ¼ except for the sensitivity check. q ranges
  over 0, 1, 2, 3 as in the a.4 review. x and y are KI-RO tails on a.2,4.
* a9_extra d in [0,1] permits 6, a positive tail or 7. b6_extra r in
  [0,1) permits 5 and a tail. These are model bounds on breaks. b3 z is
  10 or 0 for a divider. b_gap m ≥ 0 covers possible extra terms on b.
  b1_tail n = J + E counts the full b.1 JE. Setting n = 0 reproduces the
  shorter printed aggregate without locating any omitted JE on the clay.
  point and reverse select the branches.
* front_error u = 6 + d − (1 + q + x + y + 2c).
  back_error v = (11 + 1 + n + 4 + 1 + z + J + L₂ + A + E + F + m) − (20 + 5 + r).
  This uses the b.1, b.2–3, b.3–4 and b.4–5 groups in order. Direct closure
  sets u = 0. Compensation sets u = v. Both conventions are tested against
  their negations. positive demands u > 0, negative u < 0.
* In the divider branch only, F_value = ⅛ and L_bound < ⅛, A_bound < ½
  follow the [C049 sensitivity](../../049/analysis/REVERSE.md). In the
  narrower linked test below use F_value = ⅛, AL gives A + L₂ = ⅛, and
  no_extra_b and no_extra_goods set m = w = 0. other_goods w ≥ 0 allows
  extra *308 on a.5. copied, goods_EJ, same_closing and HT93 are exactly
  the linkage hypotheses below. count, ends, gap, predicted and block
  query outcomes. Independent reconstructions and all saved Z3 witnesses
  are checked by [check.py](check.py).

**If the point counts ten and the full groups count**, compensation reduces to

    d + r = q + x + y + F + L₂ + A + m.

Consequently **q ≤ 1**, the two endings cannot both be bare, and q = 1
needs d + r > 1. The reverse excess exceeds 2½. In contrast a direct
six or more needs q ≥ 2. This separates the two readings without linking
any a.4 tail to a.5. The printed shorter aggregate subtracts ¾ on the
right, allowing q = 2. With full groups, smaller E, a second lost unit
on b or a 3:1 conversion can each admit q = 2 separately. See the
[reconstructions](offset/independent.json). No such change was selected
by independent evidence.

**If the point is punctuation**, with full groups and the divider bounds,
v = m − 6½ + F + L₂ + A − r, strictly below m − 5¾. Positive compensation
needs more than **5¾ missing units**. This is sharp. Take d = r = 0, q = 3,
x = y = ¼ − ε/2, A = ½ − ε/2, L₂ = ⅛ − ε/2 and m = 5¾ + 2ε. Then
u = v = ε. Even negative compensation needs m > 4¼ because u > −1½.
Compare the gap of ¾ to 1⅜ needed for b's KU-RO 20 alone in C049. A
different scope can avoid the larger gap. No gap capacity is inferred here.

## Make the two accounting hypotheses give incompatible completions

Combine deliberately strong assumptions from previous work. Use ten,
x = y = t = X, E + J on a.3–4, goods 25 + H closed, no extra entries,
HT 93a interpreted as J + H ≤ 1, the same H after b's 5, F = ⅛ and
A + L₂ = ⅛. The goods equation gives H = ¼ + X and 0 < X ≤ ¼.
The latter two fractions A and L₂ need not equal X.

| Rule | Forced outcome on a.4 and a.9 | Main weakness |
|---|---|---|
| Direct | q = 3, d = 0, X = ¼, H = ½ | X collides with E and H with J, three whole strokes doubtful |
| Compensate full b | q = 0, d = X | Requires a positive continuation and disputed ten |
| Compensate shorter b | q = 1, d = ¼ + X | Needs a smaller b sum and a positive continuation |

Indeed direct gives 5/2 + q + 2X = 6 + d. Compensation gives d = q + X
or d = q + X − ¾. Blocking the displayed projections leaves no solutions.
The linked predictions need the added hypotheses. For instance freeing t
or allowing another *308 contribution can reopen one stroke on the full
compensation branch. An exact 6 with the full groups and both ends bare
rejects the broad compensation rule even without this linkage. Disputed
marks shared by these tests cannot count as multiple independent successes.
