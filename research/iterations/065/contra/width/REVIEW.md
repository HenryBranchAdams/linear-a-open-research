# How much writing could be concealed after KI-RO?

1 January 2027. Independent of the lead's placement estimates.
Same published tablet, no new autopsy. The search found **no
recoverable number**. A compact numeral could have disappeared.
The chief constraint is height where the worn field tapers down
toward a diagonal fracture.

## Observed bounds

[GORILA I 148–149, HT 93b](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=184)
shows ]1̣65 H KI-RO at the top, ]vacat on .2 and vacat below.
On the photograph the upper left is a pale, irregular surface with
a darker patch near the lower tip and a break from left down toward
the center. The photo still shows material in this region. The
drawing stipples the upper-left area. Neither representation licenses
a blank rectangular opening extending across the whole of line 2.
The present test generously permits total loss of every stroke in
this damaged region, down to the break. No open cavity large enough
for a complete numeral was demonstrated. A no-entry history is
compatible with both representations.

The [SigLA drawing](https://sigla.phis.me/document/HT%2093b/index-word.html)
by E. Salgarella and S. Castellan, CC BY-NC-SA 4.0, reproduces the
same basic stippled boundary and the two end signs. It has no new
numeric information below them. It links to the same GORILA volume.
No drawing or scan is copied here. Montecchi 2019 pp. 116–117
discusses a lost amount at .2. Uchitel 2016 p. 20 supplies KU-RO
before the number and gives an empty bracket after KI-RO. Their
proposals cannot certify missing strokes.

* The plate has a printed tablet width of 61 mm. In the upper
  photograph crop the terminal RO extends to about x=925 and the
  intact edge is near 975 at this level. The corresponding drawing
  has RO extending to about x=984 and the edge near 1020. Even
  granting the whole 50-pixel strip on the photograph gives only
  about 3.4 mm. A narrow stroke or mark could fit geometrically.
  The two digit-plus-tail readings below do not fit there at normal
  scale. There is no observed right-edge loss of comparable extent.
* Horizontal width alone favors overfitting. At photo y=400,
  480, 520, 550 and 610 the manually traced horizontal envelopes
  have widths about 21.4, 16.9, 10.9, 5.6 and 2.1 mm. The left and
  right bounds both move. At drawing y=400, 490, 540 and 600
  the widths are 21.8, 18.6, 13.8 and 4.2 mm. These are separate
  registrations. Align by the five units in .1 and tablet width,
  not common crop coordinates.
* The scale comes from the approximate width of each plate image.
  Box bounds, coordinates and line tops are hand measurements at
  long-edge raster size 4200, not measurements on the original
  tablet. The underlying PDF page image has only 1232 by 1618
  pixels. Three decimal places in output are for exact computational
  replay, not epigraphic precision. Varying a contour by 1 mm or
  shifting a baseline can change the result.

## Calibration

See origins.tsv, templates.tsv and margins.tsv. Crop origins in
pixels from the upper left of the PDF page. Use
`pdftoppm -scale-to 4200 -gray -singlefile -f PAGE -l PAGE`
with the listed offsets and a crop extending 1190 pixels rightward
and 1750 downwards where available. Widths are scaled by the printed
object width divided by the estimated horizontal span. HT 93a and
93b use separate scale estimates. Same-hand calibration comes from
HT 93a.2–9, HT 93b.1, HT 102.2–4 and HT 104.2–5
(I pp. 146, 148, 168, 170). The character forms on 93b are scarce.
There is no same-hand 3 J F or 4 K.

* The five sampled instances of three unit strokes, including
  tens-plus-units, span approximately 2.2–3.9 mm. The central
  undamaged model is the three after the second 30 on HT 102.3,
  2.6 by 8.3 mm. The four strokes on HT 93a.9 span about 5.5 by
  9.2 mm. Two upper units over one or two lower units are attested.
* [I pp. 98–99](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=134)
  has **HT 51b.2 ]ZU-DU J F**, J above F, the one example for A735
  in [V pp. 319, 321](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=372).
  It spans about 6.0 by 13.7 mm. This is the direct precedent for
  a tall stack. A second test uses the 5.3 by 11.7 mm local JE
  stack on HT 93a.4. A side-by-side J then F uses simplified local
  single-sign spans on HT 93a.6,9. This order is a sensitivity
  case based on local juxtaposition J H, not an attested J F layout
  on that tablet. V assigns the HT 93a.3 tail J H to A736.
* HT 96b.3, I pp. 156–157, shows 2 K with a K about 5.4 by 5.0 mm.
  Compare HT 32.2, I pp. 60–61, where 1 K has a narrower K.
  The series of horizontal starts in margins.tsv spans 1.84–4.01
  mm in from the estimated edge, median 2.65. Rounded and damaged
  examples are included to widen the plausible envelope.
* Model arms are trial strokes within these boxes. Use 1.5 mm
  inter-group spacing and sensitivities of 0.75 and 2.5 mm.
  The HT 93a.4 space from the rightmost six-unit stroke to the JE
  group is about 1.6 mm. The .3 J beside the bottom row of the 5
  overlaps the total unit-group box horizontally. Interlocking
  groups or a fraction tucked beside lower units can therefore
  evade simple box exclusions.
* Anchors are the earliest top unit stroke of 93b.1 and the left
  writing edge near the projected line. Transfer **all** vertical
  pitches from successive left starts on the front. These differ
  by 140–202 raster pixels at face-a scale. At median pitch 183.5
  the predicted .2 tops are y=380 on the photo and y=433 on the
  drawing. The fourth registration in placements.tsv moves the
  top lower by about 40 face-a pixels, testing a later start. The
  line endings do not force a single baseline.

## Results

