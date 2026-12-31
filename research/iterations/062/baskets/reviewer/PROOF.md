# A necessary and sufficient comparison with a common signed change

Let A and B be the observed nonnegative vectors outside the two marked
documents. Write C and D for the marked vectors before subtracting any
proposed change. If all four underlying vectors are nonnegative real
mixtures of two nonnegative vectors, and exactly the same signed vector
s has been added to produce C and D, then A, B and C − D are in the same
two-dimensional linear span. Their determinant vanishes.

If A and B are independent this is sufficient as well. Express
C − D = u A + v B. Put u⁺ = max(u, 0), u⁻ = max(−u, 0) and likewise
for v. Take the bundles themselves to be A and B. The first two rows
use coefficients (1, 0) and (0, 1). For C choose (u⁺, v⁺) and for D
choose (u⁻, v⁻). Both latent vectors are nonnegative. For s choose
C − u⁺ A − v⁺ B. This is also D − u⁻ A − v⁻ B. Adding a common
nonnegative baseline to both sets of marked coefficients simply shifts s
by another element of the span, so requiring every marked row to use at
least one bundle cannot rescue a failed determinant. Common narrowing to
integer coefficients alone cannot exclude a rational witness if bundle
scales are free. Divide each bundle by a common coefficient denominator
and multiply all coefficients by that denominator.

Independence is needed for the constructive implication. The determinant
is necessary even without it. Binding a coefficient to a measured unit,
requiring s to have a prescribed sign or demanding positive content of
all three goods in each bundle would change sufficiency.

## Which quantities enter

Use the three *written columns* (*303, NI, VIN) in that order. A common
unit per column is essential. Independent changes in the scale of an
entire column cancel. Interpreting these as grain, figs and wine adds
no premise needed in the mathematics. None of the four closing counts
is needed either. The allocation interpretation is conditional on the
[readings](SOURCES.md).

The letters j,e,b,d,h are numerical values of J,E,B,D,H. The vectors are

    A = HT 27a.8  = (9+j+e+b, 10+b, 7)
    B = HT 89.5   = (2+j+e, y, w)       y = 2+e or 2+j
    C = HT 100.4  = (5+e, 2+2d, 2+j)
    D = HT 94a.3–4 = (5, 3+h, z)        w ≥ 6, z ≥ 0

The fourth includes a free wine amount even when no such item can be
read in the lacuna. A larger value makes the primary exclusion stronger.
The three marked oils on HT 100 neither enter nor replace wine.

Write the cross product A × B as (P, −Q, −M). Direct expansion gives

    P = (10+b)w − 7y
    Q = (9+j+e+b)w − 7(2+j+e)
    M = (10+b)(2+j+e−y) + (1−j−e)y.

Thus the common-change model requires

    P e + Q(1−2d+h) = M(2+j−z).                                    (1)

### Exclusion without the usual J or E values

Take nonnegative fractions with j+e ≤ 1, b ≥ 0, d ≤ 1/2, h ≥ 0.
There is no upper bound on b or h in this argument. In either reading
P ≥ Q ≥ 39+6b, because P−Q = (1−j−e)w + 7(2+j+e−y)
and Q ≥ 40+6b−j−e. Also M ≥ 0. The following two alternatives suffice.

* **NI 2E.** Require d ≤ e. Then
  M = (10+b)j + (1−j−e)(2+e) ≤ (10+b)(1−e).
  The left of (1) is at least Q(1−e), strictly larger than
  3(10+b)(1−e) for e < 1. The right cannot exceed that last bound.
  If e = 1 the left is positive while M = 0. Alternatively, if j ≤ 1/2,
  d ≤ 1/4 suffices without any d versus e order. Then
  M ≤ 2+(8+b)j ≤ 6+b/2, so 3M ≤ 18+3b/2 < Q/2.
* **NI 2J.** Require d ≤ 1/4. Then M ≤ 3+(10+b)e, while the left
  of (1) is at least (39+6b)(e+1/2) > 9+3(10+b)e ≥ 3M.
  One can instead use d ≤ e and 2d ≤ 1. In that case the left is
  at least Q max(e,1−e). The right is at most
  9(1−e)+(30+3b)e ≤ (39+6b) max(e,1−e).
  The only possible tie requires b=0 and e=1/2. At that point
  (2+j)(10+b)e is strictly below 3(10+b)e since j ≤ 1/2.

Thus the weak order d ≤ e plus proper JE and DD suffices for **both**
NI readings. No choice of exact values on that domain can fix the
contradiction. The proof uses neither an inequality between j and e
nor a bound on the unrecorded quantity z beyond nonnegativity.

### Sharp boundaries for the requested numerical domain

