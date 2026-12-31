# HT 123a · Could the first two accounts be twice the last two?

**Under the stated model, a closing KI-RO amount of at least six requires the second KI-RO entry to exceed three.** This holds even when the two weights are allowed either sign, the disputed J is omitted, and the *308 total is left open. A second unit and one proper fraction cannot suffice. The finding tests a precise model of obligations. It does not identify KI-RO or establish what the accounts recorded.

## Source and scope

R. and E. Cash, [La tablette HT 123](https://doi.org/10.1515/KADMOS.2011.003), [author copy pp. 14–16, especially table 7](https://www.researchgate.net/publication/291276250_The_HT_123_tablet_Accounting_in_Linear_A_Purpose_of_the_tablet_consequences_on_the_values_of_fractions_and_the_meaning_of_the_term_67-02), examine two equal pairs of quotas and give solutions under changed assumptions. Their calculation includes a parameter grid. This retrospective check allows continuous real weights and tails. It tests their two-to-one variant and a rival with freely varying positive quotas. It makes no claim about priority. See [the edition check](READING.md) for disputed readings.

Let each row satisfy `O + m M + n K` equal to its quota. Use one pair of weights m and n across all rows. The row labels below identify positions. The letters X and A denote unknown amounts. Here A is the **entire** third goods tail, including any fractional continuation. It need not be the value of sign A701.

| Row | O, olives | M, *308 | K, KI-RO | Quota |
|---|---:|---:|---:|---:|
| 1 | 31 | 8 + E | 1 + X | R |
| 2 | 31 + J | 8 + E + J′ | Y | R |
| 3 | 16 | 4 + A | ¾ | W |
| 4 | 15 | 4 + E | ¾ | W |

Take 0 < X,A < 1, Y > 0 and J′ either J or 0. Start with J = ½, E = ¼. Reversing the two fractions is a separate sensitivity check. The ¾ in the last two rows is assumed common. Write S = 5/2 + X + Y. Requiring S ≥ 6 assumes the four rows exhaust the KI-RO sum and the surviving six sets a floor. The optional goods closure assumes the four M entries sum to 25 + H, with 0 < H < 1. A damaged or differently scoped closing can break either link.

## Why two to one fails for Y at most three

If R = 2W, subtracting rows 3 and 4, comparing row 1 with rows 3 and 4 combined, and subtracting the first pair gives

    m(E − A) = 1
    n(X − 1/2) = mA
    J + mJ′ + n(Y − 1 − X) = 0.

As m is nonzero and A positive, X cannot equal ½. If S ≥ 6 and Y ≤ 3, then X ≥ ½, so X > ½. Consequently

    n/m = A/(X − 1/2) > 2A
    Y − 1 − X ≥ 5/2 − 2X > 1/2.

Divide the third equation by m. The sum becomes `J(E − A) + J′ + (n/m)(Y − 1 − X)`. Its first term exceeds −A for 0 < J < 1 and E > 0. Its second is nonnegative and the last exceeds A. Zero is impossible. The proof needs neither a denominator grid nor the goods closure. It even tolerates a nonnegative increment J′ different from J, provided the common ¾ and other row premises remain.

## What makes the exclusion sharp?

- **Two units plus the same X.** For Y = 2 + X one has S = 9/2 + 2X. The equations require X < ½ because Y − 1 − X = 1 and the same positive-sum contradiction holds for X > ½. Hence S < 5½. On the ordinary EJ branch take positive A approaching zero, X = ½ − A/(5/8 − A/2), H = ¼ + A. The bound is approached from below. The solver supplies a case above 5.499.
- **Three units plus the same X.** For Y = 3 + X with EJ and ordinary fractions, X = ½ − 2A/(5/8 − A/2). Requiring six gives ¼ ≤ X < ½ and A ≤ 5/68. Goods closure gives H = ¼ + A ≤ 11/34, excluding H = ⅓ here. Equality occurs at X = ¼, A = 5/68, m = 17/3 and n = −5/3. The first line of Cash and Cash table 7 is recovered exactly at A = 1/20, X = ⅓, H = 3/10, m = 5, n = −3/2 and S = 37/6. Neither fit establishes that three strokes were written.
- **Drop the disputed J.** With ordinary fractions and exact M closure, A > ¼ because H = A − ¼. The equations with J′ = 0 and S ≥ 6 force X < ½ by the same argument, even with no upper bound on Y. Then n/m < 0, J(E − A) < 0 and Y − 1 − X > 0. No solution remains. Without the goods closure and the upper bound on Y there are witnesses.
- **Relax the quota ratio.** Both E and EJ admit positive R and W with S ≥ 6, exact M closure and Y strictly below three. The examples leave other fraction identities open. Equal positive quotas fail in both branches under Y ≤ 3. Equal negative quotas are mathematical controls.

## A continuous interval excluded by a shared X

How much freedom is needed if the second K amount is specifically Y = 2 + X? Keep positive R,W, ordinary J and E, exact M closure and S ≥ 6. Then X ≥ ¾, m = 1/(¼ − A) and n = −½ − mJ′. The following interval is impossible even if R/W is chosen after seeing the data.

    477/241 ≤ R/W ≤ 456/215       (about 1.9793 through 2.1209)

For EJ, H = ¼ + A gives A < ¾. If m > 0 then m > 4. Here 8W = 117 + 31m and 8R ≤ 241 + 59m using X ≥ ¾. The upper ratio decreases with m, so it lies below 477/241. If m < 0 then m < −2. The bound on 8R reverses and R/W exceeds 123/55. For E alone, H = A − ¼ gives m < −4/3. Now W = 117/8 + 17m/4 and R > 30 + 33m/4 since X < 1. The lower ratio decreases with m on the domain W > 0 and exceeds 456/215.

Both endpoints can be approached. For the lower endpoint use EJ, X = ¾ and A approaching zero from above. For the upper endpoint use E alone, X and A approaching one from below. The solver supplies witnesses within one millionth on the allowed sides. Additional restrictions on H, shared signs, unit scales or ratios may widen the excluded interval. Separate X values, nonadditive tails or a different KI-RO scope need separate tests.

## How the solver check works

[quotas.py](quotas.py) reuses the C055 Z3 engine. It encodes all four balances in linear real arithmetic using positive scales `d(k) = |k|` for k ≠ 0 and `d(0) = 1`. Set t = d(m)A, u = d(n)X and v = d(n)Y. For example nX is u, −u or zero according to the sign of n. Bounds and shared-sign equalities multiply through by the corresponding positive scale. This transformation is reversible and handles zero coefficients. The code divides each witness back to its original amounts and checks the four equations with rational arithmetic. It checks deletion witnesses against each reduced conflict. A negative or oversized H printed for an open-total control is the implied residual outside the closure test.

Run `python3 -B research/iterations/056/evidence/quotas.py` from the root. Use `--write NEW_DIRECTORY` to regenerate the queries and register separately. [Saved results](quota_queries/results.json) contain 40 overlapping tests, 21 satisfiable cases, 19 conflicts and 117 deletion witnesses. The counts describe the tested hypotheses. They give no probability for a reading.
