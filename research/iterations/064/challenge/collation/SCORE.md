# HT 125a photographic review

1 January 2027 UTC. [Design](PLAN.md) 9d30a9b, [initial marks](MARKS.md)
676530c, then [photo identifications](CALLS.md) f1120c1. One examiner,
one photograph. Independent of the other modeler's conclusions,
dependent on the same surface as the drawings. I saw the copies
only after freezing those first calls. The [diagnostic segments](probes.tsv)
were selected and first measured before comparison, but committed at
93a567c after the copies were opened. Count them as exploratory.

## What changed?

**There is a short upright on the photograph of HT 125a.3, after
1 J, which the drawing does not reproduce.** Its apparent lower end
is adjacent to a diagonal string of shadows. It could be damage,
an erased element, a photographic effect or part of a written mark.
No numerical value or specific sign is established. The separate
short trace at the right break in **.2** is in the drawing and in
the corrected apparatus. They are not interchangeable.

Godart and Olivier, [GORILA I pp. 214–215](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=250),
and [V p. 74](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=127).
The original gives width 44, surviving height [54] and thickness
7 mm. V adds a trace on the right of a.2, and independently corrects
b.4. Conventional labels here distinguish sign identity from the
provisional values of goods and fractions.

| Level | What the photograph recovered | Misses and uncertainty against the edition |
|---|---|---|
| .1 | Vestiges near the apex | I did not identify the uncertain RA₂-like pair in the normalized copy. The lower-left small hook lies near a damaged field. |
| .2 | First oil family, one, hooked tail, second oil family, apparent upright at the right | The first compound is OLE+KI (A618). I had no secure subtype. The tail reads D, against my E. The next item OLE+U (A610) incorporates a cross. My one at x192 belongs in this region. It would be a spurious separate amount. A short mark even farther right remains uncertain. |
| .3 | OLE+MI (A622), one, J | These three agree. The ink drawing shows no further deliberate entry before the broken edge. The extra upright in the photo needs another view. |
| .4 | SA-RA₂, two units, another oil-family item, one unit | The central sign is GRA. My initial identification as the simple arrow \*304 missed the damaged transverse cap and bowl. The final modifier is incomplete. I cannot choose between the MI-like and KI-like suggestions in the apparatus. |

Descriptive strict score after comparison. Give one slot per sign,
compound or quantity component with a named conventional identity in
the copy, counting neither the qualified apex restoration nor the
last incompletely specified compound. Keep counts separate from
adjacent fractions and take low-confidence first choices as genuine
risks. The rows score **1/4** (first 1), **3/3** (A622, 1, J) and
**4/5** (SA, RA₂, 2, 1). Total **8/12**, plus one extra apparent
amount on .2. On the strict score a correct family with a missed
modifier counts as a miss. This small, correlated sample measures
agreement with editors. It has no population interpretation. The
frozen calls have greater evidential value than a scoring rule
written after seeing the edition.

## Where the extra strokes lie

[Landmarks](landmarks.tsv) use the photograph crop in MARKS.md
and the native drawing crop x = 210, y = 844, width 330, height
360 on PDF p. 250. Fit a similarity transformation to all 33
paired marks after opening the drawing. Exclude the disputed points
themselves from the fit. With each glyph or closely associated
group omitted at a time the held-out RMS is 2.70 drawing pixels,
maximum 5.04. The translation and affine comparisons give 5.27
and 2.71 RMS. A static transform cannot account for all local
redrawing. It is adequate to distinguish two different lines.

| Photograph (x,y) | Drawing position | Observation |
|---|---|---|
| (215,190) near right break | (190.3,132.6) | A short dark point projects on the little separate trace in .2. It meets the dark fracture. I cannot separate its top from damage. |
| (194,230) to (192,249) | (167.0,172.3) to (164.1,191.5) | The .3 upright falls in an unmarked interval well beyond the J foot ending near (143,182). The projection stays in that interval under both alternate calibrations. |
| (232,284) | (203.1,229.0) | Near the left ray of the final oil sign on .4. This supports the two-unit choice over taking a third short unit. An independent vertical would need to be separated from the nearby diagonal. |
| (262,318) | (232.1,265.0) | Near a small angular trace among the final item's damaged lower components. Insufficient to decide the modifier. |

### Why darkness is insufficient

Sample the lines in [the ledger](probes.tsv) at about one point
per pixel. Compute mean grey value at equal perpendicular offsets
to either side minus that at the point. Positive values detect a
dark centre. Baseline uses 5 pixels to each side after smoothing at
0.93 pixel. Check 3 and 5 pixels at smoothing scales 0.7, 0.93 and
1.4, without moving the hand picks. Intensities are on the 0–255
scale. The 20 .3 upright samples all have positive central contrast
in the baseline, median **50.3**. The accepted .2 first unit gives
42.9, .3 unit 107.0, and modern inventory digit 81.3. The small
edge upright of .2 gives 89.0 despite failing as a separate amount.
Thus both an unassigned mark and a modern digit exceed a known
incision under this measure. A metric for visible darkness does
not measure age, intentionality or sign class. The samples overlap
and were picked on this image.

I found no second independently lit photograph of this exact face.
The [INSCRIBE list](https://www.inscribercproject.com/Linear_A.php)
includes HT 29, 114 and 118, with no HT 125 entry in that list.
The frozen 802-record SigLA index likewise lacks HT 125a. Copies of
the first edition would not constitute new light directions. The
next test needs oblique light across .3 in two directions or a
profile distinguishing continuous grooves from surface damage.
Inspect especially the relation of the upright to the faint
diagonal extending to about (204,262).

## Reproduction

Run `python3 -B research/iterations/064/challenge/collation/check.py`.
The [results](results.json) give all contrast summaries, scale
sensitivities and projections from [measurements](profiles.json).
[Optional extraction](extract_probes.py) requires a private copy of
the GORILA I PDF and a new output path, plus NumPy, SciPy, Pillow
and pdfimages. The frozen source and page hashes are checked before
sampling. No source image is committed.
