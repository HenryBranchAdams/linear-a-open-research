# C056 · The half-unit gap on HT 123a

31 December 2026 · [Design](BRIEF.md) · [Physical evidence](evidence/READING.md) · [Quota rival](evidence/QUOTAS.md) · [Code](balance.py) · [Results](results.json)

**Removing J at the line break does not rescue the proposed 4 to 1 balance under several leading readings.** In those readings, the olive quantities plus every visible KI-RO entry fall short of four times the goods total by **more than half a unit**. This still holds if we replace both disputed signs by an unknown nonnegative tail. It depends on the other entries and the accounting premises below. One can make the balance work under different readings.

## What changed in the source record

The [C055 source note](../055/formal/sources/HT123.md) described the corrections here as punctuation. [GORILA V, pp. 69–70 and 74](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=127) also corrects the two tabulations at a.3–4. It gives qualified E then qualified J. The [reading review](evidence/READING.md) compares the printed drawing and photograph with the normalized and tabular copies. Arithmetic cannot adjudicate those traces. The drawing has room for a second upright at the damaged KI-RO entry, possibly even a compact third. Its actual count remains unknown.

## The data and the claim

[GORILA I, pp. 210–211](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=246) and the [earlier comparison with Montecchi](../049/transfer/NOTES.md) give these four proposed registrations. A letter denotes a numerical hypothesis. We use V for the whole second goods tail to keep both contested marks open.

| Row | OLIV | Goods sign *308 | KI-RO |
|---|---:|---:|---:|
| 1 | 31 | 8 + E | 1 + x |
| 2 | 31 + J | 8 + V | q + y |
| 3 | 16 | 4 + t | C |
| 4 | 15 | 4 + E | C |

Test the **exact pooled** version of the proposed relationship in [Uchitel, Table 8 and discussion](https://gredos.usal.es/bitstream/handle/10366/133945/Ships_and_shipment_in_Minoan_Linear_A.pdf?isAllowed=y&sequence=1#page=6). His table uses X in the first KI-RO position. Including the leading unit from the edition favors closure. The intended whole-number comparison in the literature need not imply exact equality of fractional amounts.

- Accept the first column total 93 + J. Ordinary addition in [HT 104, GORILA I pp. 170–171](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=206) gives 45 + J + 20 + J + 29 = 95. The proof needs only 0 < J ≤ ½ in this account. Transfer across objects is a premise.
- Accept the goods closing 25 + H with 0 < H < 1, so 2E + V + t + m = 1 + H. Let m ≥ 0 allow an additional goods amount. V ≥ 0 includes E, E + J, a different tail and zero. The implementation writes V = E + u and allows negative u in the broad test.
- Take x, y, t, E and C as positive amounts below one. For the last two KI-RO tails, require C ≤ J + E. Simple addition is sufficient. Let q be 0, 1 or 2. These are alternative whole parts of the second KI-RO amount.
- Use exactly the four KI-RO entries as the proposed correction. Their sum is K = 1 + x + q + y + 2C. No value for the terminal 6[ enters this test. Distinct scopes, different units, additional KI-RO amounts or rounding can change the answer.

### Which readings are covered?

| Condition | Connection to the evidence |
|---|---|
| q ≤ 1 | Includes the X and 1 + A alternatives discussed for a.4, when the tail is proper. |
| q = 2 and at least one of x or y is ≤ t | Includes 2 + X when a.5 contains the same X. Also includes 2 + A when a.5 contains that A. A longer positive a.5 amount is allowed. |
| q = 2 with both x and y larger than t | Outside the exclusion. This includes a potential mixed reading with different signs in the columns. |
| Three whole strokes or an overflowing tail | Outside the count bound. [Cash and Cash](https://doi.org/10.1515/KADMOS.2011.003) explicitly explore larger values. |

Identity of a written sign only implies a shared value under an additional scale assumption. The inequality version tests a weaker numerical premise. The table describes combinations to test and makes no claim that every combination is equally likely.

## Proof and sharpness

Set R = 4(25 + H) − (93 + J + K) = 6 − q − J − x − y − 2C + 4H.

- When q ≤ 1, the two proper tails sum to less than two and 2C < 2. Therefore R > 1 − J + 4H ≥ ½.
- When q ≤ 2 and one tail is at most t, x + y < 1 + t. Substitution gives R > 4 − q − 3J + V + m + 3H ≥ ½. This is why the line break alone cannot decide the test.

The [broad counterexample search](queries/both_signs_bound.smt2) is unsatisfiable. The [same premises without the negation](queries/both_signs_uncertain.smt2) admit a model. For sharpness take J = ½, q = 2, E = H = V = d, C = J + E, x = y = t = 1 − 2d and m = 0. For small positive d the deficit is ½ + 6d. No larger uniform lower bound works. A missing half-unit is insufficient, while an arbitrarily small increment above that can suffice. This result uses the printed total as exact and tests a discrepancy in olive units only.

## How to make the fourfold rule work

In the C055 branch with V ≥ E, simple addition C = J + E, J = ½ and no tail linkage, exact equality requires q = 2. Write u = V − E ≥ 0. The two balances imply

    x + y = 5/2 + 4H − 2E
    3E + t + u + m = 1 + H
    10H + 2(t + u + m) < 1/2.

Thus **H < 1/20, E > ¼ + 2H, both KI-RO tails exceed 5/6 and each exceeds t by more than ¾**. The KI-RO sum lies strictly between 6½ and 6.7. The bounds sharpen the [C055 E-only counterexample](../055/formal/REPORT.md). In particular, simply dropping J still requires an extreme separation of the tails. These sharper limits do require V ≥ E. The main half-unit proof does not.

| Altered premise | Witness or conclusion |
|---|---|
| Release the shared tail and use E alone | J = ½, E = ⅓, H = t = 1/48, q = 2, x = y = 23/24, m = 0 works. |
| Allow three whole units and retain the shared X | E = 1/10, J = ½, H = 1/20, x = y = t = ¾, V = E and m = 0 give 93.5 + 6.7 = 4 × 25.05. This is a mathematical construction only. |
| Keep three units, the shared tail and V = E + J | [Equality still fails](queries/q3_copied_EJ.smt2). Freeing the tail link [restores a witness](queries/q3_no_link_EJ.smt2). |
| Give JE an independent value | The [shared-tail countermodel](queries/atomic_shared.smt2) is possible. Even so, the exact model with J = ½ requires C > ¾ and H < ⅛. |
| Use the closing mark alone | [A terminal 6 plus a fraction can work](queries/terminal_only.smt2) when it need not sum the visible entries. |

## A different published model

[The separate quota analysis](evidence/QUOTAS.md) tests the proposal that the first pair of registrations each have twice the obligation of each of the last pair. With common weights, the specified tails and K ≥ 6, the second KI-RO amount must exceed three. One supplied three-unit solution from the literature is reproduced. This model makes counting a third stroke materially relevant. No arithmetic result supplies a stroke.

## Reproduction

From the root run `python3 -B research/iterations/check_056_060.py`. To regenerate the two families individually, run `python3 -B research/iterations/056/balance.py /tmp/ht123-balance` and `python3 -B research/iterations/056/evidence/quotas.py`. The 64 balance cases include controls on weakened premises. The 40 quota cases have a separate register. See the [signed corrections follow-up](../057/REPORT.md) for a test with no stipulated rate.
