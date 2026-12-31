# HT 123b • Independent signed-sum audit

**Yes on the eight stated amounts and the exact targets 20 and 5.** The entire solution set consists of two signed assignments and an open line segment A = L₂ + ⅛, with 0 < L₂ < ⅛. This is conditional on a disputed reading of 10, an unextended 5, and an exhaustive two-account partition. There is no secure independent reading of positive and negative entries on the tablet.

## Exact calculation

Let P = 1 + J + E = 7/4, Q = J + L₂ = 1/2 + L₂, and R = E + F = 3/8. Put G = P − Q + A − R = 7/8 + A − L₂.

| Assignment | KU-RO | KI-RO |
|---|---|---|
| 1 | 11 + 10 − G | 4 + 1 |
| 2 | 11 + 10 − 1 | 4 + G |

Both express **G = 1**. They exchange a single unit with a signed bundle worth one. There is one algebraic constraint.

For completeness, multiply by eight. All terms except 8A and 8L₂ are now integers. Since 0 < 8L₂ < 1, putting the two unknowns in separate accounts cannot produce two integer targets. For each of 4⁸ = 65,536 assignments, the script checks the integer-only account exactly. In the other account write l = 8L₂, a = 8A. The required equation is a = q ± l for an integer q. Intersect 0 < l < 1 with 0 < q ± l < 4 using integer endpoints. This covers all real values in the stated open intervals. Exactly the two assignments above survive. Positive-only accounting fails because the unsigned sum exceeds 25.

Run `python -I -B solve.py` here and compare stdout with [results.json](results.json). Further rows vary the second target by eighths to demonstrate sensitivity. They do not estimate the probability or legibility of any continuation. I had the proposed result before running the enumeration.

## Edition and scope

- [GORILA I pp.212–213](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=248) presents the eight amounts in its tabular transcription, including 10 beside *188-DU on b.3. In the normalized line a single dot stands at this point. The face is written over erased text. The apparatus also flags further erasure in the area of the tens and KI on .6. The tabular reading ends 20 and 5[, with a loss at the start of .7, followed by empty surface. A continuation is possible. A central hole interrupts .4 after KA-NA and before ]SI-DU. The eight entries are not demonstrably exhaustive.
- [GORILA V p.74](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=127) puts divider marks in the tabular correction column at b.3 and b.4. It gives no revised terminal figure for b.6. The terse b.3 correction is important. [Schrijver 2014, §2.3.3, HT 123b](https://www.academia.edu/38399897/Fractions_and_food_rations_in_Linear_A) explicitly reads this as **replacing** the first edition's 10 with a divider. He also compares the mark with the tens at b.6. The facsimile shows a round point in .3 and two more points in .6. The scan does not independently settle the numerical function of every point. [Montecchi 2019 p.146](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=157) still gives a visible sum containing 27 whole units plus fractions. Retain both branches.
- The sign before P is also disputed. [GORILA V p.174](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=227) indexes AB17 at b.1, whereas [Younger’s HT transcription](https://web.archive.org/web/20240109172638/http://people.ku.edu/~jyounger/LinearA/HTtexts.html) uses *312. GORILA V pp.316, 318–319 and 321 index A at b.5, JE at b.1, EF at b.5 and JL₂ at b.4. These groupings do not establish whether the *188, *308, *188-DU and other entries use comparable quantities or belong to the same account. Montecchi leaves the commodity scope open.
- Younger already entertains the organizing idea 11 − 1 and 10 for the large amounts. His alternative layout omits A and handles smaller amounts differently. It is not an independent reading of either exact signed partition. No written minus signs or explicit row-level KU-RO versus KI-RO assignment license the chosen arithmetic.

## Two concrete ways to lose the inference

On Schrijver’s **divider** reading, remove 10. All remaining amounts together equal 18⅝ + A + L₂ < 19¼. They cannot reach even 20 without a new amount, much less a disjoint further 5. If they instead all contribute positively to KU-RO, the amount needed in the .4 gap is 11/8 − A − L₂. Schrijver conjectures 1E there and H in the final gap, connecting the summaries to the other face. This gives A + L₂ = 1/8, met by his 1/12 and 1/24. It is incompatible with A − L₂ = 1/8 for positive L₂. None of these restorations is observed.

Even **retaining 10**, a hypothetical KI-RO 5[J] allows 11 − 1 + 10 = 20 and P + 4 − Q − A + R = 5½ whenever A + L₂ = 1/8. This J is a sensitivity test, distinct from Schrijver’s proposed H. The conditional bare-five relation cannot determine the sign values or the lost ending.

## Continuation and omission controls

A second exhaustive check treats each amount as positive or negative in either account or omitted, giving 5⁸ = 390,625 assignments. For each account the image of the unknowns is an open interval, or an exact integer in eighths if neither variable occurs. A variable cannot appear in both accounts, so membership of the two targets in their respective ranges is necessary and sufficient, including isolated solutions. Run `python -I -B continuation.py` and compare [continuation.json](continuation.json).

| KI-RO amount | Full assignments | Fewest negative entries | Additional assignments omitting ≥1 amount | Fewest negative entries with omissions |
|---|---:|---:|---:|---:|
| 5 | 2 | 2 | 8 | 1 |
| 5 + 1/7 | 4 | 3 | 5 | 1 |
| 5 + 1/9 | 2 | 3 | 4 | 1 |
| 5 + 1/3 | 2 | 3 | 4 | 1 |

These are counts of signed partitions with some feasible real assignment, not counts of distinct fractions. For each nonzero continuation h tested, two full assignments have KU-RO = 11 − 1 + 10 and KI-RO = P + 4 − Q ± (A − R). They require A − L₂ = 1/8 + h or A + L₂ = 5/8 − h, within the stated open bounds. For h = 1/7, two more assignments put ±(A − R) in KU-RO. Both require A = 3/8 and L₂ = 3/28, where the two lines already intersect. The coincidence A = EF may conflict with separate assumptions about economy of notation.

A single omission changes even the bare-five result. Set aside the disputed ZA or *312 amount P. Then KU-RO = 11 − 1 + 10 and KI-RO = 4 + Q + A + R = 4⅞ + A + L₂. This equals five when A + L₂ = 1/8, for example at Schrijver’s values. This exclusion was noticed after the search. It is a competing scope assumption, with no independent demonstration that this item belonged to another account.
