# How much does a close edge tell us?

31 December 2026 UTC. [Challenge design](CHORD_PLAN.md) at 7663ad3,
then [continuation test](RIVALS_PLAN.md) at 5060160. These tests
follow the selection of KH 41. Every result here has a potential
failure on a known object, a rival, or an unused part of a contour.

## The three known Khania joins

1. **KH 79+89.** [GORILA III p. 94](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=119)
   shows KH 79 alone. [V p. 38](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=91)
   shows it with KH 89. In the two digital drawings, calculate the
   vertical shift of the shared lower edge at 28 positions from 2.5 to
   29.5 mm along x, setting x = 0 at each left extremity. The median
   is 38.915 mm (range 37.26–39.72). In a short portion away from
   overlapping signs, y = 16.5 to 26.5 mm of the old drawing, the
   redrawn seam within x = 33–37 lies 0.41–1.04 mm inside the old
   right contour, median 0.97 mm. See the same-piece control in
   [edge_measurements.json](edge_measurements.json). Ink on the outside
   of a stippled profile can differ from the centre of a seam.
2. **KH 68+71.** [III p. 88](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=113)
   photographs the tiny parts apart, together about 21 × 16 mm in the
   catalogue. At 150 dpi inspect pixels x = 325–574, y = 128–327 of
   the page image. From about y = 181 to 216 a light wedge separates
   the two facing areas. Their contours slant right together. At
   y ≈ 221 the boundary darkens. A shadow occupies the facing region
   and broadens near the lower left of the larger part. The independently
   traceable run is about 6 mm, short of the registered eight. There
   is no trustworthy measurement of the two surfaces throughout the
   lower half, and the physical top of the tablet is lost. **Unscored.**
3. **KH 20+48.** [III p. 52](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=77)
   shows the tablet assembled from multiple fragments. Reusing a
   shared internal line as both edges would build perfect agreement
   into the data. **Unscored.**

### Test the KH 79 printed photograph against the later seam

The least damaged available positive comparison is the same right
edge before and after joining. It checks whether an accepted seam can
be found in different photos. It does **not** estimate the sensitivity
for two independently damaged halves.

Use the two native JPEGs at 150 dpi. Fix horizontal alignment at the
leftmost point, then estimate the vertical shift separately from the
top and bottom curves at x = 2 through 29 mm, clear of the seam.
Their medians imply 21.25 and 19.98 mm respectively. The median
across both sets gives 20.49 mm. Use the standalone outer right
envelope on 26 one-millimetre levels starting at y = 2.5 mm. In the
joined image take the darkest column on the visible seam within the
fixed 34-pixel strip, averaging six rows per level. The strip location
was identified on the open plates. This is a localized control.
[Measurements](known_measurements.json) · [all nine settings](known.tsv).

| Diagnostic | KH 79 before and after | KH 22 with KH 41 |
|---|---:|---:|
| Height samples | 26 | 33 |
| Horizontal RMS after translation in mm | 0.163 | 0.415 |
| Perpendicular RMS in mm | 0.163 | 0.405 |
| Symmetric nearest distance RMS in mm | 0.159 | 0.380 |
| Correlation after subtracting two straight trends | 0.962 | 0.452 |

Before fitting any further x shift, the baseline KH 79 discrepancy
is 0.259 mm RMS. Using the upper or lower margin alone and shifting
both grayscale cutoffs by ±10 gives a translated RMS range of
0.158–0.589. The high cutoff adds material near the old right edge.
In those runs the correlation falls to 0.13–0.18. The reused edge
agrees closely at the baseline. A rigid threshold learned here could
mislead on a fresh photograph or a newly damaged second half.

## Holes and margins

The notes below the drawings record holes, often relative to a broken
edge. Distances below are mm. The inventory is a check of
[GORILA III pp. 22–100](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=47),
with printed pages in parentheses. Silence about a hole is not
physical absence. L and R below refer to the left and right of a page
tablet, not the sign codes.

| Reference for a noted hole | Entries |
|---|---|
| L margin | KH 9, 48 (34) · KH 11, **five** in the interval 36–44 (38) |
| R margin | KH 6, 23 (26) · KH 12, 42 (40) · KH 16, 49 (46) |
| L break | KH 14, 33 (44) · KH 22, 34 (54) · KH 25, 9 (56) · KH 29, 23 (60) · KH 34, 4 (64) · KH 43, 29 (70) · KH 53, 13 (76) · KH 60, 51 (82) · KH 77, at break (94) · KH 86, 25 (100) |
| R break | KH 66, at break (86) · KH 83, 12 (98) |

