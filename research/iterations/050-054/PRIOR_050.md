# Linear A 050 | What would make 38 the only reading?

30 December 2026 · Retrospective model test following 049. Keep 18, 28 and 38 open on KH 7a. No change to the inscription or the public site.

## A test before using the broken count

Can the conversion between plain *303 and *303+D be inferred from the other entries? Let m be the number of plain units per marked unit. Assume one of two positive shares per counted unit, with the same physical shares throughout. Treat the entries as individual pools and allow groups to split internally. Assume J = ½, E = ¼ and numerical D = ⅙. Attached D is a label. These are model inputs.

1. Take the two HT 94a elevens at ⅓ and ½. The latter reading is uncertain. For each pair of large-share counts a < b, the share difference is (½ − ⅓)/(b − a). The first eleven then fixes the smaller share. There are only 66 pairs to check.
2. Demand that HT 89 (87 at 2¾) and HT 100 (97 at 5¼) also fit. Only 1/36 and 1/18 survive. The large-share counts are 1, 7, 12 and 92 respectively. No subset of the written HT 89 groups 23, 22, 24, 13, 5 makes 12. A whole-group model fails here.
3. HT 27a at 9¾ + B requires 36B to be an integer because both shares and 9¾ are multiples of 1/36. This requirement survives any change to the integer headcount. For 355 the number of large shares is 36B − 4.
4. On KH 7a, ten at ½ and four at B imply m = (10 + p)/18 and 36B = 18(4 + q)/(10 + p), with p and q the respective numbers taking large shares. Check the 55 combinations with 0 < B < ¼. Requiring the HT 27a fit leaves m = ⅔, ⅚ or 1. Both unequal scales require B = ⅙, the same value assigned to D.

If B and D differ, **equal scale follows before using the final KH entry**. B must be 4, 5, 7 or 8 thirty-sixths. Even 28 large shares fall short of the surviving 1¾. Only 38 remains among the editorial possibilities. This does not require identifying the final fraction with a share. At 38 an exact tail of 1/36 would give 26 large shares.

## The strongest challenge

[Corazza et al., Table 8](https://www.sciencedirect.com/science/article/pii/S0305440320301357) propose B = ⅕ and L₂ = 1/20. Then 36B = 7.2. **The entire joint model fails** at HT 27a, even if its headcount changes. The closest grid point differs by 1/180. There is no warrant to round the inscription.

Remove just the requirement that HT 27a used those shares. Keep the two HT rates, use the published B and L₂, and take the last KH amount as exactly 1⅘. The following are exact witnesses. Each row uses one scale for the entire KH sequence.

| Last count | Scale m | Large shares among 10 | Among 4 | Among last group |
|---|---|---|---|---|
| 18 | 5/9 | 0 | 0 | 18 |
| 28 | 5/6 | 5 | 2 | 26 |
| 38 | 5/6 | 5 | 2 | 16 |

Thus even a fixed conversion of ⅚ cannot separate 28 and 38. These witnesses borrow two fraction values, without requiring the shares themselves to be K and L₂. They demonstrate ambiguity, not ancient conversion practices. The decisive next check is whether the 9 J E B on HT 27a belongs to the proposed count and share system, and whether independent evidence fixes B. A secure ⅕ would reject this combined model. Transaction direction remains reversible.

## Evidence and limits

Inputs from Linear_A_Research_Current.zip, iterations/049/analysis/ELEVEN.md, KHANIA.md and stress.py. See [GORILA I](https://lineara.xyz/papers/GORILA-Vol1.pdf) pp. 48–49, 140–141, 150–151, 164–165, [III](https://lineara.xyz/papers/GORILA-Vol3.pdf) pp. 28–31 and [V](https://lineara.xyz/papers/GORILA-Vol5.pdf) pp. 73, 78. Inherited readings, no new clay inspection. The count 97 depends on grouping. HT 94a's other five units cannot cover the remainder of 110 or 111 after two disjoint elevens under these rates. The tests reuse known observations.

The 049 annotated index also contains both signs on KH 6, 8, 9 and 16. None provides an independently identified duplicate posting in these data. The [previously observed parallel](https://www.bruna.nl/images/active/InkijkPDF/cb/9789402158052.pdf#page=37) U-TA-I-SE and ]U-TA-I-SI precedes the marked sign in both cases. KH 16 has a break between that sign and J. It cannot secure an equal amount or calibrate plain against marked.

## Reproduce with Python 3

```python
from fractions import Fraction as F
from itertools import combinations, product

def fits(n, amount):
    r = (amount - n*low)/step
    return 0 <= r <= n and r.denominator == 1

rates = []
for a,b in combinations(range(12),2):
    step = F(1,6*(b-a))
    low = (F(1,3)-a*step)/11
    if low > 0 and fits(87,F(11,4)) and fits(97,F(21,4)):
        rates.append((low,step))
assert rates == [(F(1,36),F(1,36))]
low,step = rates[0]
pairs = set()
for p,q in product(range(11),range(5)):
    m = F(10+p,18)
    B = F(4+q,36)/m
    if B < F(1,4) and fits(355,F(39,4)+B):
        pairs.add((m,B))
assert pairs == {(F(1),F(i,36)) for i in range(4,9)} | {
    (F(2,3),F(1,6)), (F(5,6),F(1,6))}
for n,m,p,q,r in [(18,F(5,9),0,0,18),(28,F(5,6),5,2,26),
                   (38,F(5,6),5,2,16)]:
    for count,large,amount in [(10,p,F(1,2)),(4,q,F(1,5)),(n,r,F(9,5))]:
        assert 0 <= large <= count and (count+large)*low == m*amount
print('Verified')
```
