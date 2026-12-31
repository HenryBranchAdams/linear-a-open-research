# HT 123a · Ask the rows before using the last KI-RO

31 December 2026 UTC. [Question](RATE_PLAN.md) · [Primary-edition review](physical/REVIEW.md) · [Source variants](../056/evidence/READING.md) · [Independent derivation of the sharp endpoints](challenge/AUDIT.md).

**If KI-RO applies one proportional correction to all four registrations, the second KI-RO amount should be above one and below two on a wide class of readings.** This does not use the last KI-RO figure, the premise that it is a sum, the choice of adjustment sign, a preferred value for E or H, or the HT 93a ceiling on J + H. It requires several other assumptions. A second secure unit stroke on a.4 would be a test of this account model even if the end of a.9 were lost entirely.

## The two tests and a distinction

Use the four written registrations, no additional rows of *308 and the proposed *308 closure [2]5 H. Write their olive amounts as (31, 31 + J, 16, 15), goods as (8 + E, 8 + V, 4 + t, 4 + E), KI-RO as (k₁, k₂, C, C). The entire third goods tail is t. Assume J = ½ from the simple sum on HT 104, C = ½ + E from JE, 0 < E < ½, 0 < H < 1, 1 ≤ k₁ < 2, k₂ > 0. Compare aO = M + s b Kᵢ with positive rates a and b, s either +1 or −1 throughout. O denotes olives, M the unidentified *308, Kᵢ a KI-RO entry. The rates absorb conversions. Choosing a sign says nothing about who retained which goods.

1. **Read V as E + J.** With no repeated unknown tail required, [Z3](proportions/results.json) and the [independent algebra](challenge/AUDIT.md) give 29/28 < k₂ < 447/250 for plus and (4397 + 37√161)/4000 < k₂ < 71/40 for minus. Both require k₂ > 1 + E. Plus has k₂ < k₁ and minus k₂ > k₁ if t < 1. The four KI-RO amounts combined are below 1339/250 (5.356) or 26/5 (5.2), respectively. A closing amount of at least six would require more than 161/250 or 4/5 extra, respectively, on this account. These strict limits hold even if t may include extra units, except for the comparison of k₁ to k₂. The addition E + J applies to **two qualified signs** at a.3–4. It cannot establish what the erased traces say.
2. **Let E ≤ V ≤ E + J.** This supplementary test was developed after comparing the two endpoints. For a second amount q + y with whole q and proper positive remainder y, let x = k₁ − 1. If **any two of x, y and t coincide**, [Z3](comparisons/results.json) forces 1 < k₂ < 2, hence q = 1. The proof below permits t > 0 without a ceiling. The argument includes both V = E and V = E + J. Intermediate V is a sensitivity range, not an independent reading.
3. **Allow three unrelated tails.** With V = E, take E = ¼. Plus at a = 7/20 gives k₂ = 333/160. Minus at a = 31/132 gives 225/256. Both are genuine solutions. For example, the first has t = 3/5, x = 19/20 and y = 13/160. With the full E–J reading, removing just the goods balance also matters. See the [independent examples](challenge/rates.py).

The low X? and high 2? + X? proposals cannot both carry the same X as a.2 under this model. Each fails separately. If the high reading uses a *different* sign A, 2 + A, it still fails when SA-RU's entire tail is either A or X. A longer SA-RU tail incorporating something else could remove the equality. So could inconsistent valuation of identical shapes. Of the alternatives in GORILA I p. 211, the 1? + A? alternative can fit. For example E = ¼, a = ⅖, V = ¾, b = 7/3 give t = A = 13/20, H = 9/10, k₁ = 249/140 and k₂ = 33/20. That is a logical witness with a large A. Transferring J + H ≤ 1 from HT 93a excludes it. Keep compound endings separate. With V = E + J and t = A, 1 + J + A fails both ways and 1 + E + A permits minus only. For the latter take E = 9/44, a = 1/22, b = 5, t = ¼ and k₂ = 16/11. No value here is a proposed calibration.

## Proof of the interval test