On KH 22, the 34 mm annotation and a centered single hole look tempting.
A direct KH 41 placement with the photographic clearance shift would
put the right margin at 46.15 + 28 = 74.15 mm relative to KH 22's
left break. Exact centring would require another 6.15 mm on the left,
since the opposite distances would be 40.15 mm each. But KH 6 is
already 83 mm or more across. Its one recorded hole 23 mm from the
right cannot be centered. KH 11 has several holes, in a cluster near
the middle of the 82 mm face. Neither the number nor position is
invariant. The confirmed KH 79+89 has an external thickness entry of
9 mm in the joined description and 7 mm for KH 79 alone. Screening
out every thickness disagreement would lose possibilities.

**Other adjacencies.** KH 66 has a reported hole at its right break,
KH 77 at its left break. The upper strip of 66 breaks mostly leftward
down its right side while 77's facing break slopes strongly rightward.
The thicknesses differ by 2 mm, and the finds belong to different
seasons. The coincidence of holes alone cannot sustain an addition to
the join list. KH 60 and 12 would have nominally separate holes, one
51 mm from a left break and one 42 mm from a surviving right edge.
Alignment does not make them a single hole.

## Challenge the strongest competing alignments

The first 39 mm of each drawing supplied the initial search. The
next ten samples at y = 39.5 to 48.5 mm on KH 29 and 60 against KH 12
were fixed for testing after their upper alignment was known. No
horizontal adjustment was made on that interval. The test used a
limit of twice the earlier horizontal RMS or over 3 mm of projected
material intersection. The sample at 38.5 mm was omitted on the first
pass by the edge trimming rule.

| Pair | First 37, RMS | New 10, RMS | Largest new gap | Largest overlap |
|---|---:|---:|---:|---:|
| 60 → 12 drawings | 0.851 | 10.658 | 14.518 | 0 |
| 29 → 12 drawings | 1.299 | 4.595 | 7.838 | 0.182 |
| 60 → 12 photos | 0.898 | 11.012 | 14.690 | 0 |
| 29 → 12 photos | 1.344 | 4.646 | 8.221 | 0.703 |

All distances are mm. Both pairs fail at the fitted placement, even
at three times the initial RMS. The 60 → 12 candidate had a detrended
correlation of 0.875 across the earlier samples. The failure is an
opening gap as both edges curl away. This rules against continuation
over the full interval. A shorter contact or material broken away
after another fracture can give exactly this outcome. The KH 22 and
41 edge comparison cannot claim an equivalent test on new material,
since neither piece continues another ten millimetres. In an exploratory
calculation an accidental use of the 29 → 41 translation gave 6.54 mm
for 29 → 12. The replay computes each pair's own frozen upper fit.
The corrected 4.595 mm has the same decision.

With the original top alignment and all available surface, KH 22 → 41
beats the eight alternatives among KH 22, 29, 60 and KH 41, 12, 54
on normal and nearest distance, and the nearest measure with contact
constrained to avoid intersection. This holds in the drawings and all
12 photo settings (four scale rules at three cutoffs). At the first line
alone the ranking is fragile. KH 29's upper fit to 41 is 0.443 mm
against 0.484 mm for KH 22, before hand or thickness triage. KH 29
is 10 mm thick. It lies just outside the screen chosen around KH 22,
yet is only 1 mm from KH 41. Its .1 has traces beyond AB066. Its .2
allows an incomplete group meeting a damaged group.

A second, deliberately flexible test keeps 21 common heights and
varies vertical offset from −2 to +2 mm and shear from −3° to +3°
in one-unit steps. The best drawing setting for 29 → 41 gives 0.341
mm, better than the 0.446 for 22 → 41. This needs a 1 mm downward
shift of 41 and the extreme +3° shear. In the photographs the best
setting remains 22 → 41 at 0.238 mm. The 29 → 41 score becomes
0.757. Do not transfer a best shear to a claim of physical rotation.
[All nine pairs](rivals.tsv) · [630 sensitivity cases](top_stress.tsv).
