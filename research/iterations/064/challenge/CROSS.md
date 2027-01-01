# Does the photo placement also work on the drawings?

31 December 2026 UTC. [Prediction](CROSS_PLAN.md) at 565dfc4.
**A close placement of KH 29 has a much larger local collision
than KH 22. Both candidates admit wider placements.** There is
no independently confirmed contact and no positive evidence of
a lost number in a computed gap.

Use the [photo placements](SCALE.md) and [internal landmarks](REGISTRATION.md).
With the two pieces in the prescribed photographic alignment,
apply the six-coefficient transformation to the sampled left ink
edge of KH 41. At each resulting height, interpolate horizontally
on the right edge of the possible neighbour's drawing. Keep its
nominal catalogue axes fixed and make no further adjustment.
All 33 levels at y = 1.5 to 33.5 mm on KH 41 map inside both
comparison ranges in the main tests. A positive difference is
clearance. A negative one is crossing **in the projection**.

The least-squares placement allows photo overlap. The other is
the closest horizontal placement avoiding overlap at the measured
photo levels. This second placement can still cross on a drawing.

| Left | Photo scale and placement | Mean | RMS | Minimum | Crossed levels | Upper mean | Lower mean |
|---|---|---:|---:|---:|---:|---:|---:|
| KH 22 | Catalogue fit | 0.738 | 0.894 | −0.139 | 2 | 0.724 | 0.840 |
| KH 22 | Native fit | 0.410 | 0.678 | −0.508 | 9 | 0.377 | 0.571 |
| KH 22 | Catalogue clear | 1.440 | 1.527 | 0.546 | 0 | 1.425 | 1.542 |
| KH 22 | Native clear | 1.738 | 1.820 | 0.822 | 0 | 1.703 | 1.903 |
| KH 29 | Catalogue fit | −0.151 | 0.656 | −1.636 | 20 | 0.013 | −0.316 |
| KH 29 | Native fit | −0.512 | 0.739 | −1.676 | 29 | −0.285 | −0.761 |
| KH 29 | Catalogue clear | 1.845 | 1.953 | 0.356 | 0 | 2.011 | 1.680 |
| KH 29 | Native clear | 1.561 | 1.649 | 0.397 | 0 | 1.788 | 1.310 |

Horizontal distances in effective mm. Upper and lower mean use
KH 41 levels 2.5–16.5 and 20.5–33.5 before mapping. Compare the mean
opening if just avoiding overlap on the **drawing alone** by a single
horizontal shift, 0.767 for KH 22 and 2.141 for KH 29. Relative
rotation and scale, perspective and simplification in tracing all
change the apparent opening. Minimizing RMS on the transferred
catalogue fit alone would prefer KH 29 despite its much greater
worst crossing. The relative mean opening also reverses under the
two wider native placements. Neither statistic identifies a join.

## Sensitivity

On the 81 scale trials for each pair, the fit with KH 22 avoids
every crossing in 34 trials. The worst crossing over all trials
is 0.940 mm. With KH 29, all 81 show crossings and 75 exceed 1 mm
at some level. A wider photo placement avoids every crossing in
76 trials with KH 22 and 64 with KH 29. In each case any remaining
crossing is under 1 mm. The 1 mm comparison is descriptive. Errors
on withheld groups in the earlier similarity registration were 0.47,
0.54 and 0.76 mm RMS for KH 22, 41 and 29, without a bound for
a projected point near the edge.

Omit doubtful interior landmarks. The worst catalogue fit crossing
is 0.268 on KH 22, 1.682 on KH 29. Let the calibration use a full
affine fit. These become 0.457 and 2.395 respectively. Even the wider
catalogue placement then has a 0.492 mm crossing on KH 29. The
photographs and tracings belong to the same edition, with no
independent surface here. The apparent interval cannot be assumed
to have consisted of writable clay. Distinguish a broken margin
from an open space between unrelated objects.

Run `python3 -B research/iterations/064/challenge/cross.py`.
[Results](cross.json) include all three main scale settings, nominal
drawing-only translations, each transferred primary level as
[index, x, y, signed gap], the independently recomputed photo
transformations, sensitivities and omitted levels.
