# KH 22 and KH 29 each differ from KH 41 by 1 mm

31 December 2026 UTC. [Registered material test](FABRIC_PLAN.md).
The published single dimensions do not choose either proposed contact.
The figure for KH 22 falls inside the filter that generated the first
shortlist. Counting that agreement again as validation would reuse
selection evidence.

| Entry | Published width × height × thickness in mm | Use |
|---|---|---|
| KH 22 | 53 × 39 × 8 | Left piece under test |
| KH 41 | 28 × 35 × 9 | Possible piece to its right |
| KH 29 | 34 × 50 × 10 | Competing left piece |
| KH 79 | 36 × 32 × 7 | Before an accepted join |
| KH 79+89 | 87 × 82 × 9 | After that join |

See [Godart and Olivier, GORILA III](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=79)
pp. 54, 60, 68 and 94, [V p. 38](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=91),
[object concordance](CONTACTS.md) and [known seam](CONTROL.md).
The dimensions come from the SigLA catalogue, verified against the
entries in the preserved index. The 2 mm difference before and after
joining KH 79 shows why one scalar for each surviving piece cannot
stand for its thickness throughout. This comparison gives no
measurement of KH 89 in isolation or of the thickness variation across
that seam. The exact measurement point, use of a maximum and rounding
procedure for KH 22, 29 and 41 remain unverified. A single half-mm
increment in this catalogue rules out describing every figure as
reported to the nearest whole millimetre.

## How often does a pair pass?

Run `python3 -B research/iterations/064/challenge/thickness.py`.
[Counts by difference and source group](thickness.json) derive from
all 105 digital drawing records. Treat multiple faces as one object,
KH 79 as its joined version and plain SigLA KH 97 as the old KH 87,
keeping KH 97a/b separate. The procedure uses each grouped inventory
object once. The analytic count multiplies bin sizes or counts pairs
inside a bin, independently of the enumeration of unordered pairs.

| Object set | Objects | All pairs | Within 1 mm |
|---|---:|---:|---:|
| Full screen | 101 | 5,050 | 1,486 |
| Katre, 1973 | 66 | 2,145 | 681 |
| Hand 1 KH, firm index assignments | 27 | 351 | 123 |
| Hand 2 KH | 9 | 36 | 6 |

At Katre in 1973 there are eight entries at 8 mm, thirteen at 9 mm
and twelve at 10 mm. Thus KH 41 passes a ±1 mm comparison with **32
of 65** other entries in its season. Those objects include incompatible
edges, missing tops and other hands. The count measures the selectivity
of this dimension alone. The archival condition is common, assignments
are dependent and the joining status of the pairs is unknown. No
false-positive rate or probability of contact follows.

A discriminating measurement would compare the thickness perpendicular
to the writing surface at paired points along the proposed fracture,
together with the reverse face and break-plane relief. A persistent
step across a well-preserved ridge on both faces would challenge direct
contact. An eroded margin, different measurement points and loss of an
intervening strip remain alternatives. [Excavation evidence](FABRIC.md)
is a separate test.
