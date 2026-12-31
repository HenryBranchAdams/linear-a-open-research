# What the constraints identify

**Decision.** Use satisfiability modulo theories (SMT) for the core, with finite enumeration where all surviving assignments or patterned word sets are useful. The question is whether any readings can satisfy a precise claim. For each claimed necessity, query its negation. For a claimed unique sign map, exclude that entire map and search again. For negative results, change one premise at a time and preserve countermodels. The model can detect incompatibility but cannot tell whether a failure comes from a scribe, an editor or a modern interpretation.

## Choice of methods

| Method | Task considered | Decision |
|---|---|---|
| [SMT-LIB](https://smt-lib.org/logics.shtml) with [Z3](https://microsoft.github.io/z3guide/docs/theories/Arithmetic/) | Incomplete signs, disjunctions, strict inequalities, arbitrary real fractions and impossibility checks | Primary. Quantifier-free linear real arithmetic suffices. The finite labels are equality-constrained code points. No denominator grid, phonetic distance or list of candidate languages. |
| [CP-SAT](https://developers.google.com/optimization/cp/cp_solver/) and plain SAT | Sign inventory, order and allocations | Excellent discrete fit. Unknown denominators and strict open intervals would need an extra reduction or bound. Simple finite joins are easier to inspect here. |
| [Answer set programming with linear constraints](https://docs.potassco.org/clingo-lpx/use/quick-start/) | Alternative readings, exception rules, conditional sums | Viable. No default negation or stable-model semantics needed. Absence from an incomplete list stays unknown. |
| [Lean](https://lean-lang.org/) or another proof assistant | Verified mathematical lemmas | Useful to certify a stable theory. The current need is repeated alternative model search and recovery of witnesses. Short pencil proofs accompany the most important exclusions. |
| [Stan](https://mc-stan.org/) or probabilistic language models | Rank noisy matches and predict missing strings | Useful after specifying a credible error process and sampling model. Very small selected data make posterior rankings sensitive to priors. Use out-of-sample challenges and conditional shuffles as diagnostics here. |

The choice was based on the kinds of statements to decide. This is a conceptual comparison, not a speed benchmark. Python generates portable SMT-LIB 2 and handles finite joins. No machine-learned score enters a hard constraint. A satisfying assignment demonstrates logical compatibility only. “Forced” always means common to every solution *within the specified hypothesis*.

## A. Can KI-RO restore a 4 to 1 proportion?

[Uchitel, Minos 39, p. 14 and Table 8](https://gredos.usal.es/bitstream/handle/10366/133945/Ships_and_shipment_in_Minoan_Linear_A.pdf?isAllowed=y&sequence=1#page=6) proposes adding the deficit to the olive quantity to reach 100 against 25. I tested two precise versions, exact per row and exact on the pooled quantities. A rough, planned, rounded or whole-part ratio is a different hypothesis. His table shows X in the first KI-RO position. I also allow a larger 1 + x from the edition, which is more favorable to closing the account.

I checked [GORILA I, pp. 210–211](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=247) against the previous apparatus audit. See the archived review in sources/HT123.md for [Montecchi 2019, pp. 146–148](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=158), edition alternatives and damage. [SigLA](https://sigla.phis.me/document/HT%20123a/) and the [sign index](https://lineara.eu/documents/HT-123a/) do not list a separate J after E at the line break. They do not independently resolve that boundary. The digital text, editions and tracings represent one object, HM 1367+1371.

| Row | OLIV | Sign *308 | KI-RO |
|---|---:|---:|---:|
| KI-TA-I | 31 | 8 + E | 1 + x |
| PU-*131a | 31 + J | 8 + E [+ J?] | q + y |
| SA-RU | 16 | 4 + t | J + E |
| DA-TU | 15 | 4 + E | J + E |
| Proposed closings | 93 + J | [2]5 + H | 6[ with a 5[ variant |

DA-TU follows Uchitel’s printed table. The linked SigLA word list has DA-KI. Nothing depends on that label. The brackets above describe alternatives and damage. q is 0, 1 or 2. J, E, H, x, y and t are positive proper amounts, with J + E < 1. We need not equate x, y or t even if editors assign the same sign. Let m ≥ 0 cover any further *308 amount. All branches assume one consistent scale per column, without claiming a substance for *308. KU-RO is visible for the first two closings. A separate sum for KI-RO needs justification.

### One row alone

At DA-TU the proposed equation is 15 + J + E = 4(4 + E). That requires J = 1 + 3E, impossible. Even a wholly unanalysed proper tail C in place of J + E leaves the left side below 16 and the right side above 16. With the usual halves and quarters the two quantities are 15¾ and 17. See row4 and row4_free_compound.

### The stronger alternative of pooling everything

With additive EJ in the second row, the two equations are

    24 + 3E + J + t + m = 25 + H
    93 + J + 1 + x + q + y + 2(J + E) = 4(25 + H)

Eliminating E gives the identity

    7J = 4 + 10H + 2(t + m) + 3[(2 − q) + (1 − x) + (1 − y)].

Therefore **J > 4/7**. Ordinary addition on [HT 104](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=207) gives 45 + J + 20 + J + 29 = 95, hence J = ½. The conflict needs neither E = ¼ nor the disputed terminal six. The check also works if the first KI-RO lacks its leading 1, since that adds 3 on the right of the identity. It fails to address an extra unrecorded KI-RO amount.

The cutoff is sharp. For sufficiently small positive δ let H = t = δ, m = 0, q = 2, J = 4/7 + 2δ, E = 1/7 − 2δ/3 and x = y = 1 − δ/3. Both equations hold. For a simpler example take J = 2/3, E = 1/9, H = t = 1/36, q = 2, m = 0 and x = y = 17/18. The KI-RO sum is 6 + 4/9. None supplies a historical fraction value.

Two more restrictions follow even without HT 104. If q ≤ 1 the identity demands J > 1. If x ≤ t or y ≤ t the identity demands 7J > 7 + 10H − t, and t ≤ 1 + H − J from the first equation. This forces J > 1 again. Thus accepting Montecchi's 2 plus a fraction alone cannot rescue the exact model if the broken third *308 fraction includes either of those same two complete KI-RO tails. See aggregate_low_q and aggregate_shared.

| Change from the aggregate test | Result |
|---|---|
| Drop J from the *308 line break | 9J replaces 7J. With J = ½, E = ⅓, H = t = 1/48, x = y = 23/24, m = 0, q = 2 the balance works. E = ¼ still fails. |
| Use only a terminal 6 + z with 0 < z < 1 instead of summing KI-RO | J = ½, E = ⅛, H = 1/16, t = 3/16, m = 0, z = ¾ works. Fixing E = ¼ again fails. |
| Allow an extra KI-RO amount w at J = ½, E = ¼ with EJ | w must exceed 1. The olive sum plus visible KI-RO is below 100 and the fourfold target exceeds 101. Even w = 1.01 can work with freely varying tails. |
| Use a rounded target or whole parts | The argument is outside that model. On the illustrative scale, 93½ plus 6½ gives 100 against the integer part 25. This does not require the visible rows to total 6½. |

### Does a more flexible adjustment work?

Write O for OLIV, M for *308 and K for KI-RO. Let F(O) be a common positive increasing target. A shortfall of *308 means F(O) = M + D(K), an excess means F(O) = M − D(K). A shortfall of OLIV in a proportional relation would have the second orientation. D is positive and strictly increasing, otherwise free at each distinct K, or simply D(K) = K as a stricter control. F is proportional, affine, increasing and concave, or merely increasing, all over the observed points. Piecewise linear interpolation supplies an actual function for the last two cases. These are exact models, not general laws of production.

At J = ½ and E = ¼, using only the rows and flexible D, these directions survive for proportional, affine and increasing concave F.

| Second *308 tail | q = 0 | q = 1 | q = 2 |
|---|---|---|---|
| E + J | shortfall of *308 | either | excess of *308 |
| E alone | excess of *308 | either | shortfall of *308 |

For EJ, O and M both rise by J from row one to row two. A correction increasing that change gives a slope above 1. The slope between O = 15 and 16 is t − E < 1 because K is identical there. Concavity forbids the acceleration. At q = 2 the correction increases for the shortfall rule, at q = 0 for the excess rule. With E alone, M does not change in the first pair. A positive increase now requires the opposite direction. If F need only increase, both EJ directions fit the rows. This dependence is why assigning a direction from a preferred transcription is unsafe.

The four scopes in matrix.csv are rows only, also exact *308, also J + H ≤ 1 (motivated by HT 93a and conditional), and finally also visible KI-RO at least six. For EJ, exact *308 plus the ceiling entails t + m = H − ¼ ≤ ¼. Equal K on the last two rows makes a strictly increasing F impossible. This extends the earlier monotonicity check to both adjustment directions. For E alone under all conditions, only q = 2 and the shortfall of *308 survive, even with the most flexible increasing schedule. If x = y and the third goods tail contains that same X, the only numerical boundary is x = y = t = ¾, H = ½, q = 2, m = 0. This demands J + H = 1 and X = J + E. A strict proper JH or forbidding equivalent compounds kills it. Open interpretations include separate accounts, differently scoped closings, a nonadditive compound, variable rates and missing text. No model implies a translation of KI-RO.

## B. Reproduction and proof status

Run python3 -B formal/run.py from the packet root. The core generates 425 individual SMT-LIB queries, of which 175 admit models and 250 conflict. These counts describe deliberately overlapping questions, not frequencies. Of those queries 384 form the comparison matrix. Including deletion and witness checks, the reference run made 774 solver calls. The two additional sign queries jar_fit and jar_rival come from minimal.py and are logged separately in minimal.txt.

The engine uses Z3 4.13.3 via the C interface. It can also find the shared library in a z3-solver installation or at Z3_LIB. Each .smt2 file is independently usable with a solver accepting SMT-LIB 2. For each returned model, a separate evaluator rechecks every original assertion with exact Python Fraction arithmetic. A deletion filter reduces selected contradictions to one inclusion-minimal set of grouped assertions, then checks a witness after removing each group. These witnesses belong to the reduced set, not necessarily the full theory. They do not assign blame to a particular assumption. No proof certificate from a second SMT engine is claimed. Check the algebra above, the exhaustive sign joins and the separate arithmetic enumerations in roles and material.

The chart files encode sign identities as Unicode integers constrained by explicit disjunctions, even though the underlying sort is Real. This use of integers is just naming. Blocking each satisfying assignment and searching again establishes completeness of the finite map sets. No calculations use distances between sign numbers. See SIGNS.md for the selection and controls.
