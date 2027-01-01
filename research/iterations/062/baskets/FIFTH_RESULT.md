# What a shared provision schedule would require on HT 99a

1 January 2027. [Design](HEADER.md) · [four accounts](reviewer/SOURCES.md) · [limit](LIMIT.md) · [fifth forecast](FIFTH.md) · [fraction test](TAILS.md). The amounts and list were already exposed. This is retrospective. No withheld object has confirmed the interpretation.

**Read the grouping. Leave the transfer open.** On HT 89, A-SA-RA₂ · *307 heads five entries, 23 + 22 + 24 + 13 + 5, closed by KU-RO 87. Then come *303 2 JE, NI 2 E, VIN 6[. HT 27a has TI-NI-TA · *307, a damaged count list, KU-RO 355? (335 in the index), *303 9 JEB, NI 10 B, VIN 7. On HT 100 and 94a SA-RA₂ occurs between a count and the goods. Only on 94a is even the proposed wine label missing.

[HT 99a, GORILA I 162–163](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=198), HM 1334, starts directly with **A-DU · SA-RA₂ / *303 4[ / NI 4[ / VIN 1 H / A578 [** in the working segmentation. Slashes indicate fields. The tabulation gives damaged fours. Compare a six with possible continuation or four with a fraction for the first field, and five or five with an angle for the second. The [independent first examination](../../063/physical/ht99/FIRST.md) saw only two certain units in the first position. The lower bounds used below require the tabulation. They do not follow from the photograph alone.

* **Allocation**. A-DU account, SA-RA₂ provision section, product and quantity pairs. “Under A-DU, set aside the SA-RA₂ provisions. Four plus a fraction of the first product, four NI, one and H of wine. Enter the marked grain too.” The first two numbers are the conditional forecast below. This supplies recipients, an intended issue, a common schedule and identical units. No beneficiaries are identified on this face. The A578 amount is lost.
* **Inventory**. A-DU account, SA-RA₂ stock category, product and quantity pairs. “For A-DU record the SA-RA₂ stock of *303 and NI, one and H of wine and the marked grain.” This supplies holding status and allows the larger editorial counts. No fixed ratio is predicted. The same order also fits inward dues. A signed receipt, dated transfer or linked change in stock would distinguish actions.

## Derivation and score

In order 27a, 89, 100, 94a write the triplets as (9¾+B,10+B,7), (2¾,y,w), (5¼,2+2D,2½), (5,3+H,q). Use w ≥ 6, y = 2¼ or 2½, J = ½, E = ¼ and positive proper H. Later goods remain outside. Mix two common nonnegative baskets freely. Add an identical nonnegative vector to any selected subset. [All 16 subsets](addition/summary.json) fail at both q = 2 and 4 under B = ⅕ and D = ⅙, for each y. This excludes the joint model at these values. It cannot identify the sign missing before the disputed numeral. [Code](addition.py) projects supplement amounts onto their slope products, bounds each by its corresponding row in both slope directions and reconstructs original quantities and extreme rays. A zero slope allows zero extra of that product. The search includes vertical planes. Compare the [earlier signed test](TAIL.md).

For the selected extra on just the two *307 accounts, the difference of those rows and HT 100 have independent XY projections. Thus the base plane is W = aX − tY. It satisfies

    5¼ a − (2+2D)t = 2½
    (7+B)a − (10+B−y)t = 7−w
    q = 5a − (3+H)t

At nominal B,D the ceiling for q is strictly 2374/1197 or 1112/567 respectively. With B fixed, reaching 2 requires D above 71/376 or 81/376. At the nominal values even an arbitrary common extra requires at least 9733/2394 or 653/162 units of wine per marked register. [Limits and constructions](fifth/originals.json).

Allow 0 < B,D < ¼. [Exact tests](fifth.py) give a,t positive and require H < 5/49 or 3/49 respectively if q ≥ 2. HT 99a has no *307. Transferring the plane gives aX − tY = 1+H. At Y ≥ 4 the first reading requires X > 77/18, at Y ≥ 5 it requires X > 1351/270. The second reading gives even higher bounds. X ≥ 6 fails for Y ≤ 5½ and q ≥ 2. The weaker original upper bound 5¼ was extended to 5½ to cover the angular alternative. Hence among the stated options only the fractional four with plain NI four survives.

At Y = 4, q ≥ 2 implies a ≥ (2+(3+H)t)/5. HT 100 gives a < 10(1+t)/21, hence t < 8/(13+21H) and a > t. Substituting into X = (1+H+4t)/a gives X < (45+34H+21H²)/(10+10H) < 4½. The upper expression increases with t before substitution over this H range. Thus **5/18 < X − 4 < ½**. The [nonlinear checks](tails.py) eliminate B using a > t and the existence of an arbitrarily small positive B allowing w ≥ 6. They reconstruct B, D, H and the full five rows for each positive result. Wider-D examples establish existence only.

**No secure matching mark.** [Inventory](tails/census.tsv) and [examples](tails/examples.json). At F = ⅛, EF fits with y = 2¼ and q = 2. DD fails even allowing its shared D to vary below ¼. A hypothetical third also works. The only qualifying EF in the broad hand-2 comparison is on HT 8b. Montecchi 2019 classifies HT 8 as 2bis. The narrower comparison supplies E alone, too small. See [the HT 8 alternatives](../../049/further/REPORT.md). The fit does not justify restoring EF. An independent value of H at least 5/49, secure NI five with the proposed first-field options, or a complete first-field J after four would defeat this narrow reading. Allowing NI 4¼, raising the D ceiling, changing units or disconnecting q can reopen alternatives. Next measure the space under [the frozen protocol](../../063/physical/ht99/FIT.md) and check the [reverse independently](REVERSE.md).