At each pitch allow every origin in the margin interval. The
eight front pitches are stress tests, not independent observations
or probabilities. This table requires **one common offset in mm**
to work on both the drawing and photo. Vertically centered signs, full scale, 1.5 mm group
gap unless otherwise shown. The two point estimates for unresolved
fractions below refer to the two trial charts in ../SCALES.md.

| Candidate | Width × height, mm | Pitches fitting stroke centers | Pitches fitting whole sign boxes | Pitches fitting strokes at 80% |
|---|---|---:|---:|---:|
| 3 units | 2.6 × 8.3 | 4/8 | 4/8 | 8/8 |
| 4 units | 5.5 × 9.2 | 4/8 | 4/8 | 8/8 |
| 5 units | 4.8 × 9.0 | 4/8 | 4/8 | 8/8 |
| 3 J | 7.8 × 8.3 | 4/8 | 4/8 | 8/8 |
| 3 J F, HT 51b stack | 10.1 × 13.7 | 1/8 | 0/8 | 4/8 |
| 3 J F, JE-sized stack | 9.4 × 11.7 | 2/8 | 2/8 | 6/8 |
| 3 J F, juxtaposed | 13.3 × 8.3 | 4/8 | 2/8 | 8/8 |
| 4 K, HT 96b K | 12.5 × 9.2 | 4/8 | 2/8 | 8/8 |
| 7 J F, tall stack | 15.5 × 13.7 | 0/8 | 0/8 | 2/8 |
| 13 J F, tall stack | 12.6 × 13.7 | 0/8 | 0/8 | 4/8 |

The 7 and the extra ten are explicit synthetic stresses, with a
four-over-three grouping spanning 8 by 9 mm and an extra 1 by 1 mm
ten. Their failure cannot exclude compact alternatives. A generic
extra 6 by 10 mm item sign preceding either 3JF or 4K also fails
all eight pitches at full size. A 3JF under the primary chart
would denote 3⅝. A 4K under the alternative chart would denote 4⅛
**if K = ⅛**. No numerical values were used in template fitting.

At full scale the only successful common registration for the tall
stack uses pitch 140 and offset 2.97–3.99 mm. At pitch 150 the
lower bound already exceeds the upper. Switching the 3 to the taller
three from HT 93a.7 loses even the first fit. The 4K strokes share
a placement on pitches 140, 150, 172 and 174. At 174 the start
must be 3.59–4.01 mm in. On the *median* pitch neither candidate
survives both registries at full scale. The 4K candidate fits the
photo but the drawing demands a start at least 4.60 mm in,
just outside the sampled range. Shifting the drawing boundary by
1 mm can reverse that verdict. Compression, another alignment or
loss across the fracture all weaken objections. Wrapping a residual
part onto .3 would require overcoming the edition's vacat there.

The observed alignments also vary. HT 93a.4 starts the tall JE
near the tops of the units, while .3 places J beside a bottom row.
A supplementary check in alignment.tsv uses common tops (0),
centers (1/2) and bottoms (1) for every sign. The full-height 3JF
fits 3, 1 and 0 of the eight pitches respectively. The shorter
stack fits 4, 2 and 0. Juxtaposed 3 J F and 4 K both retain four
placements in all alignments. The generic item plus 4 K gains one
fit at common tops. This change rules out using the low
centered score as a preference between the two valuations.

## Direct trace challenge

The five upright units of ]165 in the same printed image are the
calibration. `trace.py` compares a 30-pixel segment in six 5-pixel
bands to offset flanks at ±11 pixels. Permit a tilt up to two
pixels per band. Set the darkness and contrast criteria at the
weakest known stroke after trimming one bad band. Apply the same
criteria to the observed field, an intact blank area below and the
calibration area. The weaker screen halves required contrast and
moves the gray limit halfway to 200. Results in tracks.tsv.

| Region | Full criteria | Weaker criteria |
|---|---:|---:|
| Five known units | 6 tracks | 6 tracks |
| Left wear polygon | 0 | 2 |
| Blank control | 0 | 0 |

The sixth positive at x≈687, y≈303 belongs to the adjacent H.
A detector can confuse a numeral and part of another sign. The two
weaker marks at x≈160, y≈330 and x≈141, y≈444 lie near the left
edge, not in a plausible three-stroke group. No three appear under
either search in the worn zone. The screen cannot rule out erasure,
surviving shorter strokes, oblique forms or strokes crossing a break.

## Decision and replay

No independent numeral is established. The photograph favors testing
a compact layout near the upper-left edge of .2 before positing
additional item signs. Neither the width nor the strength of apparent
marks warrants a restoration. An independent raking-light series or
surface model should test near the early .2 origin first. Projecting
the common tall-stack solution gives photo x≈178–193 at its left
start, y≈340 at its top, tail onset about 60 pixels farther right.
An intact uninscribed surface under a required stroke would challenge
that placement. Positively identifying two closely spaced tiers of
units and a separate T-shaped or stacked trace would distinguish
the rivals. Pits and isolated edge marks are insufficient.

Run from the repository root with Z3 available.

    python3 -B research/iterations/065/contra/width/check.py

Pass a path to the public GORILA I PDF as an optional final argument
to repeat the pixel search with the same Poppler version. No source
PDF is needed to verify recorded measurements and geometry. Each
candidate stroke is piecewise linear. The extrema of allowed start
positions occur at a stroke endpoint or crossing of a polygon knot.
Explicit rational interpolation in width.py supplies bounds.
Sixteen SMT-LIB queries independently check intersection of those
bounds with the start range in four registrations of both primary
readings. Ten are empty and give 20 deletion witnesses. This checks
the geometry conditioned on manual estimates, not the estimates.
See placements.tsv for individual profiles and sensitivity and
pitches.tsv for the common-offset criterion.
