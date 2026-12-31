# If JE is one symbol, what still follows?

P15, 12 December 2026. This is a conditional synthesis across records with disputed scopes. It tests a rescue of the two direct sums. It does not resolve the ancient fractions or confirm the proposed history of calculation.

## Keep five questions separate

1. In [HT 104](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=207), ordinary addition under KU-RO implies J = ½. In [HT 9a](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=55), the editor reports the final unit stroke after the fraction. Let C be the unknown value of the group JE. If a running subtotal included everything except the last E then 29 + C + 2J = 30 + C. If the unit was added because the last E completed a carry and C was left in place, **C + E = 1**. The physical sequence does not establish that causal story.
2. On [HT 8, pp. 16–17](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=52), use the stated 7 and 4 integer bases, including b.1 in the first block. Treat the two final Js as one effective amount. Assume the blocks together distribute exactly 10 + 5. Call the value of EF **D**. Then 7 + 3J + C + E + 4 + 2J + D + F = 15. This gives **D + F = ½** irrespective of which block the last effective half belongs to. If D = E + F, then E + 2F = ½. With E > F, **E > ⅙**. In fact D ≤ 2E suffices. Alternative readings of the initial 5 and the added stroke in GORILA V 70 can break this part of the argument. No claim of a physical transfer is needed.
3. On [HT 123a](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=246), let EJ and JE have one common value C. They need not be sums. Then 24 + 2E + C + t + m = 25 + H implies **t + m = H − E**. Here t is the disputed third goods fraction and m accounts for a possible additional nonnegative amount. Adopt H ≤ J, for example from a descending JH in [HT 93a](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=183). It follows that t ≤ ½ − E.
4. The four KI-RO amounts have integer base at most three. To reach six requires x + y ≥ 1 + 2E because the last two amounts are each C. If either x or y equals t and the other is below one, their sum is less than 1½ − E, too small whenever E ≥ ⅙.
5. **Even two distinct tails each no greater than twice t fail.** Their sum is at most 2 − 4E, less than 1 + 2E because E > ⅙. Thus reading the goods fraction as A and the first two KI-RO fractions as X = twice A cannot reconcile the two totals on this branch. No exact reading of A or X entered the proof. With equality E = F = ⅙ and H = J = ½ there is a boundary solution at t = ⅓, x = y = ⅔. Strict inequality matters.

The stakes are narrow. This replaces additivity of JE with a set of other assumptions, including a particular reconstruction of two earlier accounts. P11 is a shorter argument when additive readings are defensible. The new result addresses a different surviving explanation. These are overlapping logical constraints, not independent votes.

## Try to make the proposed reading come out true

The script atomic.py exhausts ordered n-ths up to one for n = 24, 48 and 96, m = 0, largest allowed integer base. It sets J = ½, C + E = 1, D + F = ½ and lets t be determined by H. It drops one other condition at a time. At 1/48 the following counts include ties and collisions. They are counts of assignments, not chances. The full JSON contains witnesses.

| Model | Cases reaching at least six with x = y = 2t | Tested assignments with x = y = 2t |
|---|---:|---:|
| All listed conditions | 0 | 56 |
| Allow F ≥ E as well | 22 | 132 |
| Allow H > J as well | 28 | 161 |
| Let D be independent of E + F | 106 | 2,024 |
| Replace EJ in the goods column by E | 20 | 92 |

With x and y unrestricted the base model permits 11,984 of 123,704 assignments, so the tail contrast is doing work. **Counterexample** with E only in row two, E = ¼, F = ⅛, H = ⅛, t = ⅜, x = y = ¾, C = ¾. Then the two closing amounts are exactly 25⅛ and 6. This collides H with F and X with JE. It is a logical countermodel to the local inference. It fails stricter distinctness rules.

As a diagnostic only, keep E = ¼, m = 0 and x = y = 2t and drop J in the goods amount. K = 5½ + 4H. The two H values from the earlier C045 one-variable test would give 6 1/14 and 5 17/18. The first would require a tiny continuation after the six, the second cannot yield six. That substitution changes the earlier fixed A and so **does not** validate either full assignment. The point is to distinguish the missing mark from the adopted domain. With E and J present both H choices require negative t. This accounts for the sensitivity to a single disputed fractional mark.

## Physical audit of the terminal repeat

The GORILA I plate and apparatus (pp. 16–17) show a marginal J after the last sign group at b.5 and a separate J on b.6. The editors explicitly allow that the first was repeated. I checked both sheets. Across 205 HT tablet records the digital token scan in repeat.py finds 86 adjacent numerical pairs, only four across an indexed newline (HT 2, 8b, 28b and 60). Only HT 8b repeats a common end and start graph. Across the other 230 tablet records, none of 34 such pairs matches, including two across newlines. The scan respects separate tokens and gaps. It cannot rediscover PH 9b's two Js if both are within one token. The selected GORILA V corrigenda for HT, pp. 70–74, provide no second clear case of the same editorial explanation. This is a failed search for an external control, not a frequency estimate for the scribes' habit. The edge itself and the editors' note remain the positive evidence. Treating the second mark as an additional amount changes the equations.
