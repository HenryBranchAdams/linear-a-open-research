# Which dimensions follow a tablet to its other face?

31 December 2026 UTC. [Plan](FACE_PLAN.md) at a64101a. The
ARKH 4 discrepancy prompted this audit. The frozen [SigLA sequence
index](../../../base/corpus/sigla_sequences_2026-09-07.json) contains
802 entries. Pair entries differing only in terminal lowercase
`a` and `b`, then read the three dimensions in the metadata in
order. This is a check on duplicated fields, without assuming that
the two visible areas must be the same. In **122 pairs**, 117 match,
two omit the triplet, one disagrees in span only and two disagree
in thickness. No KH pair disagrees. Two discordances are at odds
with the corresponding editions. The third reflects the edition's
own distinction between pieces.

| Object | a in mm | b in mm | Source check |
|---|---|---|---|
| ARKH 4 | 76.5 × 75 × 12 | 55 × 101 × 12.5 | [GORILA III p. 12](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=37), HM 1670, gives 76.5 × [75] × 12. Both corresponding views have similar extents. The b metadata exactly repeat **both** entries of ARKH 3, HM 1675, [III p. 8](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=33). Use the p. 12 dimensions for ARKH 4. |
| HT Wc 3020 | 13 × 18 × 10 | 19 × 18 × 10 | [GORILA II p. 78](https://lineara.xyz/papers/GORILA-Vol2.pdf#page=138), HM 1348, prints a single triplet 19 × 18 × 10 next to the two views. Keep 19 for the reported width. |
| ZA 18 | 94 × 88 × 5 | 43 × 54 × 4 | [III pp. 190–191](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=215) prints separate sizes for the face a pieces including HM 1631 and the face b group of HM 1632 plus two fragments. Keep the published 94 × [88] × [5] and [43] × [54] × [4] for their own groups. A direct reflection of the preserved surfaces would be unjustified. |
| HT Zb 158, KN Za 10 | Missing | Missing | No comparison. |

Square brackets retain the qualification of extents in the printed
catalogue. The numerical replay does not restore them. The paired
test also misses whole-object values reused in place of the relevant
fragment size, uniform errors and unpaired objects. ARKH 1 is a clear
example. Both indexed faces carry 60 × 80 × 9.5 for the ensemble,
while [III p. 2](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=27)
reports the small upper right on a separately as [11] × [15] × 6.
It is this smaller piece which bears the initial A proposed for
ARKH 3a.

Run `python3 -B research/iterations/064/challenge/faces.py`.
[Results](faces.json) list all paired stems and same-site matching
triplets outside each discrepant pair. All corrections are local
interpretations of dimensions. The frozen input remains unchanged.
