# HT 94a and KH 7a • Joint test

**If the two sites used the same pair of rates on the specified amounts, D = 1/6 gives a unique pair 1/18 and 1/36, and selects 38.** The five possible B values remain distinct. Two proofs expose different assumptions.

Let ℓ > 0 be the lower rate, K = ℓ + x with x > 0. Each counted individual takes one rate. Write p, a, b for high-rate counts in the 10 J, 11 DD and 11 J groups. The last is a disputed restoration. Set J = 1/2, DD = 2D = 1/3.

## First proof • no need to identify the lower rate with L₂

Subtracting the two half-amounts gives ℓ = (p − b)x = hx for a positive integer h. The difference between the eleven-person amounts gives (b − a)x = 1/6. Write g = b − a, so x = 1/(6g). Then

    2g = 11h + a ≥ 11h
    3g = 10h + p ≤ 10h + 10.

Therefore 13h ≤ 20, forcing h = 1. Now 11/2 ≤ g ≤ 20/3, so g = 6. Thus ℓ = x = 1/36, K = 1/18 and (p,a,b) = (8,1,7). No upper bound on K is needed.

With E = 1/4 the 1 J E prefix alone exceeds 28K = 14/9. Of 18, 28, 38 only 38 is possible, even with a further nonnegative tail. If the tail is exactly L₂ = ℓ, then n + r = 64 gives 26 high-rate recipients at n = 38. If L₂ is free in (0,1/8), 36L₂ must be one of 1, 2, 3, 4. Imposing L₂ < K instead forces 36L₂ = 1 again. The group of four gives B = (4 + q)/36 for q = 0 through 4. The q = 2 value equals D, which a separate sign-distinctness assumption would forbid.

## Second proof • no need for the disputed 11 J row

Now use the exact third amount 1 J E L₂ and identify L₂ = ℓ. Solving the 10 J and 11 DD equations gives

    t = 11p − 10a,    v = 2p − 3a
    x = 13/(6t),      ℓ = v/(6t).

The equations require t > 0. Substituting in nℓ + rx = 7/4 + ℓ gives 26r = 21t − 2(n − 1)v. Since t + v = 13(p − a), it follows that 13 divides (19 + 2n)v. For n = 18, 28, 38 the factors 55, 75, 95 are all nonzero modulo 13. Therefore 13 divides v. As 0 < v ≤ 20, v = 13. The only admissible p, a are 8, 1. This recovers the same pair and n = 38. The proof uses the disputed KH ending instead of the disputed HT entry.

## Failure tests

- **Same group.** If both elevens are the same people on unchanged rates, equal composition would require DD = J and hence D = 1/4. With D = 1/6 the two counts require at least six people to switch. If they are two references to just one allocation, using them as separate constraints is unwarranted.
- **Different count or D.** Replacing the first 11 by 10 permits a second rate pair (1/20, 1/30). With both elevens and D = 1/5 the pairs are (1/20, 1/30) and (1/20, 1/40). These cases still require 38. With D = 3/14, K = 1/14, ℓ = 1/28, B = 5/28, (p,a,b) = (4,1,3) work for 28 or 38, with r = 22 or 12.
- **Both assumptions relaxed.** Drop the second HT eleven and free L₂ from the lower rate. The single pair K = 16/138 and ℓ = 3/138 now works for all three readings with p = 3, a = 1, q = 0. The required (r, L₂) values are (15, 5/92) at 18, (13, 1/12) at 28 and (10, 5/276) at 38. Each L₂ is positive and below K. These are alternative calibrations, not a common L₂ across the readings.
- **Reciprocal D.** Holding both elevens and the exact KH ending, put T = 10h + p = 11h + b. Then nh + r = 7T/2 + h, so T is even. For 18 the lower bound 79h/2 exceeds 18(h + 1). For 28, the bounds 11h ≤ T ≤ 10h + 10 and 7T/2 ≤ 27h + 28 allow only (h,T) = (1,12), (1,14), (2,22). None has 4TD = 11h + a for a reciprocal integer D strictly below 1/4. In particular D = 1/5 fails the integrality test at T = 14. The 28 countermodel needs a wider domain.

## Source caution

[GORILA I pp.150–151](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=186) places the first 11 after a label, followed by *303 DD and FIC DD. The original .5 table gives a damaged ]14 and doubtful J. [GORILA V p.73](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=126) revises this to ]11 with a damaged *303 and dotted J. Neither numeral identifies the people or proves common scope. [KH 7a, GORILA III pp.28–29](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=53) uses *303 with an attached D, unlike HT’s plain *303. Identical unit scales across those entries are an additional assumption. If the scales differ, the equal-halves subtraction need not hold. The result is a constraint on readings and counting conventions, without independent confirmation of any rates or interpretation of the labels.

[The check](joint.py) verifies the illustrated branches by rational enumeration. Compare `python -I -B joint.py` with [joint.json](joint.json). The proposed uniqueness was known before this audit.
