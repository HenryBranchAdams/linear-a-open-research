# HT 123a · What the adjustment law predicts before reading KI-RO at the end

Independent C061 algebraic review, 31 December 2026. I used the
[C057 table](../../057/REPORT.md), [C056 observations](../../056/evidence/READING.md)
and the specified hypotheses, before seeing the lead analyst's implementation.
This is an exposed object. The algebra tests a possible function of KI-RO.
The two signs encode arithmetic choices. Either permits reversing the parties.

**Test the damaged second KI-RO, a.4.** Keep J = ½, 0 < E < ½, C = J + E,
1 ≤ k₁ < 2, k₂ > 0. Set V to E + J or to E alone, case by case. Assume the
four *308 entries alone total 25 + H with 0 < H < 1. Use 4 + t for the entire
third amount. Allow t to include extra units. Impose no equality of X, A or
other disputed tails and no KI-RO closing. Require one pair of positive rates
a, b and one common sign s in all four equations aO = M + s b Kᵢ.
Let K = k₁ + k₂ + 2C. Every bound below is strict and sharp.

| V | s | k₂ lower | k₂ upper | K upper |
|---|---|---:|---:|---:|
| E + J | + | 29/28 | 447/250 | 1339/250 |
| E + J | − | (4397 + 37√161)/4000 | 71/40 | 26/5 |
| E | + | 55/52 | (11861 + 33√249)/5600 | 11897/2000 − 71√1529/22000 |
| E | − | (4093 − 17√521)/4400 | 17/9 | 52/9 |

Imposing t < 1 changes only the E-only plus lower endpoint to 47/44.
For E + J both signs also require k₂ − 1 − E > (283 − 21√179)/1000 > 0.002.
This condition concerns the *entire* tail of 1 + y.

* With V = E + J, k₂ = q + y and 0 < y < 1 force q = 1, y > E. One proper
  X alone and 2 + X fail. A reading 1 + A requires A > E. For 1 + E + A
  apply the gap to A, and for 1 + J + A use A < 447/250 − 3/2 = 36/125.
  Both compound patterns can fit, for example at E = ¼, a = ⅖, k₂ = 33/20.
  These assign A differently. Without a proper-tail rule q = 0 can conceal
  a carry. E + A still fails for A < 1, J + A requires A > J + E.
* With V = E, a value of k₂ at or above two singles out the plus law, and a
  value at or below one singles out the minus law, among these four choices.
  Values outside all intervals reject all four. For a fixed t, H and E, the
  equations below can be much sharper. With E = ¼, H = ⅓, the E + J branch
  gives negative a, the E branch a = ⅓ and k₁ = 25/12, both failures.
* Repeating the same tail in k₁ = 1 + x and k₂ = q + x is a separate test.
  For E + J it forces q = 1, a = 1, t = 1 + E and E < ⅛. For E alone it
  fails for every integer q, since 0 < |k₂ − k₁| = a|k₁ − 2C|/(2(a+E)) < ½.
  In contrast k₂ = 1 + t need not fail. [Exact examples](rates.py) use
  E = ¼ and a = ⅖ or 5/24 under V = E + J.
* The same examples file tests two single changes. Allowing another ½ unit
  of *308 with E = 1/100 and a = 7/25 yields k₂ = 1581/1900. Letting C be
  ⅕ at E = ¼, a = 29/100 yields 77/100. Neither requires dropping V = E + J.
  These are possible histories under different assumptions, no restorations.

## Reduction and extrema

Write e for E, D = 15a − 4 − e. Rows 3 and 4 force t = a + e and D = s b C.
The closing gives H = a + 3e + V − 1. Therefore L < a < U = L + 1 with
L = 1 − 3e − V. Keep a positive. For either V,

    k₁ = 2C + C(a+e)/D
    k₂ = f(a) = C(31½ a − 8 − V)/D
    A = e(15+2e)/(1+62e),     B = (8−13e−2e²)/(29−62e).

Here A and B are rate boundaries, unrelated to fraction signs. For D < 0,
k₁ ≥ 1 is a ≤ A and k₁ < 2 automatic. For D > 0, k₁ < 2 requires
29 − 62e > 0 and a > B, k₁ > 1 automatic. Conversely these restrictions
force the respective signs of D. Multiplying out f at the endpoints gives
the following table. Every bound uses just one monotone branch at a time.

