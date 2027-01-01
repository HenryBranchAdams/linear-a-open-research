# ARKH 4, a two-sided check at a published seam

31 December 2026 UTC. [Test](OPPOSITE_PLAN.md), after 565dfc4.
The smaller fragment at lower left on a appears lower right on b.
This is a local example of a sideways flip. It permits a real comparison
of an incised field on one side and numerals on the other. The pieces
are already arranged in a publication, so this test cannot estimate
the success rate of an automated search among separated fragments.

## What crosses the boundary?

[GORILA III pp. 12–13](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=37),
HM 1670, 76.5 × [75] × 12 mm. ARKH 4a.4 spans both pieces. In
the SigLA grouping the last two signs before the quantity of five
are \*47 and TE within the damaged group ending DE-SU-[?]-\*47-TE.
The crown of the branched TE is on the large piece and the long
upright below it on the smaller piece. The limits of several short
rays are hard to distinguish against the dark seam in the photograph.

On [III pp. 14–15](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=39),
ARKH 4b.4 has a surviving nine after loss, then A-KI-RO followed by
three upright units in the edition. The left unit is on the larger
piece, the right unit on the smaller. The middle tally meets the
boundary itself. I cannot certify a complete central upright from the
photograph. On b.5 the three drawn upright traces are more closely
spaced. The central figure is particularly weak in the photo near the
shaded break. Keep the published readings, with no independent upgrade
to the certainty of each unit. [C061's embedded-group control](../../061/evidence/editions.tsv)
therefore stands. A-KI-RO has no internal divider. Its 3 cannot
be treated as another standalone KI-RO entry just by splitting off A.

## A check on the drawn placement

[Replay](ark4.py) with `python3 -B research/iterations/064/challenge/ark4.py`.
The [results](ark4.json) use the original 150 dpi page images and
representative manual centreline picks in the drawings, with no source
image required for the calculation. Crop PDF p. 37 from (456,1078)
for 160 × 228 pixels and p. 39 from (647,1090) for 163 × 178.
Coordinates in the script double those native pixels. Keep the
published spacing of the pieces.

* At the midpoint between the two short extrapolations of the TE
  axis, the top segment falls 0.392 mm to the left of the lower one.
  The two nearest sampled ends span 3.641 mm vertically. The branched
  sign need not have had a single uninterrupted incision. Independently
  move every endpoint by −1, 0 or +1 native pixel on each axis.
  The horizontal difference ranges from −1.258 to +0.307 mm.
* On b.4 a middle tick halfway between the outer ticks would lie
  0.381 mm right and 0.127 mm above the drawn one. The two horizontal
  intervals are 4.318 and 5.080 mm. On b.5 they are 2.625 and 3.133.
  Such differences can reflect hand spacing, mark selection or a
  displacement between pieces. These calculations use centreline
  picks from a known edition. Uniform spacing is just a diagnostic.
  The apparent error on b.4 is less than a tenth of the average pitch.

The opposing sign and quantity support a coherent arrangement of these
fragments. Neither an unbroken incised line across the visible seam nor
two independent touching fracture surfaces has been demonstrated.
This makes ARKH 4 useful for orientation and tolerance. It cannot
calibrate a definitive positive threshold for KH 22 with KH 41.
