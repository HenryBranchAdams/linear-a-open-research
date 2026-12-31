# Masked forecast for r054

I predict **u018** for the first nominal ID at X, with **u078** the main alternative. I would stop after one ID. I cannot predict the attached question marks, length, further tokens, or meaning. These are conditional counts over visible pairs, without filling gaps or treating line ends as evidence of termination.

The target row is withheld entirely from counts. For the main comparison I remove peripheral question marks on IDs and numerals while preserving bare gaps and separators. The last two tokens, `u136 4`, match only r008 (`?u136 4 u018 u001? ? ?`). No longer contiguous suffix occurs. The final `4` alone already yields the same top guess. If required to copy two IDs I would choose `u018 u001`, but the second rests on that one marked example.

| Conditioning context | u018 | u078 | Other IDs |
|---|---:|---:|---:|
| All 422 nominal IDs | 34 | 17 | u128 is second overall at 31 |
| Any numeral, 90 following IDs across 109 nonfinal positions | 15 | 7 | u016 occurs 6 times |
| 4, 10 following IDs | 4 | 2 | u016, u059, u005 and u068 once each |
| 4 without r008, 9 following IDs | 3 | 2 | Same four singletons |

Both u078 examples are in r076. Each u018 example is in a separate record. After removing r008, I still predict **u018** on the one-token context. Among rows ending a comparison window at 4, r052 has the longest shared ordered subsequence (`u106 … u171 … u039 … 4`) and continues `u018? ?`. The intervening IDs and numeral differ. This parallel is descriptive and already included in the counts. Removing r052 instead also leaves 3/9 vs 2/9 and retains the r008 match. Removing both leaves a 2–2 tie by occurrence.

The four continuations after normalized `4 u018` are `u001?` in r008, `u128` in r048, a gap in r052, and `u026` in r056. No second ID repeats. No independent support for u001 remains here after excluding r008.

**Sensitivity.** If both the numeral and the following ID must be unmarked, the two-token cue never matches literally. Of five unmarked nonfinal 4s, three have an unmarked following ID. These favor u078 twice against u018 once. Without r008 both survivors give u078 in r076. The unmarked post-numeral baseline also leads with u078 (6 of 28 eligible IDs). The forecast depends on how marked tokens are treated. Even a first-ID hit would agree with the normalized frequency baseline.