| V | f(L) | f(U) | f(A) | f(B) |
|---|---|---|---|---|
| E + J | (2e+1)(508e−29)/(4(122e−7)) | (2e+1)(508e−155)/(4(122e−37)) | (17+111e−2e²)/(16(4e+1)) | (11+177e−2e²)/(16(4e+1)) |
| E | (2e+1)(254e−47)/(4(61e−11)) | (2e+1)(127e−55)/(2(61e−26)) | (16+49e−2e²)/(16(4e+1)) | (40+115e−2e²)/(16(4e+1)) |

**E + J.** The sign of ∂f/∂a is that of 1 − 11e. At e = 1/11 the value is
273/220. On their branches f(U), f(A), f(B) and f(0) are increasing in e.
For U the derivative has sign 7747e² − 4699e + 724, always positive.
For the minus branch f(L) increases from e = β below since its derivative
has sign 30988e² − 3556e + 97 there.

* Plus has B < U giving e < 71/250. Up to r = (67 − 4√179)/250, L ≥ B.
  On 0 ≤ e ≤ r, f(L) is concave with second derivative 1224/(122e−7)³.
  Its smaller endpoint is 29/28 at zero. Above r to 1/11 the lower limit
  is f(B), increasing from f(L) at r. The upper bound up to 1/11 is f(U)
  ≤ 273/220. Above 1/11 the lower limit is f(U) ≥ 273/220 and the upper
  limit f(B) increases to 447/250. For the gap, f(L) − 1 − e is still
  concave and has its smaller endpoint at r. Subsequently both f(B) − e
  up to 1/11 and f(U) − e above it increase, by differentiation.
* Minus has L < A and U > 0 giving β = (6 + √161)/250 < e < ⅜.
  Below 1/11 we have f(L) ≤ f(a) ≤ f(A) ≤ 273/220. The infimum is f(L)
  at β. Above 1/11 use f(A) ≥ 273/220 below and f(0) above, tending to
  71/40. Below 1/11, subtracting (1 + e) from the lower bound leaves more than
  0.12. Above 1/11, f(A) − 1 − e is concave, above 0.08 at both endpoints.
* For K, add the k₂ and 2C bounds to 2 for plus. For minus, k₁ decreases
  with a, so use k₁(0) = C(8+e)/(4+e), increasing to 67/40.

**E alone.** f decreases in a. Now f(L), f(U) increase in e on the branches
used, with derivatives of sign 30988e² − 11176e + 1107 and
15494e² − 13208e + 2913 respectively, both positive. f(A) and f(B) decrease.

* Plus requires B < U giving e < z = (227 − √1529)/500. The lower limit
  f(U) starts at 55/52. Adding t < 1 also gives f(a) > f(1−e), increasing
  from 47/44 near zero, up to the switch to U at e = ⅓. The upper limit
  switches from f(L) to f(B) at x = (33 − √249)/100, their intersection and
  maximum of the smaller function on the relevant branches. For K the
  upper bound 2 + 2C + f(B) increases above x because 2 + f′(B) here,
  taking the composite derivative in e, equals
  2 − (8e²+4e+45)/(16(4e+1)²) > 0. Hence the K bound occurs at z.
* Minus has a ≤ A and a < U. The lower limit switches from decreasing f(A)
  to increasing f(U) at w = (21 + √521)/100, attained only as a limit.
  For both k₁ and k₂ use the common upper f(0) = C(8+e)/(4+e) < 17/9.

## Sharpness check

For small d > 0 use the following pairs (e, a). Where the code uses an
irrational endpoint, it approaches it from the indicated side by integer
square roots with mesh 1/n and d = 1/n. The formulas reconstruct t, H,
b = |D|/C and the original entries. Strict inequalities follow by substitution
for sufficiently small d. Shared maxima for K and k₂ are approached together
except in E-only plus.

| V, sign | k₂ lower | k₂ upper | other |
|---|---|---|---|
| E + J, + | (d, ½) | (71/250 − d, (B+U)/2) | gap at e → r from below, a = L+d |
| E + J, − | e → β from above, a = A | (⅜ − d, d) | |
| E, + | (d, 2−5d) | e → x from below, a = L+d | K at e → z from below, a = (B+U)/2. For t < 1 the k₂ lower uses (d, 1−2d) |
| E, − | e → w from below, a = A | (½−d, d) | |

Run [rates.py](rates.py) with assertions enabled. It checks the approach
families against exact rational enclosures and replays the original equations
for every witness. The continuous argument above supplies the bounds.
