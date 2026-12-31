# What do the ERC views resolve?

31 December 2026 UTC. KH 22 was the initial test. [Prospective inspection criteria for the three controls](RELIEF_PLAN.md) follow that test. The interpretations under comparison were known. All observations here concern the visible surfaces of the same four ancient objects as the editions.

## Access and replication

Scientific viewing of the official static front views linked by the [ERC INSCRIBE Linear A collection](https://www.inscribercproject.com/Linear_A.php), University of Bologna, Archaeological Museum of Chania. Each is 1347 × 968 pixels. Coordinates below start at upper left, positive y down, at the native resolution of the linked image rather than the gallery display size. The [KH 22 detail page](https://www.inscribercproject.com/Clay_tablet_KH_22.php) records inventory 22, Katre St, LM I and scanning in September 2020 with VGER ScanRider 1.2. The interactive canvas stayed blank on this visit even after reload. I cannot report observations under changed lighting or from another angle. No KH 41 entry was present in this index. No model, rendering or image is included here.

| Preview | SHA-256 of the inspected static view |
|---|---|
| [KH 7](https://www.inscribercproject.com/models/thumbs/KH_007.PNG) | `2261d35ea2c34b345438b4dc2d69c728f6b1eb92b33a40a53d3cda4679960348` |
| [KH 11](https://www.inscribercproject.com/models/thumbs/KH_011.PNG) | `88e1b301227478a63550f6b22358b265acad18585defb9ba19f1d1f87c89a660` |
| [KH 22](https://www.inscribercproject.com/models/thumbs/KH_022.PNG) | `a1d3b1388799a2a5e00df2f1ea1c8ad0935e173d517af9f4eb25bba2524475ea` |
| [KH 24](https://www.inscribercproject.com/models/thumbs/KH_024.PNG) | `873fe2a16a71df46020ada7be6aedafeffea2fadd8a2f0933fb191ba6ce53dba` |

[landmarks.py](landmarks.py) and [seven.py](seven.py) transfer manually chosen points from each drawing to its own preview by ordinary least squares. This permits distortions between depictions of the same clay, never between two objects offered as a join. The default [check.py](check.py) reproduces locations and residuals from the recorded picks without any images. An independent viewer with the same KH 22 preview available locally and Pillow installed can also run `python3 -B research/iterations/064/surface/landmarks.py /path/to/KH_022.PNG`. This diagnostic uses shading, not depth. Thresholds and pick sets are sensitivity checks after viewing the candidates.

## KH 22, directly testing the two apparent traces

The grey relief image clearly distinguishes the hook on A626 at (900,410) from the plain stem of *303 at (851,696). A thin oblique line from the upper rim through the leftmost top tally down to the lower left break agrees with the interrupted seam in [III p. 54](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=79). The precise state of the earlier surface under A626, described as erased in III p. 55, remains uncertain. No recoverable earlier group is visible to me.

| Location on III p. 54 | Mapped ERC location | Decision |
|---|---|---|
| Short oblique at right, (1059,1040) via (1056,1047) to (1052,1058) | (1084,193), (1075,215), (1064,250) | Dark strip meets the broken flank below the projecting top corner. No independent upright with clear ends. An incision damaged by the break, an earlier stroke or the chipped facet itself can produce this. |
| End of long upper ray of *303 near (1029,1147) | Landmark at (1007,531) | Incised ray visible, then a narrow strip of clay before the edge around x = 1026. No unambiguous new mark next to it. |
| Lower diagonal close to the tip, (1008,1228) to (995,1243) | (941,788) to (901,836) | Follows a boundary of the damaged tip. The surface does not carry a clearly isolated incised quantity here. |

With 21 landmarks the horizontal and vertical RMS residuals are 5.6 and 8.3 preview pixels. To test apparent separation, start within ±7 pixels at the nearest grey value strictly below each threshold and flood-fill under that threshold with eight neighbours. At 110, 120, 125, 135, 145, 150 and 165 the three upper samples always join one field of at least 6,733 pixels. The two intact tally controls near (668,241) and (758,245) each remain below 940 pixels. But the known tally crossed by a seam also joins a larger field. Connection to a break cannot exclude a real incision. A first expectation that both lower samples always join failed at 120 (components 3 and 852 pixels) and 110. They join at all five higher settings. Do not read the lower trace as either a demonstrably separate stroke or a demonstrably empty break.

The [independent close placement](ADJACENCY.md) predicts a missing KA arc on the apparent face. The nominal centreline maps from (1024,542) past (1007,560), (999,583) and (998,595) to (1003,619). The two points at each end approach the break. For all four central points the darkest grey within ±8 pixels is at least 163 on an 8-bit scale, compared with at most 48 for four local controls on *303. This smooth-looking central strip weakens a specific restoration requiring a strong groove there. Slightly changing the registration takes it right off the face. Even the mapped y residual is as large as the test radius. This cannot decide direct contact.

## KH 7a, the disputed ten

The [colour preview](https://www.inscribercproject.com/models/thumbs/KH_007.PNG) spans about 1,050 pixels across the object. It shows face a only. Compare [III pp. 28–31](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=53), [C049's earlier checks](../../049/khcritic/LOCATORS.md) and [the known alternatives](../../049/khcritic/NOTES.md).

* On .5 the four upper uprights appear at approximately x = 689, 726, 767, 800. Below the seam are three clear uprights near x = 714, 742, 766 and a much weaker trace near x = 680. The upper row is above a dark surface split. The leftmost part of the lower row is in a damaged field. On .3 the individual short ten around x = 280–325, y = 335 has a more regular horizontal end, though also interrupted near the upper fracture.
* Using 8, 12 and 17 manual correspondences, the short ten at (608–639,1221) of the III drawing maps to x = 597–648 and y = 633–636. The largest RMS coordinate residual among those fits is 4.4 pixels. This position lies along the pale seam at the junction of three fractured regions. I cannot separate a deliberate horizontal from that feature on this preview. There is no defensible extra ten below it. An image that fails to isolate the first ten also has limited power to detect others.
* The extended arm of the preceding .5 figure ends at about (563,603). A full straight staff like the .3–4 comparators would pass towards (565,668). The first part of that route appears to be on clay before the fork of the seam, with no comparably strong upright. This corroborates the visually different arm ending in the drawing. Damage, omission, variation and a category distinction remain separate possible causes.
* The .5 end intersects another split. The beginning of .6 is damaged before the remaining B L₆. I see no linking sign that requires joining the tails. The reverse is untested by this view.

**Keep the published 18, 28, 38 alternatives.** The preview cannot independently certify even the isolated ten. That is a limitation on this witness, not positive evidence for a smaller count. An image of the three fragments before assembly, under lateral light from both directions across the .5 junction, is more discriminating. No reconstruction can reveal incisions carried entirely by lost clay.

## Controls

* KH 11, [III pp. 38–39](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=63). On this colour view a dark band occupies most of .1–2. A low-contrast lower staff and hook are visible near (560–600,300) after SU and the tally arrangement, but several quantities and the K L₂ region are too faint for independent recovery. Plain *303 near (590,411) on .3 has a much clearer curved lower ray and upright on a lighter surface. The right-hand .3 group touches a fracture that continues down left through .4. This view cannot isolate the underlying forms reported for .4–5. No physical basis here for changing the edition or asserting equal rates.
* KH 24, [III pp. 56–57](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=81). No preserved A626 here. This is a control for SU with an edge-adjacent count. The grey view shows SU with a large descending lower left stroke, then a bounded horizontal near (875,351) and two vertical grooves near (1006,264) and (1011,449), close to a chipped right edge. The upper one adjoins damage but both have discernible inner boundaries. This supports the edition's 12 without implying that equally damaged strokes on a different tablet must behave alike. The lower broken signs stay uncertain.

Both controls limit the force of a negative observation. The individual surface state and rendering determine whether a groove can be recognized. Neither supplies a lost mark to another object.
