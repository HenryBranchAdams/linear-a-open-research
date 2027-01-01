# What can be lost between KH 22.2 and KH 41.2?

1 January 2027 UTC. [Initial plan](PLAN.md) at 30c3dc1.
**The normal-sized B of KH 11.3 does not fit in any of five
nominal placements. A shorter B can fit if the left half of the
following sign is left open.** Reconstructing a full KA sharply
changes the result. Some apparently ample openings fail because
the restored sign would itself lie on preserved clay of KH 22.

The visible order on KH 22.2 is ]SI 4 \*303[ with two tally strokes
over two in the normalized layout. Compare KH 11.3, with another
leading sign, four, \*303 and B. The conjectured next fragment
KH 41 bears ]KA?-TA-RE[ on the relevant level. A scribe could be
registering four under one heading, then another item, its quantity,
and a new heading. Neither the reading of the next group nor the
role of a number is forced. A separate account, different fragment,
a longer lost interval, or no explicit quantity here survives. No
evidence of transfer direction follows from these measurements.

## Inputs and independence

All tests are retrospective. The candidate pair and both lines were
already exposed. I had seen the parent's earlier interval and ellipse
design. [The reflected arc follow-up](ARC_PLAN.md) was written at
00:19 UTC after seeing the permissive first results. The run started
at 00:21:18, before its commit ec8d764 at 00:21:38.
[The whole opening test](OPENING_PLAN.md) at 709dcd1 followed
those results and was committed before testing. No independent
object was unmasked for a score. The five placements and three
restorations are sensitivity checks on one possible contact.

I traced [paths](paths.tsv) and [upper-line marks](upper.tsv)
from GORILA III by Godart and Olivier. [Crops](patches.tsv)
use top-left x,y at the native scan resolution, each PDF page
1232 by 1624 pixels. Coordinates for the paths are local to
the crops. Each space separates points of one polyline, and a
vertical bar starts a disconnected stroke. The putative field
limits follow the inner boundary of visible stippling. The
short mark near the right of A626 is distinguished
from that sign, without counting it as a numeral. Its centre
was read on the drawing. Sign forms and catalogue dimensions
are approximate.

| Witness | Printed pages | Traced comparisons and limits |
|---|---|---|
| [KH 11](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=63) | 38–39 | B in .3, K in .1, .2, .3, .6, a unit of four, divider and TA in the group preceding \*350. Hand 2 KH. K probes leave out adjoining L₂ when present, favouring possible loss. |
| [KH 12](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=65) | 40–41 | Two Js in .1, cross on the right of .2 after damage, K by a break on .3. The first broken B of .2 gives no reliable envelope. |
| [KH 13](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=67) | 42–43 | J at top, B in .3 reaches the right edge. |
| [KH 14](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=69) | 44–45 | K next to the right break of .2 after \*303. Both arms appear intact in the drawing. |
| [KH 15](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=71) and KH 16 | 46–47 | KH 15.1 J twice and E on .2. KH 16.1 K before L₂, .2 TA, J and a broken TA on .3. Only the .2 TA was used. |
| [KH 22](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=79) | 54–55 | \*303, a top unit of four, divider, A626 and a separate short stroke in .1. [Correction to the tally layout](../CONTACTS.md). |
| [KH 29](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=85) | 60–61 | Qualified J after \*303 in .3. Its short visible foot is at the right break. Use only as a minimum extent. |
| [KH 36](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=89) | 64–65 | KA partly lost at left. The short right arc and crossing lines make a positive control. |
| [KH 41](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=93) | 68–69 | Three upper traces, tentative KA, TA, RE on the lower line. Hand unassigned. |
| [KH 61](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=107) | 82–83 | B on .3, irregular transverse bar. The drawing aspect is unusually discordant with the catalogue dimensions. |

Other comparators are from the 1 KH group of the [edge study](../edges.tsv),
as is KH 22. Assignments and corrections follow
[GORILA V pp. 105–106](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=158)
and [pp. 78–79](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=131).
The C049 search for signs A702, A707, A708, AB059 and AB077 returned
additional hand 1 records on KH 1, 8, 9, 58, 60, 73 and 85. This
small sample selects visibly measurable examples and nearby pages
before measuring fit. It cannot supply a minimum width for all hands.
The tags in and edge describe the traced portion. They do not guarantee
intact readings. TA11 denotes the sign on the physical fifth band at
the lower right, in the group A-TA-\*350.

## Where an insertion could sit

[gap.py](gap.py) scales each comparator separately in x and y from
its measured drawing span and published size. Also test six native
pixels per mm as a scale sensitivity. The coordinate frame for
the two target pieces is [the independent registration](../REGISTRATION.md).
The five choices are the 43.68 mm horizontal drawing shift, then
similarity and affine conversions of each of the two photographic
placements. A fit does not move either fragment.

For a proposed insertion require every point of every observed
stroke to lie right of the modelled KH 22 field, left of the KH 41
field, to the right of any surviving \*303 stroke and left of the
surviving KA marks at that height. Move the upper left of its box
by quarter-mm steps within y = 18–32 mm, with the centre between
21 and 29 mm. On two line segments the difference in x is linear
over their shared heights. Therefore check the endpoints of the
common interval, taking the adverse endpoint for a horizontal stroke.
Each y offset leaves one lower and one upper bound on x.

**Without restoring the left arc**, the five nominal positions
admit the shorter B12 in 5/5, B13 in 2/5 and J12b in 5/5. B11,
B61 and all seven K probes fail in all five. The KH 11.3 cross,
6.74 by 12.28 mm, needs the field limits relaxed by at least
0.84 mm on each side in the most generous placement. Its smaller
neighbour B12 measures 5.99 by 6.75 mm. Neither a shorter cross
nor a lower placement can be dismissed from width alone.

[gap.tsv](gap.tsv) gives the best additional equal clearance in
mm for the two **field limits**, while keeping the ink limits
fixed. Negative values represent deficits. A dash means no point
can pass even the ink constraints in the chosen vertical band.
Continuous permits x between grid points. No ink limit removes
the two ink guards. The four pass positions mark allowances of
0, 0.5, 1 and 2 mm at each field edge. A successful full-size
reference fit is tested again at 75% and 50%, as are failures.

## The sign itself constrains the opening

[arc.py](arc.py) mirrors the visible arc about x = 81, 84 or 87
native pixels in the KH 41 drawing crop. Close to the observed
ends and transform with the corresponding pose. The lower
cross-stroke lies near the first centre and the upper tip near
the last. These are competing restorations. The [15 combinations](arc.tsv)
include poses where the reconstructed arc itself is problematic.

| Amount or probe | Nominal fits out of 15 | With 1 mm edge allowance | At 75% size, nominal edges |
|---|---:|---:|---:|
| B11 | 0 | 0 | 0 |
| B12 | 0 | 1 | 1 |
| B13 | 0 | 0 | 5 |
| B61 | 0 | 0 | 0 |
| All seven K paths, each | 0 | 0 | 0 |
| J12b | 1 | 7 | 1 |
| J15a | 2 | 9 | 4 |
| J16 | 3 | 9 | 8 |
| J29, minimum | 15 | 15 | 15 |
| Unit 22 | 15 | 15 | 15 |

[opening.py](opening.py) then asks whether the same placement
can preserve **both lines** in the first place. All three marks
on KH 41.1 clear the KH 22 upper uninjured field by at least
5.19 mm horizontally. The .2 arc never crosses a visible \*303
ray in these models, but it intrudes on unmarked clay of KH 22
in 8 of 15 cases. The broadest restoration, centre 81, intrudes
in all five by 0.41–1.69 mm. Centre 84 clears twice and centre
87 clears five times. A 0.3 mm field margin and 0.6 mm between
sign centrelines leave one of the former and five of the latter.
The field limit is a choice on a damaged surface. These failures
concern the proposed writing, separate from physical edge collision.

[opening.tsv](opening.tsv) lists four tests for each potential
insertion. The first two use the original 18–32 mm height band,
centreline then 0.6 mm horizontal width. The latter two restrict
the band to 18–29.9 mm for [comparison](../../syntax/POSE.md).
An x means the reference does not even fit the chosen height.
The last condition leaves a short unit copied from either KH 11
or 22 in **6/6** otherwise admissible placements. A short divider
from KH 22 fits in 3/6, and a *partial* J from KH 29 in 2/6.
No complete B, K, J or E exemplar here passes. Narrow strokes
still do not amount to an observed number. The 0.6 mm condition
requires 0.3 mm horizontal margin from a field and 0.6 mm from
another stroke. It does not thicken endpoints vertically.

## Could the visible KA or TA itself be a fraction?

[visible.py](visible.py) minimizes the greatest distance from
sampled visible points to the nearest translated reference line.
Include every vertex and interpolate at most 0.4 mm apart. Every
translation on the quarter-mm grid capable of improving the
initial bounding-box fit is checked. A continuous translation can
improve this minimax distance by at most √2/8 mm, by rounding its
coordinates. A missing reference portion carries no penalty.
This favours damaged or elaborate exemplars. A perfect self-match
checks implementation only.

* For KA?, the right side of KA36 leaves a worst discrepancy of
  1.30 mm. The \*303 shape independently translated here gives
  1.43, the E of KH 15 gives 1.71 and B11 gives 1.77. K and J
  fare worse. A cross suggests a way to connect the two short interior
  remnants by supplying arms. It leaves the continuous outer
  arc unexplained. The \*303 comparison allows
  a new sign at this spot. The \*303 already on KH 22 is at least
  5.27 mm away in horizontal projection at common stroke heights
  before any left arc is added.
* For TA, TA16 and TA11 give 1.25 and 1.37 mm. J15a gives 1.72,
  B11 gives 2.08. The hooked upper and lower returns have to be
  explained together. A single J leaves an extra upper arm and
  a K needs a lower return.

[All residuals](visible.tsv) include the number of sample points
more than a millimetre from the proposed explanation. A one-mm
hard tolerance would also reject the positive controls. The test
supports retaining the editorial alternatives ahead of an isolated
fraction. It cannot prove either glyph identity. Check the continuity
of the outer arc and any connection of its two inner marks on the
original. A narrower damaged left arc, a visibly independent inner
cross or a substantially larger missing interval would directly
change the result.

## Validation

Run `python3 -B research/iterations/064/challenge/field/check.py`.
The replay checks each table and calls [smt.py](smt.py) on nine
probes across the five placements, four arc choices including
none, and two allowances. Z3 checks 360 pairs of row disjunctions
against direct quarter-mm enumeration. Left and right requirements
each restrict y to the same finite list and impose integral x
bounds in quarter-mm units. Any shared real solution has a grid
witness by rounding x upward. For infeasible pairs each side alone
admits its endpoint on the first row. [The ledger](smt.json)
records these deletion witnesses or the first feasible grid point
and its full projected count. [An example](similarity_clear-0-B12-0.smt2)
becomes [infeasible](similarity_clear-84-B12-0.smt2) with the arc.
Z3 checks the interval logic on derived data. It cannot verify the
drawings, interpolation, displacement model or archaeological join.
