# KH 7a • Which headcount follows from two rates?

**All three disputed counts can fit the same two rates and the same B.** Take K = 3/28, L₂ = 1/28, B = 3/14. Of the first ten people, two take K. Of the next four, one takes K. For 18, 28 and 38 use respectively 16, 11 and 6 at K. Everyone else takes L₂. The third amount always equals 50/28 = 1 + ½ + ¼ + 1/28. This is a mathematical countermodel. No identification of a supervisor, worker, actual allotment or sign value follows.

## Exact counts of distinct (K, L₂, B)

Each person receives exactly one of two rates. A group may use a single rate. J = ½. Write p, q, r for the counts at K in groups of size 10, 4, n. They run independently through the integers from zero to the respective group size. The baseline has 0 < L₂ < K < E/2 and 0 < B < E.

| E | Additional assumption | 18 | 28 | 38 |
|---|---|---:|---:|---:|
| ¼ | None | 53 | 361 | 928 |
| ¼ | K/L₂ = 3/2 | 0 | 5 | 22 |
| ¼ | L₂ = 1/24 | 0 | 2 | 21 |
| ¼ | K = 1/16 | 0 | 0 | 12 |
| ¼ | Ratio and L₂ fixed | 0 | 0 | 4 |
| ¼ | Both rates in every group | 19 | 188 | 433 |
| ¼ | K, L₂, B each reciprocal of an integer | 1 | 7 | 27 |
| ⅛ | None | 0 | 7 | 34 |
| ⅛ | Ratio or L₂ fixed as above | 0 | 0 | 0 |
| ⅛ | Both rates in every group | 0 | 1 | 7 |

K = 1/16 at E = ¼ rules out 18 and 28 by capacity alone. Even 28 K is only 1¾, below 1¾ + L₂. Adding the ratio fixes L₂ = 1/24. For 38 this forces p = 4 and r = 10 but permits q = 0, 1, 2, 3. The corresponding B values are 1/6, 3/16, 5/24, 11/48. The fourth high-rate recipient would make B equal to E, outside the strict bound. Schrijver's B = 1/6 chooses q = 0. At E = ⅛, the ten require K ≥ 1/20 while the four require L₂ < 1/32. These exclude both K/L₂ = 3/2 and L₂ = 1/24.

## Why this exhausts the real intervals

Put d = K − L₂. Then 10L₂ + pd = J, 4L₂ + qd = B and (n − 1)L₂ + rd = 1 + J + E. Eliminating L₂ yields

    [10r − (n − 1)p]d = 10(1 + J + E) − (n − 1)J.

The right side vanishes only at n = 36 for E = ¼ or n = 33½ for E = ⅛. At the tested counts a zero coefficient is impossible to satisfy. Otherwise one exact rational d follows, then L₂ and B. Conversely d > 0 makes the three high-rate counts unique given a triple and n. There is no continuum here and K = L₂ would not fit. Run `python -I -B check.py` and compare stdout with [results.json](results.json). All rows are included in order K, L₂, B, p, q, r. The target hypotheses were available before running this check.

## Collisions and changes of assumptions

- At E = ¼, 1,307 distinct triples occur across the three counts. Exactly two fit all three. Both have K = 3/28 and L₂ = 1/28. The alternative B = 1/7 with q = 0 equals K + L₂, a known compound. The opening witness B = 3/14 uses both rates in every group and avoids that collision. It does equal 2K, and B + L₂ = E. Banning every conceivable compound goes beyond the tested local sign list.
- Strict inequalities do not require B to differ from K. All baseline triples for E = ¼ happen to be pairwise distinct. At E = ⅛ one solution for 38 has B = K = 1/20 and L₂ = 1/80, so pairwise distinction leaves 33. The optional local screen in the code treats E/2 as another single sign and rejects single-single or single-compound equalities on its explicit list. It leaves 52, 354, 919 for E = ¼ and 0, 6, 31 for E = ⅛. It does not impose a corpus-wide decipherment.
- A concrete rival at E = ¼ uses the values K = 1/10, L₂ = 1/20, B = 1/5 from [Corazza et al. 2021](https://doi.org/10.1016/j.jas.2020.105214). With p = q = 0, either n = 18 with r = 18 or n = 28 with r = 8 works. This applies their values to the present hypothetical model. The J E L₂ versus D D D D equality invoked by Schrijver for L₂ = 1/20 depends on D = 1/5. With D = 1/6 those compounds differ.
- Allow an arbitrary positive extra amount u after the recorded L₂ and the discrete result need not survive. At E = ¼ and n = 38, take (p,q,r) = (4,0,10), any 1/24 < L₂ < 1/20, K = 1/8 − 3L₂/2, B = 4L₂ and u = 12L₂ − 1/2. This continuum fits all three, even with the fractional tail below one. It does not establish that something followed or that such a free amount is historically possible.

## Evidence limits

[GORILA III pp.28–29](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=53) prints a damaged tens field and gives 28 or 38 as alternatives to 18. The tabular amount ends 1 J E L₂[. The normalized line ends at L₂. The bracket does not require another amount. [GORILA V p.78](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=131) does not correct the .5 count, while pp.318, 321 and 322 index A734. The photographs and edition do not reveal how many people received either rate. [Schrijver 2014, KH 7a discussion](https://www.academia.edu/38399897/Fractions_and_food_rations_in_Linear_A) already reports the 38-person fit under fixed rates. He flags a graphic difference in the third personnel label and the uncertain role of the attached D and E on *303. A free K after *303 with E in .2 does not independently fix individual shares for *303 with D in the three tested groups.
