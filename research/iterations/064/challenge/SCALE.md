# KH 41 shifts in the second line under a common print scale

31 December 2026 UTC. [Registered comparison](SCALE_PLAN.md) at
fb16c52. **The order of the two possible neighbours is more stable
than the position of any missing sign.** Using native printed pixels
instead of fitting the catalogued dimensions to each photograph
separately shifts the projected KH 41 second line on the KH 22
drawing **up 2.64 mm** near the damaged arc. This sensitivity affects
any claim that an incised stroke must be visible on one side.

## What changes between representations?

The [excavation report comparison](FABRIC.md) found 105 × 62 ×
11 mm for KH 10 in the first publication, 102 × 64 × 11 mm later.
GORILA I p. XIII gives a general 1:1 rule for photographs and
facsimiles of archival texts. It does not guarantee exact relative
scales in a scanned halftone. At 150 dpi the photographic masks
of KH 22, 29 and 41 are 307 × 240, 191 × 294 and 155 × 189 pixels.
For example KH 41 spans 26.25 × 32.00 mm, compared to its published
28 × 35. The printed drawing box spans 168 × 210 pixels, or
28.45 × 35.56 mm. Both versions depict the same object. Orientation,
lighting, cropping, printing and edition measurements can all matter.
A common pixel conversion deliberately leaves those effects in play.

[Pixel measurements](scale_edges.json) use the [registration
boxes](REGISTRATION.md), rounding the drawing crop out to enclosing
pixels. In these GORILA III scan crops take ink below grey level 180
and ignore empty rows. For photographs reuse the prior masks, checked
against the existing hashes and contours. Take each unilateral extreme
within 0.85 mm for drawings or 0.5 mm for photographs of each sample
level, starting 0.5 mm below the top at 1 mm intervals. Remove one
overlapping level at each end. These new drawings come directly from
the scans. The earlier [screen](EDGES.md) used the digital SigLA
tracings with different ink and crop boundaries.

The native conversion uses 25.4/150 mm per pixel. A second common
conversion fits one scalar without intercept across all six published
widths and heights, separately for each medium, giving 0.172729 for
photos and 0.167238 for drawings. The catalogue conversion scales width
and height separately on each piece. Keep the same upper alignment
and single lateral shift as in the earlier comparison.

| Medium | Scale | Levels | Normal error 22 / 29 | Mean opening 22 / 29 | Upper predicting lower 22 / 29 |
|---|---|---:|---|---|---|
| Photo | Catalogue | 33 | 0.405 / 1.138 | 0.688 / 2.037 | 0.488 / 1.954 |
| Photo | Native | 30 | 0.525 / 1.179 | 1.310 / 2.083 | 0.469 / 2.034 |
| Photo | Shared fit | 31 | 0.552 / 1.189 | 1.198 / 1.984 | 0.524 / 2.045 |
| Drawing | Catalogue | 33 | 0.534 / 0.966 | 0.767 / 2.141 | 0.748 / 1.705 |
| Drawing | Native | 34 | 0.625 / 0.989 | 0.827 / 1.898 | 0.557 / 1.633 |
| Drawing | Shared fit | 33 | 0.494 / 0.951 | 0.745 / 2.139 | 0.613 / 1.667 |

Errors in effective mm. Normal error is RMS after fitting all
samples, projected perpendicular to their mean chord. The opening
is the mean horizontal gap in the nearest placement without sampled
overlap. It does not measure a real lost strip. For transfer use the
horizontal fit at 2.5–16.5 mm to predict the 20.5–33.5 mm band
where preserved, scoring horizontal RMS there.

## Which errors change the order?

For each width take its catalogue scale and ±3/102 of that scale,
for each height ±2/64 or unchanged. These relative perturbations
illustrate the discrepancy on KH 10. They do not estimate error
bounds or independent frequencies. Each pair has 81 combinations.
Use the same KH 41 choice on both comparisons, thus 729 joint
choices. No photo choice gives the lower normal error to KH 29.
The smallest advantage of KH 22 is 0.416 mm. In drawings, nine
give a lower error to KH 29. Every reversal makes KH 41 taller
and KH 29 shorter, with no reversal under a common perturbation.
The most extreme reversal is 0.145 mm, widening and shortening both
left pieces and narrowing and heightening KH 41.

A further check, prompted by the reversals, restricts each trial to
the same first 30 trimmed levels at 1.5–30.5 mm. **All nine reversals
disappear.** The lower contour has leverage, especially under
opposite vertical stretches. These repeats of the same images
are sensitivity checks.

## Where does the arc move?

Recompute the [similarity calibration](REGISTRATION.md) with points
on the photo scaled as in each experiment and the drawing coordinates
always in the original nominal mm frame. The table gives local changes
in (x,y) when the KH 41 point (3,23) is mapped to the KH 22 drawing.
Positive y points down. A least-squares fit can have local overlap.

| Conversion | Fit | Without sampled overlap in the photos |
|---|---|---|
| Catalogue | +43.988, +0.731 | +44.674, +0.781 |
| Native | +44.563, −1.906 | +45.865, −1.823 |
| Shared fit | +44.529, −1.908 | +45.697, −1.834 |
| 81 stresses, individual ranges | +43.146…44.795, −0.626…+2.173 | +43.643…45.726, −0.560…+2.212 |

Each range is marginal. Do not combine arbitrary endpoints.
Even equal scales on the photographs imply a relative factor near
0.900 in the nominal drawing coordinates, compared with 0.977 under
separate catalogue calibration. This sensitivity prevents choosing
between a clipped KA, a trace lost on the margin and a different
construction on the strength of one projected arc. It does not justify
physically shrinking a tablet. An independently scaled photograph or
scan of KH 41 would directly address this uncertainty.

Run `python3 -B research/iterations/064/challenge/scale.py`.
[Results](scale.json) include local offsets, full mapping coefficients
`a,b,c,d,e,f` in the earlier convention and all drawing reversals.
Independent array arithmetic also reproduced the extrema and counts.
[Optional private extraction](extract_scale.py) takes the GORILA III
PDF and a new path. No source image is required for replay.
