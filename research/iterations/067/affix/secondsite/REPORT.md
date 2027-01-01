# HT 85a, HT 93 and HT 102 • the cost of a shared group

1 January 2027 UTC. [Initial rule](PLAN.md) • [conversion risks](BALANCE.md) • [ending test](NA.md) • [plate ledger](SOURCES.md) • [C065 accounting](../../../065/common/REPORT.md). Exposed evidence throughout. The calculations identify a consequence for a new roster. They cannot establish an exchange or decipher an ending.

**A 33 for PA₃-NI cannot be its own 12 at either one or half a unit per person.** If two disjoint 33s instead exhaust HT 85a in intact groups under one rate, PA₃-NI has to include DA-RI-DA in its batch. The scribe gives no such grouping. Both admissible groupings cut across the order on the tablet. A second reading records equal amounts under independent headings. It fits every preserved category and requires no officer authorized to represent other groups.

## Connected reading and competitors

* **HT 85a.1–6** A-DU · A638 · AB100/102 · / DA-RI-DA 12 PA₃-NI 12 / U-*325-ZA 6 DA-SI-*118 24 KU-*79-NI 5 TE-KE 3 DA-RE 4 / KU-RO 66. Functional gloss *A-DU account, doubled marker, human class, seven labels and counts, aggregate*. “Under A-DU, count twelve against DA-RI-DA, twelve against PA₃-NI, six under U-*325-ZA, twenty-four under DA-SI-*118, five under KU-*79-NI, three under TE-KE and four under DA-RE. Sixty-six altogether.” Human association follows the initial sign. The labels can be contingents, their representatives, activities or localities. They need not name the people counted.
* **HT 102.1–5** KA-PA / SA-RA₂ AB120 976 PA₃-NI A574 33[ / ]AB100/102 A574 33 DI-RI-NA ·/10 MA-*79? 3 WI? ·/10 I-KA 5 / KU-RO 1̣0̣60[. Gloss *KA-PA account, plain grain-class entry, two PA-marked grain entries, further entries, aggregate*. “Enter 976 against SA-RA₂, then 33[…] against PA₃-NI and 33 against the human category in the marked variety. Under DI-RI-NA enter 3 for MA-*79?, then WI? 10 and I-KA 5. Total 1060[…].” This particular reading counts only the second apparent ten. The arithmetic at par with exact 33 works just as well with DI-RI-NA 10, MA-*79? 3, WI? · I-KA 5. Keeping both tens requires 1070 at par before any extra fraction. All three stand or fall separately from linking the rosters.
* **HT 93a.1–9, b.1** [full consecutive rows and alternatives](../../../065/common/REPORT.md). “Under PA₃-NI-NA and the grain group, record A515 12, then DI-RI-NA with A502 43 J and KI-DI-NI 5 J H. Mark the A-SE and QA-QA-RU amounts of 2̣6 JE and 5, with 20 against SA-RA₂ between. Register the human-sign entry with I at 6, DE-JU-KU 1 J, O-TI-? 3, DA-RI-DA with A406 2, and A343 2. Return to PA₃-NI-NA[…] …PA-SE-JA 20, human category 10 F[, …KA 4. Reverse […]1̣65 H KI-RO[…].” Counting the two 2s as DA-RI-DA's share assumes one subject governs both entries. Even granting common goods and periods, 2 or 4 for twelve would give ⅙ or ⅓ each. PA₃-NI at 33 for twelve needs 2¾, at least 16½ or 8¼ times those rates. A406, A343 and A574 give no common measure by themselves. Assigning the opening 12 to PA₃-NI solely to match HT 85 ignores the longer word and intervening signs.

In the strongest transfer story a clerk prepares two batches of marked grain against 66 workers and puts PA₃-NI in charge of one. In another, the same 66 receive two half-unit rounds. In a third the clerk records both legs of one 33-unit handover, one entry for the source and another for the destination. Summing both now requires a turnover total. A strictly redundant restatement counted once makes a different numerical prediction below. Each story imports identities, timing and custody. Reversing an issue into collection changes none of the amounts. The two directions have explicit stock witnesses in [formal.py](formal.py), starting at 1060 and ending at 0 or 2120. These are abstract stocks, without assigning capacity to a room.

## Who must be together?

[Exhaustive enumeration](panels.json) and [blocked projections](proof/results.json) take the first batch to include PA₃-NI. Only two unordered partitions work.

| With DA-RI-DA 12 and PA₃-NI 12 | With DA-SI-*118 24 |
|---|---|
| U-*325-ZA 6 and TE-KE 3 | KU-*79-NI 5 and DA-RE 4 |
| KU-*79-NI 5 and DA-RE 4 | U-*325-ZA 6 and TE-KE 3 |

No written interval gives 33. At least three changes of batch are necessary. A consecutive cut splits the 24 after 3. Allow arbitrary integer splits and the two batches have 136,612 oriented allocations treating people within each row as exchangeable. Exactly 840 place all PA₃-NI and none of DA-RI-DA in the first. Minimizing divided rows and then people in the smaller part forces a 3/21 division of the 24, either way round. These are logical possibilities, without probability weights.

If the first quantity X continues, k people at a common rate must receive **X = 33k/(66−k)**. At k = 34 this already reaches 35 + 1/16. At k = 36 the first intact batch containing PA₃-NI without DA-RI-DA requires 39 + 3/5. Even if the total after 1060 or 1070 can add a proper fraction, the at-par exhaustive closures with either, both or neither apparent ten admit only k = 33. A physical positive proper fraction alone after the first 33 defeats the uniform disjoint distribution regardless of the unit. Longer losses, unequal periods, different rates or independently chosen groups remain open.

## A second constraint from the neighboring accounts

Assume the high 165 H on HT 93 covers the front, the same H cancels and one rate r converts A574 into the total's unit on both tablets. Other counted entries can inherit that rate. With 26 JE and 5 explicitly marked and both twos counted, r must exceed one and **128 + 31r < 165** even dropping every positive tail. Omitting both twos still gives r < 41/31 for r ≥ 1. HT 102 with only one charge and the entire remaining 28 at the favorable rate then gives less than 976 + 62 × 41/31 = 1058, even granting an extra proper marked fraction. A literal duplicate with exact 33 needs more than 103/31 unobserved plain units even there, more than 347/31 with both twos. Any r ≤ 1 fails directly. At par at least 23 extra units are needed. Relax the uncertain 26 to 16 and free the fractions, and [scales.py](scales.py) reconstructs r = 56/33, J = ¼, E = 167/1792, F = 1/32 for one exact charge with both tens at 1060. This abandons the following J constraint.

All 210 high-26 two-charge rescues in [C065](../../../065/contra/SCALES.md) require strictly positive proper continuations after 33. **None give integer populations under the uniform disjoint model.** The [recalculation](scales.json) also finds 16 such solutions at low 16. A further 164 one-charge trials at low 16 have a positive tail, so none can be a literal repetition of the exact second 33. Counts are of scope choices under two charts.

### A narrower escape without fixing E or F

Transfer J = ½ from additive HT 104, keep both twos, both exact 33s, high 26 and additive proper JE. Write R = r−1 and Y for extra conversion on the other amounts on 93. At par 159 + 4J + E + F + H falls short of 165 H. The necessary equations become

    31½ R + rE + F + Y = 4                    0 ≤ Y ≤ 132 R
    1050 + 10t + (66 + b)R = T               0 ≤ b ≤ 8 + 10t

Here t counts apparent tens accepted as quantities, b covers inherited amounts among 3, 5 and those tens. The 132 cap exceeds 128 + 3J + F + H. With 0 < E < ½ and 0 < F < 1, one gets 5/328 < R < 8/63. Thus 66R > 1. No positive proper tail can absorb that increment alone. At t = 0 even 74R cannot reach ten. Only **1070 with exactly one ten** survives for T in [1060,1061) or [1070,1071). Its tail must be below ⅔.

Now R ≥ 5/42, so **rE + F + Y ≤ ¼**, E < 21/94 and b > 12¾. Hence the counted ten and at least one of 3 or 5 must inherit A574. No additional amount of three or more can inherit on HT 93. E = ¼ fails, as does F ≥ ⅛ with E ≥ F. Six exact choices remain projected onto the four trailing roles of HT 102, with marked totals 79, 81 or 84 and either ten. [Witnesses](conditional.json) take Y = 0. For example r = 47/42, E = 7/47, F = 1/12 and 18 inherited give 1070. A separate example gives 1070 + ⅓. Freeing J alone admits 1060 at r = 42/37, J = ⅓, E = 13/48, F = ⅛, both tens omitted and 3 and 5 marked.

The [SMT relaxation](conditional.py) uses X = rE and Z = bR. Since r > 0, every original account maps into these inequalities. Infeasibility transfers. Feasibility requires discrete scope reconstruction, which the script performs for the six choices. Individual satisfiable relaxation probes and deletion witnesses only validate their named clauses.

**Next discriminator.** Check the first 33 for a surviving fractional stroke and seek a roster with PA₃-NI separated from DA-RI-DA by an independently fixed subgroup total. Either a positive proper continuation alone or a fixed separation defeats a different part of the identification. Independent E ≥ 21/94, a secure 1060 with no further whole ten or exclusion of marked inheritance at the counted ten would each break the high joint branch. Without a physical tie, direction and identity remain open.

Run `python3 -B research/iterations/067/affix/secondsite/check.py`. The two Z3 suites check 94 cases, 49 reduced conflicts and 309 deletion witnesses. Further checks regenerate every census, the exact conversion witnesses, partitions and independent polynomial counts.
