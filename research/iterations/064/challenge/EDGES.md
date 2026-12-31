# KH 22 → KH 41 · a first physical lead for the lost amount

31 December 2026 UTC. **Candidate for direct examination. No join or
amount accepted.** The edge screen first selected KH 41 among possible
right-hand companions to KH 22. When opened, its first line had
**]3?** at approximately the required height. On its second line,
however, **]KA?-TA-RE[** would closely follow the plain \*303 of KH 22.
The apparent coincidence of a number with the opening has a cost on
the next line. The physical registration, lost intervening area,
status of the numeral and order of entries are all in question.

If at least three whole units were actually written against A626 on
KH 22.1, the [twofold bound](UNITS.md) shared with SU 3 A626 K L₂ on
KH 11.2 would fail. Even 3 is 30/7 times the 7/10 upper limit using
H = 3/20. The smaller 5/48 alternative is still more restrictive.
An unrelated quantity, a different account, a correction or noncontact
would leave that test without a score. No number has been supplied to
KH 22 and no count on KH 7a has been selected.

* [What is written on the pieces](CONTACTS.md) includes the unmasked
  candidates, corrections, object aliases, hands and source pages.
* [Independent challenges](CONTROL.md) include the known joins,
  hole positions, accidental fits and a failed continuation on a rival.
* [Coordinate conversion](REGISTRATION.md) uses surviving strokes to
  put photographic shifts into the drawing frame.
* [Text comparison](../syntax/PLAN.md) and [surface review](../surface/PLAN.md)
  belong to separate investigators. The same plate remains one source.

## Selection

[First plan](EDGE_PLAN.md), [measurement design](CONTACT.md) and
[shortlist](SHORTLIST.md) were recorded at 628d304, 8354df8 and
1686ee6 before the motivated inspection of the winning text. Earlier
exposure to many documents makes this a retrospective compatibility
search. The shape calculation used no transcription or target amount.
The source identifiers, derived geometry and criteria are preserved.

The 105 digital drawings cover 101 grouped objects including KH 22.
The initial triage used Katre Street 1973, thickness 7–9 mm, and hand
1 KH, tentative 1 KH or unassigned. The entire inventory is retained.
Estimate an outer boundary at 1 mm steps on each drawing, starting
0.5 mm down and ending at 39 mm or the bottom of the image. In a strip
of half-height 0.85 mm use the leftmost ink for a candidate and the
rightmost for KH 22. SigLA pixel masks require alpha ≥128 and red <180.
Convert the rectangular ink box to the catalogue width and height.
An aspect ratio differing by over 10% is flagged. Estimated millimetres
in this study are calibrated image distances, without any presumption
of submillimetre archaeological accuracy.

The longest connected projection of at least 5 mm in the top 2 mm is a
possible preserved top. At an outer sample, a connected extent of at
least 3 mm contributes to a possible intact side. Six successive such
samples demote that side. Stippling, worn surfaces and internal marks
can confound either classifier. Inspect the original plates. In
[edges.tsv](edges.tsv), “open” and “long” describe these automatic
rules, and the filters in “flags” apply simultaneously.

Align tops and permit a single lateral translation. At a short top
allow 0 through 9 mm downward shifts and keep at least eight samples
from y = 2.5 to 16.5 mm. Trim the first and last overlapping samples.
The main horizontal loss is the root mean square (RMS) of the differences
of opposing x coordinates about their mean. Hence the shift is
estimated from the full shared interval, with first and second band
errors evaluated at that shift. The supplementary tests allow as few
as five samples, or shear the candidate by ±5° and ±10°. They are
sensitivity tests. A mirrored x profile is a slope control. Search
results are distances, never probabilities.

The seven initial long-top candidates in order were **41, 54, 36,
15, 53, 19, 60**. Among nine possible partials, 61 and 13 placed first.
Both require a shift down by 8 mm and reach the minimum eight upper-band
samples. KH 61 also has a revised first reading. A low score after
alignment is especially weak in this stratum.

## Test the edge in both directions

The [reverse plan](REVERSE_PLAN.md) at fd47c98 preceded measuring the
other side of each digital drawing. For KH 41, KH 22 is first among
the scorable right boundaries even when relaxing hand, thickness and
sector restrictions. There are nine eligible upper-left and nine
upper-right edges before overlap testing. Excluding same-object
comparisons gives 75 possible registrations, 59 meeting the overlap
criterion. The disputed pair is first for full RMS, first-band RMS
alone and predicting the rest at a shift estimated on the first band.
It also ranks first among 45 with at least 25 shared samples.

| KH 22 → 41 | Upper shift | Lower shift | All heights | Upper fit projected below |
|---|---:|---:|---:|---:|
| Digital facsimile | 43.912 | 43.500 | 0.681 RMS | 0.879 RMS |
| Printed photo | 45.436 | 45.402 | 0.415 RMS | 0.488 RMS |

The lower interval in [reverse.tsv](reverse.tsv) runs from 17.5 mm
down. In [photo_scores.tsv](photo_scores.tsv) the lower register is
20.5 to 33.5 mm. Each fit uses the coordinate frame of that image.
The table does not justify adding an extra 1.8 mm of space on the
drawing. See the [calibration](REGISTRATION.md).

## Photographs, broader rivals and limits

The [photo design](PHOTO_PLAN.md) at 6bd2f45 preceded measurement of
the leading alternatives. Use the largest connected component after
Gaussian smoothing at two native pixels and thresholding midway between
the median intensities of interior and background patches. The
baseline cutoffs for KH 22, 41, 54 are 209, 177, 188. Take the outer
edge in each 1 mm band. The measurement files supply the page and
JPEG hashes. The [extractor](extract_photos.py) gives crop coordinates
and the calibration rectangles.

At the top-aligned horizontal optimum the baseline photos give RMS
0.415 mm over 33 samples for KH 41, versus 1.444 over 25 for KH 54.
A shift avoiding any sampled overlap is 46.147 mm for KH 41. It has
mean projected gap 0.688 mm and maximum 2.164. Scaling isotropically
by width, height or scan pitch, or shifting the cutoffs by ±10,
keeps the same order. At +18 some background joins the foreground
on KH 22. The two RMS errors exceed 3 mm. Levelling its upper edge
by about −2° raises the KH 41 mismatch to about 0.6 mm. The rounded
upper edge on KH 41 does not fix that angle independently.

The [chord challenge](CHORD_PLAN.md) reduces the horizontal residual
by a factor √(1 + b²), where b is the mean endpoint slope Δx/Δy of
the two profiles. It also takes the RMS of shortest point-to-segment
distances in both directions. Each pair uses the same lateral
translation as before. The smallest shift preventing interpenetration
at the sampled heights is the maximum x difference. Columns prefixed
`free_` are at this overlap-free placement.

Across 508 oriented long-top contacts, one face and latest join state
per grouped object, KH 22 → 41 ranks first at 0.651 mm perpendicular
and 0.605 mm nearest RMS. None of 196 pairs differing in thickness by
at least 3 mm, 68 with different securely assigned hands or 291 with
opposite endpoint slopes does as well. Only a shorter pair, 77 → 99,
does better on nearest RMS **at the overlap-free placement**. With
at least 25 observations, 22 → 41 leads all 347 on these measures.
These fractions are descriptive. The comparisons share tablets, the
leading pair was already known, and a tablet might have no mate.

The apparent strength depends on slope. Removing straight-line trends
leaves a correlation of only 0.063 on these two drawings. Nineteen
other pairs match as closely by detrended RMS, two over at least
25 samples. In the photographs the correlation is 0.452. A local
irregularity is less secure than the agreement of slopes. The
[control study](CONTROL.md) shows that even a high correlation on a
substantial interval can fail farther down. KH 29 can beat KH 22 on a
restricted upper comparison with fitted shear. A match of the entire
three-dimensional fracture, including thickness, reverse and fabric,
could overturn the ordering or support common manufacture. It could
also confirm adjacency without proving the apparent three complete.

## Replay and rights

Run `python3 -B research/iterations/064/challenge/check_edges.py`.
Seven standard-library scripts check [the forward](edges.tsv) and
[reverse](reverse.tsv) lists, [strict matrix](matrix.tsv),
[photographs](photo_scores.tsv), [wider matrix](chord.tsv),
[known contact](known.tsv), [rivals](rivals.tsv),
[top variations](top_stress.tsv) and [coordinate transfer](registration.json).
The optional `extract_*.py` commands take private source paths and
a new output path as shown by `--help`. They require NumPy, SciPy
and Pillow. For photographs they call `pdfimages`. No image or full
source publication is included. The edition is Godart and Olivier's
[GORILA III](https://lineara.xyz/papers/GORILA-Vol3.pdf) and
[V](https://lineara.xyz/papers/GORILA-Vol5.pdf).

[SigLA](https://sigla.phis.me/) by Ester Salgarella and Simon Castellan
is the source of the digital drawings. The original URLs and SHA-256
digests are in [edge_measurements.json](edge_measurements.json).
All adapted measurements and derived tables using SigLA retain
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
Changes here comprise alias grouping, numerical edge extraction,
manual annotations and cross-comparisons. No endorsement is implied.
