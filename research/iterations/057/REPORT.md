# C057 · Can any fixed rate explain HT 123a?

31 December 2026 · [Design](BRIEF.md) · [Evidence and row table](../056/REPORT.md) · [Code](schedules.py) · [Fixed-rate cases](prices/results.json) · [Order cases](rank/results.json)

**Changing four to another rate cannot fix either sign of a uniform proportional adjustment if the four KI-RO entries sum to at least six and the fraction premises below hold.** This is a different test from C056. It uses the terminal six, leaves the second KI-RO amount free and never requires the goods to sum to 25 + H. A fixed offset, a different scope or a different valuation of JE can alter the result.

## What was tested

Use [GORILA I, pp. 210–211](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=246) with the [C056 qualifications](../056/evidence/READING.md). Consider expected goods aO for olive amount O, observed goods M, and a signed correction of b times the row's KI-RO quantity. The two rates a and b are positive and unknown. One equation must hold on each row with the same sign and rates. The two signs are competing accounting conventions. Neither establishes who received anything.

| Row | O | M | KI-RO |
|---|---:|---:|---:|
| 1 | 31 | 8 + E | k₁ |
| 2 | 31 + J | 8 + V | k₂ |
| 3 | 16 | 4 + t | C |
| 4 | 15 | 4 + E | C |

Assume 0 < J < 1, 0 < E < 1, **any** 0 ≤ V < 1, 1 ≤ k₁ < 2, k₂ positive, 0 < C < 1 and K = k₁ + k₂ + 2C ≥ 6. C denotes the two identically written JE tails. The minus case additionally uses C ≤ ½ + E, as follows from ordinary JE addition and transferring J = ½ from HT 104. The plus case needs no such calibration. The damaged [KI-RO closing](../055/formal/sources/ROUNDING.md) has no separate KU-RO cue. Its scope is a major assumption.

## A proof from rows 1, 2 and 4

The third row's goods quantity can remain unread. Only its KI-RO tail is used. Write d₁ = bk₁, d₂ = bk₂ and d = bC.

**Add the adjustment, aO = M + bKᵢ.** Subtract twice row 4 from row 1 and compare rows 2 and 1. These give d₁ − 2d = a + E and d₂ − d₁ = aJ − V + E. Consequently

    bK = 3d₁ − a(1 − J) − V < 6b.

This contradicts K ≥ 6. With an intercept p in aO + p, the identity gains p on the right. A necessary condition then is p > a(1 − J) + V.

**Subtract the adjustment, aO = M − bKᵢ.** The corresponding equations give 2d − d₁ = a + E and d₂ − d₁ = V − E − aJ. Since d₁ ≥ b and C ≤ ½ + E, we have a + E ≤ 2bE. Thus b > ½. The closing implies

    V − E − aJ = d₂ − d₁ ≥ 6b − 2d − 2d₁
                          = 6b(1 − C) + 2(a + E).

It follows that V > 3(1 − C) + 3E ≥ 3/2. This contradicts V < 1. Both arguments work even if the first or second disputed fractional sign at a.3–4 was never present.

The code checks a **relaxation** in linear real arithmetic. It treats z = aJ as any number between zero and a. It uses bounds on scaled amounts and valid implications of C ≤ ½ + E instead of multiplying unknowns. Every original solution would satisfy the projected conditions. Unsatisfiability excludes the original model. Satisfiable projected cases alone cannot validate the physical equations. Compare [plus](prices/queries/short_unreadable.smt2) and [minus](prices/queries/over_unreadable.smt2).

## Three direct checks of where the proof breaks

The [independent constructions](schedules.py) use rational arithmetic in all four original equations. In each example J = ½ and t = E + a. The table reports mathematical possibilities under changed premises.

| Change | Sign | a | p | b | E | V | C | K |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Require only five up to the next integer | + | 7/20 | 0 | 4/3 | 1/4 | 1/4 | 3/4 | 177/32 |
| Free JE from the upper bound | − | 1/10 | 0 | 63/25 | 1/100 | 51/100 | 251/252 | 1529/252 |
| Allow a positive offset | + | 53/200 | 17/40 | 1/5 | 1/4 | 1/4 | 3/4 | 97/16 |

For example the last row needs k₁ = 39/20 and k₂ = 209/80. This is a witness for an affine relation. It gives no independent reason to insert an offset.

## If only the ordering is common

Replace aO by any strictly increasing positive F(O) and bKᵢ by any strictly increasing positive D(Kᵢ) on the observed values. Now test a narrower reading package. Use the C056 sums, C = J + E, q ≤ 2, K ≥ 6, at least one of x and y no larger than t, V either E or E + J, and J + H ≤ 1. The last inequality is a cross-object hypothesis motivated by [HT 93a](../049/analysis/CHAIN.md). No fixed J or E is needed for this direction test.

1. Four proper tails force q = 2. The six therefore gives x + y ≥ 3 − 2C. Since one tail is at most t and the other is below one, t > 2 − 2C.
2. Goods closure gives H = 2E + V + t + m − 1 > 1 + V − 2J. Hence V < J. This excludes E + J, leaving E under the binary reading. It cannot exclude every intermediate value.
3. Row 2 now has more olives and the same goods as row 1. Its KI-RO quantity is larger. Only F(O) = M + D(Kᵢ) can increase. [A model exists](rank/queries/rank_short.smt2). [The other sign fails](rank/queries/rank_over.smt2).

Independent check of existence under the rank assumptions: take J = ½, E = ¼, V = E, x = y = t = C = ¾, H = ½ and m = 0. Taking D to be the identity gives corrected goods 5, 5½, 10 and 11 in increasing olive order. This deliberately uses equal values for X and JE and reaches the J + H ceiling. Other witnesses are stored in the register.

Dropping just the [component linkage](rank/queries/over_release_one_component.smt2) or the [ceiling](rank/queries/over_release_ceiling.smt2) allows the other sign. This revises the priority for fieldwork. Seek independent evidence for KI-RO scope and tail identity before inferring an adjustment direction.

Run `python3 -B research/iterations/check_056_060.py` from the root. To write a separate copy run `python3 -B research/iterations/057/schedules.py /tmp/ht123-models`.
