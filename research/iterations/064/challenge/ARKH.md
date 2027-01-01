# A proposed place name at Archanes fails a close-contact test

1 January 2027 UTC. [First plan](OPPOSITE_PLAN.md) at 565dfc4.
[Back prediction](ARKH_BACK.md) and [margin test](ARKH_MARGIN.md)
at a64101a. **Keep the little corner with its published inventory
group for citation. Its actual parent remains unresolved.** No
tested close placement fits the surviving front and back outlines
throughout. The apparent name would require a reassignment, an
unproved boundary and a geographic identification.

## What is at stake?

P. G. van Soesbergen, [*Minoan Linear A*, vol. II, part 1,
AK 1 and 3, pp. 14–15 and 18–19](https://www.bruna.nl/images/active/InkijkPDF/cb/9789402158045.pdf#page=15),
offers a conjecture with consequences for **both sides**. His later
[*Homage to Yannis and Efi Sakellarakis*](https://www.academia.edu/116188643/)
states the proposed join as achieved and draws an additional linguistic
conclusion. I saw the later proposal first. The earlier edition
explicitly discusses the reverse. I consulted its detailed reverse
claim after registering the test and inspecting the opposite views.
This is a retrospective check of a published hypothesis.

| Location | Published remains, conventional labels | Consequence of moving the piece |
|---|---|---|
| ARKH 1b.1 | A[ … ]JA-RE 3[ | Remove the initial A. No other piece fixes it against JA-RE. |
| ARKH 1a.1 | ]TA-PI … traces … ]KI | Remove the terminal KI. This is what appears on the other face of the little A fragment. |
| ARKH 3a.1 | ]-KA-NE GRA[ | Supply **A-KA-NE** as one group, with the amount still gone. |
| ARKH 3b.1–2 | ]-JA-PI GRA 6[ / ]PI-\*314 GRA 1[ … | Insert **KI** after the damaged 6 and read across the line as KI-PI-\*314. The proponent's 163a corresponds to \*314 here. |

In functional English, **“For …-JA-PI, grain, six [or more].
For …-PI-\*314, grain, one [or more].”** The second line still
has further traces. Under the proposal the second label would be
KI-PI-\*314. A scribe was setting quantities against distinct
entries. The status of the labels, the total quantities and the
direction of any movement remain unknown. On a.1, a damaged
entry ending KA-NE precedes grain. A heading meaning the name of
the settlement is one additional interpretation.

[GORILA III, pp. 2–5](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=27)
and [pp. 8–11](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=33).
See [V p. 78](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=131),
which removes the punctuation on 3a.1. The short trace to the
left of KA on III pp. 8–9 must still be explained. The shape trial
makes no choice of sign from it. The separate A-RA group later
in the digital sequence of 1a was briefly mistaken for the isolated
corner in a working note. The corner reads KI, verified by the
normalized copy, its position on the original facsimile and the
older proposal.

## What the back forced

The [ARKH 4](ARKH4.md) smaller piece switches from lower left to
lower right. Predicting that sideways turn on 1 and 3 gave the
correct orientation in both cases. The independent back test was
reserved after looking at 1b and 3a. Before the release the JSON
schema inspection also exposed the overall 1a dimensions, 18 signs
and six groups. No opposite reading or image had been examined in
this test at that point.

* The isolated fragment on 1a occupies the **upper right**, with
  its rounded right edge intact. The projected corresponding area
  of 3b is damaged, as required. Thus the elementary orientation
  and missing-corner challenges do not exclude reassignment.
* The sign is at a right margin, so the prediction of a blank,
  ending or quantity is satisfied in the narrow spatial sense of a
  terminal written sign. There is no demonstrable word ending.
  The proponent takes it as the **start** of a new group continued
  on the next line. There is no positive confirmation of that
  grammatical prediction in the orientation alone.
* I find no unbroken stroke tying the flake to either support.
  The top edge of the small piece curves into an intact side.
  Its back photograph has a deep shadow running into the broken
  surface. The back drawing is usable for a projection. A second
  photographic contour from that shadow would be misleading.

## The measurements that work against direct attachment

The upper-right flake on 1a is unnumbered and listed individually
as [11] × [15] × **6 mm** on III p. 2. Other pieces under ARKH 1
are HM 1668, 9.5 mm thick, and HM 1669, 8 mm. The global 9.5 mm
dimension is a poor proxy. ARKH 3, HM 1675, gives [55] × 101 ×
**12.5 mm**. To assign the small piece to 3 would require a corner
around half that reported thickness, a split through its thickness,
or substantial differences between measurement points or estimates.
Only corresponding local sections can adjudicate that difference.

The [numerical test](ark_margin.py) extrapolates the intact left
side of the 3a drawing or photo upwards and the upper rim leftwards.
Do the same on the 3b drawing after lateral reflection. For each
side align the middle of the little piece's straight outer margin
with the extrapolated edge, and its highest surviving point with
the extrapolated rim. Drawn and photographed positions are separate
challenges using the same source family. No sign is used for fitting.

| Host and representation | Levels | Mean gap | RMS | Minimum | Maximum | Clear shifts / 55 |
|---|---:|---:|---:|---:|---:|---:|
| 3a drawing | 13 | 0.377 | 2.253 | −1.708 | 5.206 | 1 |
| 3a photograph | 13 | 1.348 | 2.560 | −0.740 | 5.597 | 9 |
| 3b drawing reflected | 12 | −1.332 | 1.418 | −2.408 | −0.714 | 0 |

Effective mm at the printed scan scale. Negative values are crossings.
The first four statistics use the nominal placement with no rotation.
For the last column vary lateral offset from −1 to +1 mm and height
from −2 to +3 mm, each by half millimetres. A clear shift avoids
all sampled crossing. The lower part of the flake on 3a still leaves
a large gap. No fixed shift keeps all sampled gaps within ±1 mm on
any of the three projections. On 3b every shift still has at least
1.388 mm of crossing somewhere. The result persists at alternate
ink thresholds, at least 1.34 mm. The front photographic result is
less stable. Moving the threshold either way by ten gives 16 or
zero clear placements.

Allow the flake to turn so its fitted outer slope matches the host.
That requires −0.11° in the front drawing and +0.34° in the photo,
but −13.61° on the reflected back drawing, where the short curved
margin is particularly sensitive. The rotated back comparison has
two settings with at most 1 mm crossing, none clear. The two sides
were allowed their own placements. The trial therefore weakens the
direct, well-preserved margin hypothesis even without requiring a
single common rigid alignment of both depictions. The ±1 mm band
is descriptive. Printed projections cannot set a physical tolerance.

## Replication and limit

[Measurements](ark_measures.json) · [optional extraction](extract_ark.py)
· [results](ark_margin.json). Run
`python3 -B research/iterations/064/challenge/ark_margin.py`.
The crops are in native 150 dpi page pixels. Use dark ink below
180 in connected runs of at least three pixels. For the front photo,
Gaussian smoothing at two pixels and largest components below 185
on the flake and 198 on the host give the baseline. Repeat each at
±10. Sample the host side at 45–68% of height and the upper rim
at 23–48% of width, the flake side at 34–86% of height. Transfer
the measured broken edge at 1 mm steps with the two ends omitted.
Compare by horizontal interpolation on the host. These windows and
thresholds were chosen on the visible plates. They do not constitute
a blinded measurement.

A sloped or broken outer rim, corner taper, separated lamina or
additional missing support could defeat the extrapolation. A new
physical fit, contiguous reverse striation or measured matching
through-thickness ridge should supersede it. The weaker scenario of
lost material also relaxes the proposed immediate adjacency of A to
KA-NE, and of KI to PI-\*314. [The geographic check](REFERENT.md)
asks whether either sequence has an independent identification.
