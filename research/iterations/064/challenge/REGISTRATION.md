# KH 22 and KH 41 · convert the photographic alignment to the drawing

31 December 2026 UTC. After [REGISTRATION_PLAN.md](REGISTRATION_PLAN.md)
at 7c30a4c. This calibration followed proposal of the pair and the
discovery that nominal offsets differed between sources. No position of
a lost sign selected the landmarks or the transform.

**The raw offsets cannot be carried straight to the facsimile.** The
smoothed silhouettes put the origin of the KH 41 photograph at 45.459
or 46.147 mm along the KH 22 photograph. The smaller value minimizes
squared horizontal error. The larger value just avoids overlap at the
sampled heights. Converting by interior marks puts the local shift at
the second line near **43.99 or 44.67 mm**, respectively. Relative to
a common origin at the top, the KH 41 drawing moves down about 0.75 mm.
Errors on omitted marks are large enough to matter for a narrow tally.

## Measurements

The coordinates in [registration.tsv](registration.tsv) are in native
printed scan pixels, read on the crop of the original illustration.
The gray photographs and drawings are on GORILA III pp.
[54](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=79),
[68](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=93) and
[60](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=85).
For the photographs I compared the original and the locally contrasted
ink pattern (Gaussian smoothing at one and 3.5 pixels, subtracted) to
locate groove ends and junctions. Points are approximate, including tips
where the light side of a groove is more legible than the dark side.
No mark on the proposed new break itself is used as a fiducial.
The uncertain flag includes faint upper strokes, individual endpoints
and a doubtful interior detail. It concerns the location of the ink,
without certifying the underlying sign identification.

| Tablet | PDF page | Photo crop, x y width height | Drawing crop | Number of pairs |
|---|---|---|---|---:|
| KH 22 | 79 | 200 1020 400 300 | 683 971 450 380 | 29 |
| KH 41 | 93 | 255 686 260 230 | 755 642 274 318 | 15 |
| KH 29 | 85 | 288 180 285 357 | 760 180 300 350 | 20 |

All three page images are 1232 × 1624. Each crop starts at the
upper left. The fitted photographic mask boxes are (45,38,307,240),
(55,19,155,189) and (41,53,191,294) pixels relative to those crops,
in table order. Convert to mm by subtracting the corresponding origin
and rescaling each extent to the catalogued span. On the disputed pair
use the drawing origins and dimensions of [the spacing study](../syntax/SPACE.md),
with the 4200-pixel coordinates mapped back to native pixels by 1624/4200.
For KH 29 take the visible drawing extrema x = 62–266 and y = 43–345.
All conversions are explicit in [registration.py](registration.py).

## Geometry

Fit a drawing-to-photo function on each tablet. The similarity model
allows a rotation, a uniform scale and a translation. Horizontal
placement in the photograph is applied after the KH 41 transform,
followed by the inverse KH 22 transform. The resulting map from
a point (x,y) in the **KH 41 drawing** to (X,Y) on the **KH 22 drawing**
has the form

    X = a x + b y + e
    Y = c x + d y + f

Positive y goes down. With all points, a = d = 0.976774,
b = −0.016910 and c = 0.016910. For the least squares photographic
fit use (e,f) = (44.447067,1.214924), for nonoverlap
(45.132474,1.264913). The shift changes with position.

| Representative KH 41 point in mm | Fit, Δx and Δy | Nonoverlap, Δx and Δy |
|---|---:|---:|
| First row near (6,8) | 44.172, +1.131 | 44.858, +1.181 |
| Second row near (3,23) | 43.988, +0.731 | 44.674, +0.781 |
| Same second row excluding doubtful points | 43.954, +0.753 | 44.640, +0.804 |

With one group omitted at a time, the second-row horizontal result
ranges from 43.81 to 44.21 mm in the fitted placement and 44.49 to
44.90 mm in the nonoverlapping placement. The corresponding vertical
ranges are 0.67–0.90 and 0.72–0.95. These are sensitivities to removing
marks, with no sampling interpretation.

## Independent errors

Predict the observed photo position of every measured point after
refitting without its whole group. Groups are the letter or item,
divider, or numeral. The heavily stacked 7 and apparent 3 have separate
upper and lower groups to preserve calibration points on both lines.
The RMS Euclidean error in mm weights the points equally. Several points
come from one sign and remain dependent. The test checks the coordinate
conversion on each piece alone.

| Transform | KH 22 | KH 41 | KH 29 |
|---|---:|---:|---:|
| Translation only | 1.223 | 0.845 | 0.639 |
| Similarity | 0.472 | 0.540 | 0.755 |
| General affine | 0.375 | 0.652 | 0.330 |

The similarity calibration improves on translation for the disputed
two pieces. A separate skew or stretch can improve KH 22 but weakens
KH 41. It gives (43.65,+0.36) and (44.33,+0.41) for the second-row
probe. The distortion is substantial on KH 29, where even the similarity
model fares worse than translation. No independent object corroborates
a physical rotation, rescaling or deformation of either broken edge.
Use the fit to translate coordinate systems only. The projected opening
could be smaller or larger than a stroke. The surviving surfaces lack
a confirmed contiguous line across the seam.

Run `python3 -B research/iterations/064/challenge/registration.py`.
The [results](registration.json) include errors for single omitted
points, errors by group, alternative placements and exact numerical
coefficients for use in the spacing test.
