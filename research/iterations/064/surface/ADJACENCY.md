# Can the surfaces of KH 22 and KH 41 meet?

31 December 2026 UTC. [Prior criteria](PLAN.md). The pair had already been selected. I used drawings and glyphs before seeing the other investigation's registration. I did not use a proposed quantity, rate or target result in placing the pieces.

**No secure join. The viable order is KH 22 on the left, KH 41 on the right.** A closed, nearly symmetric KA on KH 41 would encounter apparently unmarked clay at one close registration. Its left arc need not be on KH 22 under other plausible placements. The second line is the stronger adverse test. The first has no matching incision across the break. A common tablet with missing clay remains possible, as do two different tablets. Preserve the lacunae.

## Physical and textual ledger

The primary print source is L. Godart and J.-P. Olivier, [GORILA III, pp. xvii–xviii](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=18), [54–55](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=79), [68–69](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=93), with [V p. 78](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=131) and [V p. 105](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=158). See also E. Salgarella and S. Castellan, SigLA [KH 22](https://sigla.phis.me/document/KH%2022/) and [KH 41](https://sigla.phis.me/document/KH%2041/). Digitized tracings are derivative evidence.

| Physical question | KH 22 | KH 41 |
|---|---|---|
| Identity and history | Khania M. 22. Odos Katre 1973. MR IB. Hand 1 KH. No new join listed in these entries. | Khania M. 41. Same year, street and dating. V leaves hand blank. No join listed. |
| Surviving dimensions | [53] by [39] by 8 mm. | [28] by [35] by 9 mm. |
| Surface | Original almost level top. Hole 34 mm from **left break**. Oblique damage seam through first upper tally. Left and right converge to a damaged tip. Base lost. | Surviving curved top, original upper right corner and right edge. Upper left substantially chipped. Left side and base broken. |
| First line | Initial remains, ZA, divider, SU and seven strokes in two tiers, A626 (*303+E) before loss. III allows ]RẸ-ZA. **A626 over erasure**. The extra diagonal beside its upper rays is not tabulated as a figure. | Two short uprights near the chipped band and one below. III p. 69 qualifies the three in the continuous transcription **and** prints ]3̣ in the right tabulation. A recovered ‘3’ hides uncertainty both of reading and completeness. |
| Second line | ]SỊ then four units, *303 before loss. III p. 55 groups the four as two over two. The plain sign lacks the lower hook of A626. SigLA treats SI as secure. | ]KẠ-TA-RE. The tabular copy has RE[ and notes lower loss. The lower continuation can be missing despite original clay at right. SigLA removes the uncertainty on KA. |
| Other checks | No obvious ruling or shared incision. Grey shaded preview only, no colour comparison. | No obvious ruling. The halftone appears darker. No matched-light or calibrated colour comparison possible. |

**Correction, 1 January 2027.** The earlier review incorrectly described the right tabulation as empty on KH 41.1 and assigned five strokes to KH 22.2. On a second inspection of both transcriptions and the photographs, retain four in the latter row. See [the contact ledger](../challenge/CONTACTS.md). This correction changes neither the measured fit nor the uncertain orientations.

No paired reverse or fracture profiles were available. These drawings and photographs do not measure taper within the 1 mm difference of reported thickness. A split or recut top could upset the order test, but would require a different object history. With conventional orientation and one top on a rectangular face the two pieces cannot stack. KH 41's surviving right edge also prevents lateral continuation into KH 22 on its right.

The excavator's report I. A. Papapostolou, [Τα σφραγίσματα των Χανίων (1977), pp. 7–11, 15](https://www.archetai.gr/images/pdfs/bae/BAE_87.pdf#page=17) places most material in the 1973 rescue excavation at 10 Katre St. Printed p. 9 discusses roughly 10 m² of debris 40–70 cm thick. The objects were displaced, possibly from an upper floor, with tablets distributed through the debris. The assemblage was not immediately sealed. Pp. 10–11 allow further material outside the limits and estimate only 20–30 tablets from 80 fragments. Similar clay by document category and variable firing or burial colour do little to link this particular pair. The concentration justifies searching for joins. It supplies neither an in situ pair nor a shared account boundary. P. 15 compares holes on roundels and tablets. I have no first-hand inspection of the separate 1976 publication by Papapostolou, Godart and Olivier cited there.

**Hand test.** No secure shared phonogram occurs on these two surviving faces. KH 41's tallies appear shorter (about 11–18 drawing pixels against about 26–33 on KH 22). The upper short strokes are damaged. The following same-hand comparators use the III drawings with V's assignments for KH 22. KH 36 p. 64 has a curved right half with a vertical median in damaged KA. KH 41's corresponding upper vertical is barely if at all visible. KH 8 p. 32, KH 16 p. 46 and KH 60 p. 82 show a right-opening TA, with varying inclination or missing ends. KH 41's has particularly curved end strokes. KH 13 p. 42 has a RE with a through-going upright. On KH 41 the lower upright appears detached and the upper part is short. KA on KH 5 p. 24 (a different hand) exemplifies a *closed* form with oblique cross-strokes. These few comparisons give no defensible attribution for KH 41. Even a second hand would not force a second support.

## Same-scale drawing test

[marks.py](marks.py) uses sparse manually read points on the stippled edges of the 1232 × 1624 page images of III pp. 54 and 68. X increases right, Y down. The drawings span about 5.8–6.1 pixels per mm by the published dimensions. Use 5.9 only for approximate conversions. The right-hand tablet's top reference (873,679) starts at the height of (1077,1026) of KH 22 and can slide laterally. Compare −4 through +4 degrees in one-degree steps, drops of −6, 0, 6 or 12 pixels, and relative scales .97, 1 or 1.03. These are stresses on plausible top slope, rounded edge, cropping and print scale. Counts of poses have no probability interpretation.

For each pose, piecewise straight boundaries may first touch at the greatest horizontal difference at the combined breakpoints. The signed predictions below are in page pixels. Bounding-box clearance is a comparison of extrema even at different heights. It cannot by itself prove a collision.

| Distance | Level top at 1:1 | Range over 108 poses |
|---|---:|---:|
| Separation left elsewhere at first contact, maximum | 9.78 | 7.92 to 21.87 |
| First tier, KH 41 centre minus KH 22 centre in y | +1.00 | −6.58 to +14.49 |
| Second tier, same | −6.00 | −15.01 to +8.71 |
| Second written line, offset of upper strokes | +5.00 | −6.88 to +22.43 |
| Nearest upper stroke of KH 41 beyond disputed diagonal on KH 22 | 28.78 | 23.51 to 40.76 |
| Nearest extant KA stroke beyond *303 | 17.78 | 12.48 to 29.73 |
| If KA reaches x = 814 on its original drawing | −2.22 | −7.78 to +9.09 |

A close placement neither completes the upper-right trace as a single continuous stroke nor rules out other marks between. On the lower line a normal sign after *303 would be hard to place before a supplied full KA. Even the minimum local upper tally pitch, 14 px, exceeds every value in the final row. This is a scale comparison. A short thin stroke, vertical staggering, a narrower KA or a different graph need less space. Adding 4 mm makes even the last clearance exceed that pitch throughout. The limiting touch leaves appreciable gaps elsewhere and proves no mating of fracture surfaces.

**Stronger adverse test.** Suppose the lost left arc of KA roughly mirrors the observed right edge. Its centre on p. 68 is near (838,820), with vertical radius 22 and reference horizontal radius 24. At each integer degree along the left half, subtract the KH 22 right contour at the same height from the projected arc's x. A negative minimum puts some required groove on the KH 22 silhouette. The strict level reference gives −5.21 px (about 0.9 mm into the edge). In 87 of 108 poses it is negative at a sampled point, in 70 below −3 px. The predicted central stretch looks smooth in [the relief preview](RELIEF.md). This challenges the exact combination of orientation, shape, matching sides and surviving writable clay. Edge erosion alone can invalidate the last premise.

* At −3°, no drop and original scale, the arc clears by 1.65 px with vertical offsets +0.44, −6.67 and +6.41 px. A thinner left arc with horizontal radius 18 clears even at the reference placement. A broad radius of 30 intrudes at every tested placement.
* An extra lateral 1.2 mm also suffices across all poses for radius 24. The largest unsampled clearance error for the arc model is bounded by 0.36 px, from half a degree times the maximum scaled radius times the slope bound on signed horizontal distance. This ignores the much greater uncertainty in the markings, reconstructed sign and true edge.
* After these results the principal investigator supplied two approximate offsets and the [independent conversion of photograph to drawing](../challenge/REGISTRATION.md). [project.py](project.py) uses that study's page frames, without refitting the hypothetical KA. The resulting change of sign below is much smaller than the calibration errors for the ordinary arc. A fully qualified physical match is still needed.

| Map from KH 41 to KH 22 | Closest outline gap | Thin arc | Reference arc | Broad arc |
|---|---:|---:|---:|---:|
| Local translation +43.95, +0.75 mm | 1.67 | 3.48 | −2.06 | −7.71 |
| Local translation +44.64, +0.75 mm | 5.68 | 7.49 | +1.96 | −3.70 |
| Full similarity, photo least squares | 3.14 | 3.84 | −1.63 | −7.20 |
| Full similarity, photo noncrossing | 7.19 | 7.91 | +2.44 | −3.13 |

All entries are native drawing pixels. The printed halftone and the drawn margin differ even on one object. Positive gaps in the drawing with transferred contact in a photograph are compatible with this distinction.

## Is the hole evidence for a complete width?

[holes.tsv](holes.tsv) records 17 hole notices found in the dimensional captions of GORILA III pp. 22–100, by printed page. A zero means the editor places the hole at the break. Further holes on lost clay are unknown. The only unbracketed width here is **KH 11**, 82 mm, with five holes 36–44 mm from the left edge. This suggests a central band. It cannot establish a rule for one hole. On KH 6 p. 26 a hole is reported 23 mm from the right edge of an object at least 83 mm across. Twice 23 is already less than 83. A universal rule centring every recorded single hole on overall width fails if those measurements are used literally. A central hole plus others, or a different reference width on a strongly tapered object, would be different hypotheses.

KH 22's offset of 34 mm is measured from a **break**. At the reference contact, hole to right edge is about 36.8 mm (35.6–39.0 across poses). Imposing exact centring leaves 2.8 mm to the left of the break, rising to 6.8 mm with an extra 4 mm gap. The conjectured [KH 23 on that side](../../049/khcritic/LOCATORS.md) would add about 29 mm in a simple side-by-side placement. It could coexist with near adjacency on the right only by relaxing the midpoint convention, or by changing the geometry. That convention has no compelling basis here. A distinct second bore on either mating edge would be informative.

The next decisive check is a calibrated profile and surface continuation across **both** breaks, especially the lower face opposite *303 and the missing side of KA. An incompatible thickness profile or surviving original edge defeats direct contact. A fitting three-dimensional fracture with a continuous stylus track would justify reassessing the readings. Neither an aligned top nor a fitted total can substitute for it.

Run `python3 -B research/iterations/064/surface/check.py` from the repository root. All default checks are offline and use only the standard library.
