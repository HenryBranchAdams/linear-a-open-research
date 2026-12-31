# HT 123a · What the break actually permits

**Keep both E alone and E followed by a possible J. Keep the second KI-RO amount open.** A second unit can fit below the first in the edition's drawing. The damaged surface does not show two secure units. The assumption that the figure is below three needs its own sensitivity check.

## A correction to the inherited record

HT 123a, also indexed as HT 123+124a, is the joined object HM 1367 + 1371, face a. In [GORILA I, pp. 210–211](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=246), compare the photograph and drawing with the line-by-line copy and both tables. At the right end of a.3 the normalized copy has a qualified E. At the left start of a.4 it has a qualified J. The two tabular versions display the J-like shape above the E-like shape. They cannot settle the written order.

The [earlier review](../../055/formal/sources/HT123.md) described the corresponding corrections as punctuation. **[GORILA V, p. 74](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=127) also corrects the fraction sequence.** The [key on pp. 69–70](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=122) identifies the right column as the tabular copy. Its entry for HT 123a.3–4 applies to both tables. The upper shape has a top bar and sloping leg, E. The lower shape ends in a bottom bar, J. Both have qualification dots. This restores the order of the normalized copy. The correction is editorial evidence for **E? then J?**. It supplies no new view of the clay.

That distinction matters for a theory sensitive to sign order. Under simple addition E + J and J + E give the same amount. The revision leaves C055's additive calculations intact. Keeping E alone versus E followed by J addresses one uncertainty conditional on accepting E. An unreadable first fraction or an entirely uncertain tail remains outside that binary test.

## What survives on the plate

The [criteria](CRITERIA.md) were written before this pass. The outcomes of C055 were already known. All dimensions below concern the printed facsimile. The companion photograph on p. 210 was examined separately. The drawing offers the legible contours. The screened photograph shows the severe disruption across a.4 and the loss underneath the candidate unit. It cannot establish stroke sequence, depth or the relation of all traces to the palimpsest.

**At the left edge of a.4.** A short, interrupted upright and a lower foot precede KI. Their relative positions are compatible with a small J. At a threshold of 165 the isolated lower ink spans x = 490–497. The control J shapes in a.3 after 31 and a.5 before E span 676–694 and 674–695. Only the possible foot survives as a short lower mark. Its width is 8 pixels against 19 and 22 for the complete control shapes. This compares a fragment with complete signs, so width cannot classify it. The apparatus records erasure at the beginning of a.4. The photograph fails to isolate a continuous comparable J. The [SigLA derivative, positions 14–20](https://lineara.eu/documents/HT-123a/) lists J with the olives and E with the following entry, then KI signs. It omits a separate line-start J. Its [tracing](https://lineara.eu/img/tracings/HT-123a-1440w-a9f7a7864d.png) still shows interrupted marks there. An index omission cannot establish that nothing was written.

**After the second KI-RO on a.4.** The facsimile has a near-vertical stroke and a partial corner amid stippling and hatching. The reading alternatives come from distinct levels of evidence.

| Reading | Basis |
|---|---|
| X? or 1? + A? | GORILA I p. 211, line and apparatus. A surviving part of a sign can have more than one completion. |
| 2? + X? | Montecchi 2019, [pp. 146–148, fig. 17](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=158), as recorded in the prior source audit. The examiner reports direct inspection. That book was not remeasured here. |
| 2 + A, 1 + J + A, 1 + E + A | R. and E. Cash, [pp. 3–4 and fig. 3](https://www.researchgate.net/figure/zoom-sur-la-lecture-de-GoriLa-des-lignes-4-et-5-de-Ht-123a_fig2_291276250), checked against their [full text](https://www.researchgate.net/publication/291276250_The_HT_123_tablet_Accounting_in_Linear_A_Purpose_of_the_tablet_consequences_on_the_values_of_fractions_and_the_meaning_of_the_term_67-02). They explicitly allow the line-start J to be absent. |
| 3 + X | A mathematical fit discussed by Cash and Cash, p. 16, table 7. The authors note the difficulty of placing three strokes beside X. This is a stress test, not an observed numeral. |

### Can a second unit fit?

In the 1,232 × 1,618 image on PDF page 246, use zero-based coordinates in the lower drawing. The right edge of RO is near x = 547. The upper left stroke of SA begins near x = 604. This leaves a working horizontal interval of 56 pixels. The putative upper unit at x = 572–574 runs down from about y = 1070 toward the lost area. The nearby corner spans x = 593–601. The six unit strokes to the right of OLIV on the same line form two tiers beginning near y = 1070 and 1097–1101, with 11–12 pixels between upper centers.

- A lower stroke near x = 573 and y = 1100 would occupy the damaged area with no extra horizontal cost. That makes a stacked pair possible. It does not distinguish one unit from two.
- On a.2 the unit occupies x = 702–705 and X occupies 710–734. Translating this bounding pattern left 131 pixels places the upper unit at 571–574 and X at 579–603. The latter overlaps the corner's horizontal interval. This is a width check only. No stroke-by-stroke alignment has been assumed.
- A third stroke in a second column centered near x = 561, one typical pitch to the left, would still lie between RO and the proposed unit. The drawing shows disturbed surface there and gives no secure trace of this extra upright. Horizontal room alone cannot exclude three. The same geometry also accommodates fewer strokes. The surviving corner could instead be part of a different sign.

[measure.py](measure.py) reports the contributing ink boxes for thresholds 140, 165 and 190 on the pinned scan. The anchors move by at most two pixels in the relevant horizontal comparisons. Marginal contacts such as x = 603 versus 604 should carry little weight. The windows were selected by inspecting the facsimile and stop before interfering ink. Neither these coordinates nor reproductions of the same drawing are independent finds.

Run `python3 -B research/iterations/056/evidence/measure.py /path/to/GORILA-Vol1.pdf` with Poppler installed. The script checks the [C055 digest](../../055/formal/sources/HT123.md) before extracting temporary working data. A useful next observation would be a close view under different lighting of the putative upright at the left edge and of the clay immediately below the a.4 numeral. The [quota tests](QUOTAS.md) show why the latter would matter.
