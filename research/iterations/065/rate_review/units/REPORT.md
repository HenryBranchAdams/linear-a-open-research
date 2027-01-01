# What if the modifiers really resize the measure?

1 January 2027. Independent tests of the [modifier](../MODIFIER_PLAN.md),
[plain control](../PLAIN_PLAN.md) and [common systems](SHARED.md)
hypotheses. Use the [source ledger](../SOURCES.md) and the
[separate \*306 review](../../306/SOURCES.md).

**Every proposed D at or below E=1/4 fails before the damaged
numeral is used** if we include the plain \*303 after \*306 4 on
KH 11.3. Allowing any real D up to one does not save exact
**rational** fractions with closure and the SI reverse. This
exclusion is about one accounting theory. Different kinds of
entries, qualitative modifiers and a lost continuation remain live.

## Premises and units

Use the [HT 120 deduction equations](../REPORT.md), with B=1/5,
S=K+L₂=(23/2−A)/74 in (3/20,23/148), 0<L₂<K<1/8. Write L for L₂.
J=1/2 and E=1/4. Write x<v for positive individual contributions
**in plain \*303 units**, δ=v−x, and M(n,h)=nx+hδ for h high
contributions to n units. No direction of transfer is needed.
Attached D, E and K make a unit physically that fraction of one
plain unit. Assume 0<D≤1.

