# Three source checks outside tablets

The largest change is on the Knossos ivory handle. An author report places the fractions on two surfaces, which limits what a single photograph or a magnitude comparison can establish. The Zakros and Phaistos checks independently improve object and reading control. None identifies an action together with its participants.

## KN Zg 58 needs two faces

The earlier [overview, pp. 40–42](https://ejournals.lib.uoc.gr/Ariadne/article/download/1841/1751/3474#page=14) describes six distinct marks in sequence after discussing face δ. CP-04 accordingly sought the six on δ. Kanta and Perna's [Madrid 2025 abstract, p. 57](https://blogs.uned.es/madridmycenaeancolloquium/wp-content/uploads/sites/601/2025/09/Book-of-abstracts.pdf#page=57) specifies **“four on face δ and two on face ε”**. The latter is a small end face. We checked the printed abstract itself. This corrects the earlier project description. It does not establish that the authors changed their reading.

The authors propose descending magnitude by comparison with other documents. The abstract gives no sign-by-sign transcription, numbered tracings, cross-edge orientation or independent argument for a common amount. Comparative ordering cannot by itself independently validate the values used to infer that ordering. The two surfaces are parts of one handle. The separate ivory ring, KN Zg 57, adds no second numerical observation. The prior project had already seen both objects. A targeted search for the Madrid presentation, *Anetaki II*, the two face identifiers and the authors' work in English and Greek did not recover a legible, ordered edition of both faces. This is an access result.

**Consequence.** Even granting six distinct values and known decreasing order within each face, only seven of the fifteen pairwise comparisons follow, six within δ and one within ε. Eight cross-face comparisons need a bridge. Two separate chains of four and two have 15 possible interleavings. A demonstrable δ-to-ε continuation of one descending list would select one. The placement alone proves neither continuity nor separate amounts.

**A prospective test without a direction assumption.** The [protocol](KNZG58_PROTOCOL.md) was frozen after learning the layout, before seeing any sign identities. It retains the twelve candidate signs and two restricted H assignments from Campaign 045. Conditional on four different signs on δ forming one proper additive fraction, exactly two of 495 unordered sets distinguish H = 1/7 and H = 1/9 by the below-one requirement. They do not require the presence of F in every case.

| Hypothetical set on δ | With H = 1/7 | With H = 1/9 |
|---|---:|---:|
| J, E, F, H | 57/56 | 71/72 |
| J, B, D, H | 106/105 | 44/45 |

For the remaining four-sign sets, both survive 485 and neither survives eight. No two-sign set distinguishes the H assignments by the sum rule alone. For one common six-sign amount, 22 of 924 sets separate the two assignments, 660 admit both, and 242 admit neither. These are counts of model cases. The [results](KNZG58_RESULTS.json) also distinguish two separate proper amounts, with and without excluding equality to a single sign. No listed set is an observed reading. For example, combining J, B, K, H with L2 and L3 would yield 431/420 versus 179/180, yet both face sums would lie below one for either H. An unproven join could manufacture an apparent rejection.

A different test uses the order of H and F, if both occur. They must be adjacent in the same descending sequence under either restricted inventory. A sign inserted between them would defeat both restricted models. If they fall on different faces, the order comparison requires the independently established join and direction. A list of denominations need not sum to a proper fraction. An additive expression need not follow a magnitude ordering. These are independent assumptions. No numerical value was selected and no unused ancient test was scored. See [calculation](check_kn.py).

## ZA Zb 3 at Epano Zakros

### Reading and physical scope

[GORILA IV, 112–113](https://lineara.xyz/papers/GORILA-Vol4.pdf#page=155) now supplies the missing plate for DQ-042-01. Page 112 has the two-line photograph and facsimile. Page 113 prints **32** after the logogram in the tabular version. Its normalized copy has three horizontal and two vertical strokes. The inscription continues to the right on the same physical line. A line break after the number in the inherited index must not be read as a separate register. Printed stops after DI-DI-KA-SE and A-SA-MU-NE are absent from that index. Line 2 has a doubtful second sign, a possible intervention at the third, and an apparatus note that the two signs read RE-PI cover a previous PI. The first group is unsafe as an unqualified parallel to a ritual formula. No mention of a participant's role follows from the apparatus. [GORILA V, 80](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=133) lists no correction to this inscription in the volume IV section.

[Best, pp. 9–10](https://www.talanta.nl/wp-content/uploads/2014/10/Best-9-16.pdf) separates two issues. One horizontal near the fracture could be damage. The lower vertical could be punctuation. On the new plate the uppermost horizontal meets the fracture area, so the damage question remains. Crossing both reading choices gives four combinations. The historical alternatives are 21, 22 and 32. A third ten plus a divider gives **31**, a logical sensitivity branch only, with no source endorsement claimed here.

**The lower vertical is nearly aligned with the upper one.** To test Best's literal midpoint argument we projected the upper stroke centre and the leading edge of the first DI to the disputed stroke's height, using the shaft of each adjacent DI in turn as the local vertical. Position zero is under the first unit and 0.5 is halfway to DI. [Recorded coordinates](ZA_SPACING.json) and [calculation](check_spacing.py) give these results.

| View | First DI axis | Second DI axis |
|---|---:|---:|
| GORILA photograph | 0.118 | 0.089 |
| GORILA facsimile | 0.087 | 0.137 |
| Brice drawing as reproduced by Best | 0.190 | 0.115 |

All six projections remain below 0.44 if each projected horizontal coordinate is shifted independently by up to four viewport pixels. This is a sensitivity choice for the specified endpoints, not a measurement-error estimate. The views were selected and read retrospectively on the same carrier. The physical photo is halftoned. The alternative of measuring from the tens rather than the last unit changes the midpoint. Moreover the divider after A-SA-MU-NE is tucked under the left upright of the following A in the GORILA facsimile. Vertical alignment therefore cannot rule out punctuation. The evidence weakens one literal rationale for 21 while leaving both historical challenges open. It would take clear surface imaging or a demonstrated convention for marks following numerals to go further.

**Excavation record.** The [initial Greek account, pp. 137–139, figs. 169–172](https://www.archetai.gr/images/pdfs/ergon/Publ_ERGON_1965.pdf#page=141) identifies a two-line inscription between the handles and describes eight large pithoi. The detailed [excavation report by N. Platon, p. 222](https://www.archetai.gr/images/pdfs/praktika/Publ_PRAKTIKA_1965.pdf#page=241) and [plate 248α–β](https://www.archetai.gr/images/pdfs/praktika/Publ_PRAKTIKA_1965.pdf#page=538) distinguish six large and two other pithoi in Θ. The vessel with seven encircling impressed bands bears the inscription. The two reports count 25 and 26 signs respectively and describe one find. The more detailed account mentions bones in unspecified vessels. It supplies no explicit tie to the inscribed vessel. The farm installation, the unassigned finds and the room total cannot independently determine its contents or which vessels the writing covered.

### A bounded check of the large-unit proposal

[Younger, archived commentary at ZA Zb 3](https://web.archive.org/web/20240109172456/http://people.ku.edu/~jyounger/LinearA/misctexts.html) considers a 28.8 L unit and a profile volume over 1,000 L at about 170 cm height. At the edition's 32, that calibration requires **921.6 L**. [Stronk, pp. 85–87](https://www.talanta.nl/wp-content/uploads/2014/10/Stronk-85-87.pdf), reports approximately 150 cm height and 85 cm maximum width. If these dimensions bound the object and the width is a maximum horizontal diameter, even the enclosing circular cylinder holds only 851 L. At 150 cm the ideal cylinder would need at least 88.45 cm diameter. Rounding, taper and wall thickness matter. The 170 cm alternative at 85 cm permits a 965 L cylinder, so the cylinder alone cannot settle that alternative.

We therefore extracted the **inside** edge of the black right-hand section of Stronk's p. 85 sketch. The [native profile data](PROFILE.csv) and [calculation](check_za.py) integrate circular disks through 222 rows. These are tests of the drawing with a chosen scale, without a separately measured fill level.

| Assumed height, uniform scale | Inside to lip | Graphic sensitivity | Outside over same rows | Implied maximum right-side diameter |
|---|---:|---:|---:|---:|
| 150 cm | 510 L | 469–547 L | 668 L | 86.5 cm |
| 170 cm | 743 L | 682–796 L | 972 L | 98.1 cm |

None of the 243 inside-edge variants at either height holds 921.6 L. This constrains **32 units of 28.8 L in this one vessel** under the stated profile assumptions, even with partial filling. It cannot exclude 21 or 22 such units at 170 cm. At 150 cm even 21 units require 604.8 L, above the drawing variants but within Stronk's published 556 L ±11% range. Those estimates must remain distinct.

The illustration itself is asymmetric. At 170 cm, reflecting the left exterior and subtracting the right wall thickness yields about 1,153 L, but would imply about 119 cm outer width. This is a sensitivity counterexample to treating the drawing as a faithful survey. Uniform scaling to 170 cm also changes diameter. Holding outer width at 85 cm instead gives about 558 L inside at 170 cm. We cannot identify Younger's exact profile input or algorithm. The estimates do not replace a physical measurement. [Notti 2025](https://apeiron.iulm.it/handle/10808/68127) remains abstract-level here. Its proposed unit has not been converted into an invented measured capacity. An independently scaled reconstruction of the cutaway and actual limits of restoration would directly test this result.

## PH Wg 45 is unsafe as a lexical witness

The previously missing [GORILA II plate, p. 96](https://lineara.xyz/papers/GORILA-Vol2.pdf#page=156) shows one photograph and one facsimile under PH Wc 45, HM 1535. There is no separate reverse photograph or normalized transcription for this item. The editors explain on [p. lx](https://lineara.xyz/papers/GORILA-Vol2.pdf#page=60) that they deliberately withheld transcriptions for PH Wc 44–47 because these would mislead. Their [p. xix](https://lineara.xyz/papers/GORILA-Vol2.pdf#page=19) explicitly links retention of 42–46 to their publication policy for Vano 25. Inclusion does not settle script membership.

The [concordance, p. lvii](https://lineara.xyz/papers/GORILA-Vol2.pdf#page=57) prevents an easy false join. Both objects come from the same room and year. [GORILA V, 111](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=164) confirms the two museum identities. No correction to PH Wc 45 was seen in the [volume II corrigenda, pp. 76–77](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=129).

| Vano 25, 1955 | Pugliese Carratelli 1958 | Raison–Pope 1977 | GORILA II | Later catalogue |
|---|---|---|---|---|
| HM 1534 | 38 | PH W 45 | PH Wb 36 | PH Wg 36 |
| HM 1535 | 39 | blank in concordance | PH Wc 45 | PH Wg 45 |

[Pugliese Carratelli, *Nuove epigrafi minoiche di Festo*, p. 377, nos. 38–39](https://www.academia.edu/35642052/Annuario_della_Scuola_Archeologica_di_Atene_e_delle_Missioni_Italiane_in_Oriente_vol_35_36_1957_1958_1958_) describes the possible cord groove on **1534**. His three possible hieroglyphic identifications for **1535** are tentative and photograph-based. [Hallager 1990, p. 121 and n. 3](https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%205%20%281990%29.%20Aegean%20Seals%2C%20Sealings%20and%20Administration/Hallager.pdf#page=1) reports an object imprint on the reverse of PH Wc 45, proposes the Wb class at that stage and does not identify what made the imprint. Hallager 1996 II p. 7 remains uninspected. The later Wg labels are from the inherited catalogue crosswalk. A [SigLA-derived record](https://lineara.eu/documents/PH-Wc-45/) lists all three marks as unidentified, still under the older Wc number. The frozen E-TA₂-QE row should be quarantined from secure lexical comparisons. The archived Younger page marks every element doubtful. No independently identified substrate, signing stage or party was recovered. A secure inscription reading and exact counterpart are still needed for DQ-042-03.
