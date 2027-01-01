# Reversing a numerical restoration by changing the comparator

1 January 2027. Independent derivation from the [given premises](PLAN.md)
and [source ledger](SOURCES.md). All target outcomes are exposed.

**The unscaled transfer from SU on KH 11 forces 38. The transfer
from the actual A624 on KH 6 forces 18 when the final amount ends
at L₂. The two anchors are incompatible.** This is an objection to
reading the numeral from two common rates. Retain 18, 28 and 38.

## Independent anchor within the same product

KH 6.6 has ]-RE · \*334 1 A624 J PI-SA[. Under a basis-and-share
reading, the clerk paired one unit of the \*334 class with J of A624.
On KH 7a the clerk paired E-NA-SI · A571 10 with A624 J, then
I-JA-PA-ME · TA-TA · QA-TI-KI A571 4 with A624 B. The next
A571? quantity is damaged, and A624 1 JE L₂[ follows. The records
can equally well inventory two associated entries in sequence.
Nothing says one **caused** the other or fixes who gave what.

Let J=1/2. One of the two positive individual rates must be 1/2.
Ten together give the same 1/2, so even a single share that large is
impossible among the ten. The rates must be 1/20 and 1/2. This uses
neither B nor HT 120 and correctly allows the four at B=1/5. The
damaged left side on KH 6.5 gives a second 1 followed by A624 J,
but KH 8.2 with a damaged label and 2 followed by A624 J fails
(only 1/10, 11/20 or 1 possible). Pooling the reverse SI 14 with 2
fails too. The KH 11 unscaled SU 3 cannot give a total strictly
between 3/20 and 23/148. Plain \*303 B after \*306 4 there fits.

A proper tail after 1 gives exactly the following possibilities for
the last group. A high count h yields (n+9h)/20. Take E=1/4.

| n | h | Total | L₂+c | c=0 | c=L₂/2 |
|---|---|---|---|---|---|
| 18 | 2 | 9/5 | 1/20 | yes | yes |
| 28 | 1 | 37/20 | 1/10 | no | yes |
| 38 | 0 | 19/10 | 3/20 | no | no |

The last two columns impose both HT deductions below and the
fraction ordering. For an arbitrary positive continuation all three
are possible. For instance A=1/20, K=229/1480−L₂ and L₂=1/20 give
all three rows with c=0, 1/20 and 1/10 respectively. Without HT 120
the 28 row closes if 1/10=L₂<K<1/8. The closed 18 decision needs
a bound on L₂ stronger than the ordering alone.

At the broken **first** entry of KH 7a the analogous four have
possible totals 1/5, 13/20, 11/10, 31/20, 2. The visible unit stroke
leaves the last three. Treating A641 as the same subject as \*334
and giving it only the rate on KH 6.6 predicts **2**, a stricter
test. [The corrected edition and fracture](SOURCES.md) leave the
identification and amount unresolved. A secure stop at 1 would
falsify even the mixed prediction.

## Alternative using KH 11 SU 3 instead of KH 6

Write S=K+L₂ and abbreviate L₂ by L. Assume the HT 120 marked
amounts are gross, followed by the exact amounts after deductions
S and B. With 0<A<2/5 and J=1/2 this gives

    74(1−S)=62+J+A,   60(1−B)=48
    S=3/20+e,    e=(2/5−A)/74 in (0,1/185),    B=1/5.
    0<L<K<1/8  iff  1/40+e<L<3/40+e/2  at that S.

Let p,q,r,h,t count high shares among 10,4,3,n,7 respectively. For
u<v the ten and four have equal mean 1/20 so θ=p/10=q/4. The SU
three of KH 11 give S only if

    d = v−u = e/(r−3θ),    u=1/20−θd,    v=1/20+(1−θ)d.

Thus θ=0 and r=1,2,3 or θ=1/2 and r=2,3. All imply

    33/740 < u < v < 41/740
    32v < 7/4+L < 41u.

The lower count bound uses c≥0, the upper requires c=0. Without
the proposed last digit [exact enumeration](rates.py) admits every
integer 33–40 for closure. With the digit, n=38 for either tail
policy and

    Y = L+c = 3/20 + (h−38θ)e/(r−3θ).
    T = 7/20 + (t−7θ)e/(r−3θ).

T is an unobserved amount after SU 7 A626[ on KH 22. Assignments
of t are independent of h, with all eight possible. No value is
restored. The unscaled reverse SI 14 A627 2 fails even with all
shares at v.

* **Positive continuation.** Each of the five triples permits
  h=0,…,38 for sufficiently small e. Across these 195 possibilities
  0<c<13/40, sharp since Y≤3/20+38e, L>1/40+e and θ=0,r=1,h=38
  approaches the upper bound. T fills (231/740,287/740). Take
  θ=1/2,r=2,h=19 and t=0 or 7 for either side of the center, and
  θ=0,t=0 at the center. This allows c above the size of a proper
  residual. No such excess is needed for these T witnesses.
* **Closed.** At θ=0 or r=3, Y≥3/20−38e/3>3/40+e/2. Thus
  (p,q,r)=(5,2,2), K=(39−2h)e, L=3/20−(38−2h)e.
  The exact possible h are 0,…,12. Each interval is
  3/[20(77−4h)]<e<min(1/185,1/[8(39−2h)]). The union is
  (3/1540,1/185). Multiplying by |2t−7| shows
  |T−7/20| in (3/1540,1/185) or (9/1540,7/185), both sides
  attainable. For example A=1/20 and h=10 give
  (u,v,K,L)=(67,81,133,96)/1480.
* **Half L continuation.** Requiring Y=3L/2 instead leaves
  (p,q)=(5,2), r=2 with h=0,…,15 or r=3 with h=0,…,9.
  The absolute difference from 7/20 ranges over (3/3220,7/185).
  This is a [sensitivity case](../../059/REPORT.md), not evidence
  for an additional mark.

## What actually excludes the other counts?

Release only the 60 deduction. Then v=1/20+(10−p)e/(10r−3p).
The largest multiplier of e is 7 at p=3,r=1. All others are at
most 2. Even 7 excludes 18. Only 7 allows 28, where
B=1/5+(10q−12)e and (10h−85)e>3/8, hence e>1/520. Necessarily
B<51/260 or B>14/65. The net on 60 must depart from 48 by more than
3/13. A net of 48¼ works with h=28,q=1 and
(A,B,u,v,K,L)=(59/240,47/240,7/160,31/480,3/32,7/120).

A smaller structural change is decisive. Keep both deductions
and c=0. Let only the displayed SU/A626 amounts be multiplied by
λ=1+20e/3 relative to the unscaled shares. Set L=1/20, K=1/10+e.
The rate of 1/20 alone now gives J for ten, B for four, S after
scaling for three and **the same T=7S/3** for seven in all three
histories.

| n | u | v | h | Last total | Reverse unscaled |
|---|---|---|---|---|---|
| 18 | 1/20 | 3/20 | 9 | 9/5 | 13 high, one low |
| 28 | 1/20 | 3/20 | 4 | 9/5 | 13 high, one low |
| 38 | 1/25 | 1/20 | 28 | 9/5 | fails |

This is one tuned equality. It can lie arbitrarily near λ=1 as
A approaches 2/5, and is 229/222 at A=1/20. At the excluded
boundary A=2/5 it works even with λ=1. Alternatively the first
two histories need no scaling if only the SU three can divide a
share, with a total of 10e shares at the higher rate. The two
alternatives expose a lack of independent evidence for a common
scale and indivisibility. They do not identify an actual measure.

## Verification

Run `python3 -B research/iterations/065/rate_review/check.py`.
It replays [53 SMT-LIB cases](queries), 23 satisfiable and 30
inconsistent, nine reduced conflicts and 58 deletion witnesses
in [results.json](results.json). Independently it regenerates
[pairs.tsv](pairs.tsv) and all [234 projected intervals](windows.tsv).
Each open interval is constructed by intersecting affine inequalities
in e. Midpoint sign assignments in the ledger are examples, with two
additional interior points checked per interval. Three projection
policies overlap. None of these counts are statistical evidence.
