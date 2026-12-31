# Pairs before comparing quantities

31 December 2026 UTC. Following the [registered design](A_PLAN.md) at `4f42cfc`, [extraction](a_select.py) gives [418 pairs](a_mask.tsv) with one or more common multi-sign labels when the two operating cues are allowed. [Counts](a_counts.json) cover the whole screen, including 25,088 eligible same-site comparisons after exclusions and removal of pairs with a shared component number. The 420 records are indexed surfaces, and the pairing unit is two indexed surfaces with no recognized overlap in their catalogue numbers. Editorial identifiers such as PEWs and KNsceau may lack a number and the support field can be misleading. No new candidate numbers were displayed by this screen. The index and earlier analyses are public. TI and other examples in prior reports remain retrospective.

The TSV records all masked matches, including the operator control. A slot entry is a sequence of six colon-delimited fields. They give the shared sign group, paired zero-based label and subsequent quantity offsets, a terminal single sign or dash, flags, additional nonshared labels on the left, and those on the right. Flags U and M distinguish a unique quantity-associated slot per face from multiples. D marks immediately preceding positions. S allows intervening groups. R would identify selective retention with the same initial label. No pair met the R criterion. The operator column displays matching quantity-associated KU-RO and KI-RO slots, with both treated like ordinary labels. A single shared slot without another distinct label earns no credit for multiple retention.

**Before looking up amounts, keep these decisions.**

* Shared distinct X and D, both quantities associated with D through the same terminal marker, only occur for HT 114a and 121. The known amounts differ. Both preserve KI-RI-TA₂ and SA-RA₂. Neither drops another party in that span. This is a template control.
* HT 102 and 93a share DI-RI-NA and SA-RA₂. They lack an exact matched slot under the rules. Audit why the letters alone do not suffice.
* Ten remaining pairs meet the two-detail rule below. Every entry has unknown units. These test whether the same signs recur with the same *written* amounts. They cannot establish commodity equivalence or a lossless account copy. Test equality, row order, reversal and order-preserving amounts in each. Exact indexed sign identity gives the initial forecasts. Document any later adjustment from a critical reading independently. Do not use the numbers to identify the linked rows.

|Left|Right|Shared slot labels|
|---|---|---|
|HT 10a|HT 85a|DA-RE, DA-RI-DA, U-*325-ZA|
|HT 10b|HT 7a|DA-RE, TA-NA-TI|
|HT 122a|HT 13|DA-SI-*118, TE-KI|
|HT 122a|HT 85a|DA-SI-*118, DA-RI-DA|
|HT 122a|HT 9a|PA-DE, *306-TU, *324-DI-RA|
|HT 122a|HT 9b|PA-DE, *306-TU, *324-DI-RA|
|HT 13|HT 85a|DA-SI-*118, KU-ZU-NI|
|ZA 15a|ZA 4a|*28B-NU-MA-RE, SI-PI-KI, QE-SI-ZU-E|
|ZA 15a|ZA 5b|*28B-NU-MA-RE, SI-PI-KI|
|ZA 4a|ZA 5b|*28B-NU-MA-RE, SI-PI-KI|

Physical repeats matter. The two HT 9 sides are one tablet. The three Zakros pairings reuse three records and the same two labels. A single apparent agreement in this selected family will not count as an independent role assignment.

Run `python3 -B research/iterations/063/physical/copy/a_select.py`. Mask SHA-256 `18084775a3e0c65d41fa3ac57bc610b2d808c7d88f224aa049539559304fe7e2`. Sound labels above were joined for human readability after sign matching. The source and rights follow the [archived reader](../../../049/reader/README.md).