Return to j=1/2, e=1/4, 0 ≤ b,d ≤ 1/4, 0 ≤ h ≤ 1.
Here M is strictly positive. Let q,r be amounts of *303 and NI added
to D, either by a hypothetical correction or by expanding the scope of
the heading beyond its immediate row. The required wine difference is

    Cw − Dw = [P(1/4−q) + Q(1−2d+h+r)] / M.                         (2)

The observed maximum is 5/2. Each entry below is the **minimum**
right side of (2), including continuous fractional values and w ≥ 6.
The first four rows fail on both readings. The later groups remain
hypothetical and line .5 is damaged. The fifth row deliberately breaks
the pairing of two neighboring goods to test sensitivity.

| Scope added to .3 | q | r | NI 2E | NI 2J |
|---|---:|---:|---:|---:|
| none | 0 | 0 | 491/89 | 242/25 |
| .4 pair | 2d | 2d | 451/89 | 229/25 |
| .5 pair | 1/2 | d | 294/89 | 301/50 |
| both pairs | 2d+1/2 | 3d | 254/89 | 11/2 |
| only .4 *303 | 2d | 0 | 137/89 | 72/25 |

For the last case only 2E is feasible. It would require z ≤ 171/178,
incompatible with either two or four if one of those figures really
measures wine. With no added goods the greatest formal z would be
−537/178 or −359/50. Even setting z to zero cannot work.

Further one-at-a-time changes have these sharp limits. The common
change is retained for the first two. For the last row use C with
λs and D with s, λ positive. There the span condition is
(A × B)·C = λ (A × B)·D. Sufficiency follows by dividing the negative
parts of the two coefficients by λ in the construction at the top.

| Changed premise | NI 2E | NI 2J |
|---|---:|---:|
| Minimum extra *303 on HT 94a alone | 179/472 | 359/680 |
| Maximum HT 89 wine amount *inside* the common allocation | 879/236 | 349/118 |
| Minimum multiplier λ for the change on HT 100 | 1283/1104 | 1875/1516 |

Consequently, splitting off some HT 89 wine requires leaving at least
537/236 or 359/118 of the minimum six outside the bundle. A common
per-person change based on 110 or 111 versus 97 fails in **both**
orientations, as does one scaled by 5 versus 5+E. Multiplication by
17/12 on HT 100 passes for both readings. The reciprocal fails. This
last comparison is an artificial stress test. No date or ration in the
four texts implies 17/12.

**Hand check.** Set b=h=0, d=1/4, w=6, z=0. Then (P,Q,M) is
(177/4, 157/4, 89/16) or (85/2, 157/4, 25/8). Substitution reaches
every lower bound in the first table. The same corner gives equality
at the individual changes in the second table, changing w itself in
the second case. To verify optimality, clear the positive denominator
of each inequality. The result is affine in each of b,d,h,w,z separately.
It has no wz product. For each of the eight endpoints of the b,d,h box
check its value at w=6,z=0, its slope in w there and the coefficient
of z. Affine interpolation gives the result throughout the box and
both unbounded rays. For the changed wine bound substitute its proposed
new minimum w in the same argument. For λ use the signed dot products
directly. The numerator is positive, so a nonpositive denominator
cannot give a positive multiplier. [audit.py](audit.py) checks these
inequalities by rational arithmetic and separately issues 54 Z3 queries.

### Witness if a single reading changes

For a stress test change the *303 in HT 94a.3 from 5 to **6**. There is
no positive epigraphic argument here for doing so. Use b=1/9, d=1/10,
w=6, z=37/30 and h=2/9 on 2E or h=1/9 on 2J. On either branch,

    C − D = (4/9)B − (1/5)A.

Use A and B as the bundles, 4/9 of B on HT 100, 1/5 of A on HT 94a
and the same change D−A/5 on each. Every marked underlying allocation
is positive. Another pair retains z=2 with w=8, b=1/32, d=1/8,
h=30/256 or 19/256, C−D = (11/64)B−(1/8)A. Neither example restores
a missing amount. The alternative y changes the nuisance parameter h.

### Solver audit

Run `python3 -B research/iterations/062/baskets/reviewer/audit.py`.
To regenerate the archive pass a separate output directory. The check
uses the C055 engine and C056 study and replay routines. Project
C−λD = −u A + v B to linear arithmetic with unrestricted u and v,
s = ub and t = vw. Take s between 0 and u/4 in either order. Take
t ≥ 6v for positive v, t ≤ 6v for negative v and t=0 when v=0.
The threshold probes substitute a different lower bound for 6. Recover
b=s/u and w=t/v for nonzero coefficients. Use zero and the lower
bound on the corresponding zero branches. Hence the projection is
exact with no sign assumption on either coefficient. Every physical
SAT case is checked back in the original three columns and with full
nonnegative bundle assignments. Formal equality tests allowing
negative z check (2) without making a physical feasibility claim. The
two ordinary conflicts have deletion witnesses in the projected
variables. These are diagnostics of the equations dropped, not
alternative editions of the tablets.