Let d = V − E ∈ [0,½]. From the four equations and the goods sum,

    t = a + E                          H = a + 4E + d − 1
    s b C = 15a − 4 − E                x = 2E + s t/b
    k₂ = 1 + x + s (a/2 − d)/b.

**Minus.** From x ≥ 0, b ≥ t/(2E) > ½. The last equations imply k₂ < 2 as d − a/2 − t < ½ − E < b(1 − 2E). Also a ≤ E(15 + 2E)/(1 + 62E) < ¼, by substituting b and multiplying out. If k₂ ≤ 1 then x ≤ a/(2b) < a < t. Meanwhile k₂ ≥ 1 − a/(2b) > 1 − a > t because 2a + E < 1. Thus x < t < k₂, which forbids every pairwise equality for q = 0.

**Plus.** Here b > t/(1 − 2E) by x < 1. Then k₂ > 1 follows if 3a + 4E − 2aE ≥ 1, since 2Eb + t > t/(1 − 2E). For E ≥ 1/18, use a > (4 + E)/15. This suffices since 55E − 2E² ≥ 3. For E < 1/18 use a > ½ − 4E by H > 0. The left side then exceeds 3/2 − 9E + 8E² > 1.

If k₂ ≥ 2 then d < a/2. Hence 1 < 3a/2 + 4E from H > 0. This implies a + 2E > ½, so b > ½. Thus k₂ − 2 < a/(2b) < t. In fact k₂ < 5/2 since b > t > a. It remains to show t < x.

Suppose x ≤ t. Then a > E and b ≥ t/(a − E) > 1. Since k₂ ≥ 2,

    (1 − t)b ≤ a/2
    (57/4 − 63E/2)a ≤ 4 − 13E/2 − E² .

The second inequality is row 2 with k₂ ≥ 2, d ≥ 0 and b = (15a − 4 − E)/C. If t ≥ 1 then H < 1 requires E < ⅓, and a ≥ ⅔. This is impossible since the ratio R(E) of the right side of the second inequality to the coefficient of a is increasing for 0 ≤ E ≤ 4/11 and R(4/11) = 728/1353. If t < 1, b ≥ t/(t − 2E) > 1/(1 − 2E). The first inequality then requires a > 2(1 − E)/(3 − 2E). Combining this with a < 2 − 4E gives 4 − 14E + 8E² > 0, hence E < 4/11. But a > 14/25 > R(4/11) is impossible. Consequently k₂ − 2 < t < x, excluding every pairwise equality for q = 2. The two signs exhaust this model.

## Audit and failure conditions

[rates.py](rates.py) checks original-variable equations. Its default t is proper. [tails.py](tails.py) removes that ceiling and checks the stronger pairwise statement. Each declaration is real, including the amounts and rates. The unnamed second tail has no chosen denominator. The calculated integer part is classified by inequalities. The link predicate enumerates q = 0, 1, 2, 3. The separate ceiling query excludes any larger part under the full model. Domain, reading, balance, row and hypothesis IDs are comments immediately before each assertion, e.g. [plus count](comparisons/queries/plus_linked_count_neg.smt2). Positive w denotes further unwritten *308, p a common additive offset in aO + p. Both vanish in the main models. Dropping the J after 31 alone in this sensitivity test also leaves 93 + J unexplained. Releasing the olive J, V bounds, goods closure, no-unwritten-goods premise or zero intercept separately each permits a counterexample for at least one sign. Ordinary units, rates, completeness and scales remain hypotheses.

Run both scripts with Python 3.12, assertions enabled and the pinned library. The [runner](proof.py) replays each saved input and reduced conflict, and verifies SAT assignments and every one-group deletion using the C055 rational evaluator. For regeneration pass `--write /path/to/new/directory` separately. During development default nonlinear elimination timed out on some J-free tests and reduced conflicts. Varying NLSAT variable order resolved them. On SAT cases rational slices also avoid some algebraic model choices. Failed slices are discarded. No exclusion uses a pinned slice as a substitute for the unfixed query. All full saved statuses and all reduced conflicts replayed without unknown. The human derivations supply a separate test against encoding mistakes. Earlier [C057](../057/REPORT.md) remains preferable when the only premise is a KI-RO sum at least six and the goods sum itself is disputed.