| Passage and count | Required physical amount | High count |
|---|---:|---:|
| KH 7a A571 10 A624 J | D/2 | p |
| A571 4 A624 B | D/5 | q |
| A571? n A624 1 JE L₂[ | D(7/4+L+c) | h |
| KH 11 SU 3 A626 K L₂ | S/4 | r |
| optional KH 11 \*306 4 \*303 B | 1/5 | w |
| optional KH 7b SI 14 A627 2 | 2K | z |

The count candidates are 18,28,38. The projection for KH 22 SU 7
is T=4M(7,t) for each t=0,…,7. It is never observed. Closed means
c=0, positive means c>0, proper means c>0 with L+c<1/4. No
evidence is claimed for how to spell any constructed continuation.

## An elementary test using the plain four

The plain four need v≥1/20, larger than the **whole** measured SU
amount S/4. Therefore r=0, x=S/12>1/80. Also D/5≥4x and
**D≥5S/3>1/4**. Equal means of the first two rows imply
p/10=q/4. With the plain four we have

    q in {0,2,4},  1≤w≤4,   δ=(1/5−S/3)/w
    D=5(4x+qδ)=q/w+(1−q/w)5S/3.

Thus q≤w. The only D bands have q/w equal to 0, 1/2, 2/3 or 1.
No trial of 1/6, 1/5, 1/4 or 1/3 survives. Every displayed T
exceeds 7/20. At all low it is 7S/3. A new SU 7 amount at or below
7/20 would defeat this transfer even if a positive continuation on
KH 7a were allowed. A literal KH 6 singleton is already inconsistent
with this plain model, regardless of the last count or the reverse.

### The three roots

Add the reverse and require closure. Now K=7S/12+zδ/2 and z/w<1/2,
since z/w≥1/2 would give K≥S/2+1/20>1/8. Conversely the remaining
integer pairs with z/w<1/2 keep 0<L<K<1/8. Substitution into

    n S/12 + h δ = D(7/4 + S − K)

leaves a quadratic for each discrete assignment. Only three have
roots inside the allowed interval.

| n | q | w | z | h | Equation for S | Discriminant |
|---:|---:|---:|---:|---:|---|---:|
| 18 | 0 | 4 | 1 | 6 | 275 S² + 675 S = 108 | 574425 |
| 28 | 0 | 3 | 1 | 2 | 425 S² + 405 S = 72 | 286425 |
| 28 | 2 | 4 | 0 | 21 | 125 S² + 390 S = 63 | 183600 |

Each polynomial has a single positive root. None of the discriminants
is square. Hence **the model cannot work with rational S**, even
before imposing a named chart. In particular A=1/20 fails.
[plain.py](plain.py) uses integer square roots and exact arithmetic
in the relevant quadratic extension, including the original postings.
[direct.py](direct.py) independently blocks the entire projected
disjunction in the nonlinear originals for [18](nra/closed_18_other.smt2)
and [28](nra/closed_28_other.smt2), and [rejects 38](nra/closed_38.smt2).

Remove the reverse. Closure then admits 2,3,4 projected assignments
for 18,28,38 respectively, or 0,3,4 at A=1/20. Keep the reverse
but allow a proper positive continuation and all three work, with
5,27,27 assignments respectively, or 4,25,27 at A=1/20. These are
overlapping model families. [plain.tsv](plain.tsv) gives examples
and all three closed roots with the reverse. The open-interval
search partitions at all real roots of the remaining inequalities
and samples a rational between adjacent roots, with no numerical
tolerance.

## Does SI help without the plain posting?

The [fixed-D ledger](fixed.tsv) exhausts mixtures at each trial D.
For fixed θ=p/10=q/4 set x=D/20−θδ. All equations and bounds are
affine in δ. When the reverse is absent eliminate L using
S−1/8<L<S/2 and also require L≤M(n,h)/D−7/4. Each example is
substituted back, including an equality under closure.

| D | SU, closed | SU and SI, closed | Both and A=1/20, closed |
|---|---|---|---|
| 1/6 | 18,28,38 | 18,28 | none |
| 1/5 | 28,38 | 28,38 | none |
| 1/4 | 38 | 38 | 38 |
| 1/3 | 28,38 | 28,38 | none |

With free D all counts remain possible even at A=1/20. D=229/888
is a constructed example where S=3D/5. It is not an estimate.
If the KH 6 singleton is added instead of the plain row, its rates
in D-units must be 1/20 and 1/2. Under closure only n=18 works
and L=1/20. For r and z integer, S=D(3+9r)/5 and K=D(14+9z)/40.
Subtract to fix D from L. The sole survivor has r=2,z=11,
D=2/55,S=42/275,K=113/1100,A=109/550. Its unusual scale costs
another premise. It misses all prespecified D values.

## Same signs, same rates, different readings

Keep everything fixed between two candidate counts n<m except h.
Let g be the number of high shares that disappear as the count
increases, b=m−n. Then gδ=b x, so for each g=1,…,n

    x/D = g/[20(g+θb)],   v/D = (g+b)/[20(g+θb)].

All shared totals now reduce to rational multiples of D.
[shared.py](shared.py) intersects the exact intervals on D or
uses the equality given by closure with SI. For a triple, h drops
by g at each increment of ten. The [joint ledger](shared.tsv)
gives counts of discrete projections and a witness for each
non-empty tier. No shared pair can include the plain four,
because then g=b w S/(12/5−4S) lies strictly between bw/12 and
115bw/1316, with no integer for b=10,20 and w=1,…,4.

Without the plain four, keep x=1/130, v=1/65, A=3/26, B=1/5,
K=27/260, L=1/20, r=2, z=13 throughout.

| D | p | q | First history | Second history |
|---|---:|---:|---|---|
| 2/13 | 0 | 0 | 18, h=18 | 28, h=8 |
| 3/13 | 5 | 2 | 28, h=26 | 38, h=16 |

All have c=0 and the same possible KH 22 amounts (14+2t)/65.
The first row and second row differ in D. A common **18 and 38**
with closure is impossible even without SI. With p=0, 38 low shares
alone reach 19/10 in D units. With p≥5 the common total divided by
D is at most 18(g+20)/(20g+40p), at most 189/110 for g≥1.
Both are outside (7/4,7/4+23/296).

With an open end even a triple fits. Take A=1/20, D=229/888,
x=229/17760, v=11x, K=7x, L=5x, c=1519/17760 and
p=q=r=z=0. High counts 2,1,0 yield exactly 19/10 at all
three readings. If the plain entry or a literal modifier elsewhere
invalidates that system, it is still a counterexample to inferring
the last numeral from SU and SI alone.

## Replay

Run `python3 -B research/iterations/065/rate_review/units/check.py`.
It regenerates the three ledgers, the [ten linear queries](queries)
with [four reduced conflicts and 22 deletion witnesses](results.json),
and [14 nonlinear queries](nra/status.json) including eight satisfiable
cases. Algebraic witnesses are independently checked against the original
SMT assertions. An unknown or timeout cannot pass as an exclusion.
