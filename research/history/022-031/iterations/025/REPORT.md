# Iteration 25 — Shared cohorts and the HT 86/95 contrast

Executed 15 October 2026, following iteration 24. Code: `code/entity_identity.py`. Results: `results/entity_cohorts_25.json`, `results/entity_cohort_followup_25.json` and `results/entity_object_null_25.json`.

**Provenance correction during execution:** recovered iteration-010 `CURRENT_STATE.md`, `DO_NOT_REUSE.md` and claim LA-H004 show that HT 86/95 was already the project's leading inspected cohort. Its six-label overlap, mixed differences and failure of a fixed conversion are **reproductions**, not new advances. This iteration adds the specified object-collapsed, Q-held-out null diagnostic and an exact permutation check of how little the constant 20:10 ratio can identify. Neither adds an independent semantic anchor.

## Question

Can distinctive overlap connect the same administrative entities across differently headed accounts? If so, do their quantities or headings distinguish an allocation, contribution, changed assessment, or another operation?

## Tests executed

1. Extracted exact, quantified, multi-sign labels from HT tablet faces, excluding KI-RO, KU-RO, PO-TO-KU-RO and SA-RA₂. The initial screen requires an immediately following amount, allowing dividers/newlines; it does not infer omitted commodities or join faces.
2. Compared nine source-selected pairs, including connected physical faces as controls. Ran 1,000 degree-preserving bipartite randomizations per branch. Every face's label count and every label's face frequency remain fixed. The broad branch contains **95 faces, 249 labels, 325 incidences**; a raw-flag exclusion branch contains **75 faces, 190 labels, 251 incidences**.
3. Ranked all face pairs descriptively. This selected HT 95a/b and the linked HT 86a cohort for a follow-up. Retrieved and visually checked GORILA I pp. 135 and 155, retaining their apparatus. Added explicit commodity-mediated entries for this source-backed follow-up, because a label followed by a grain logogram must not disappear from a member set.
4. Reproduced exact quantity ratios, differences, sums and order inversions; enumerated all 120 label assignments for the five-member HT 86a/95b comparison. Tested an explicit hypothetical QA-/QE- merger only as a sensitivity branch.
5. After recovering the earlier project state, collapsed faces to physical objects, added explicit commodity-mediated labels throughout the HT subset, withheld both Q forms, and reran 1,000 degree-preserving null samples, recording both the target overlap and the maximum overlap of any object pair. This prevents duplicate faces from supplying extra independent evidence and controls a globally selected high-overlap pair.

## Reproduction: a linked cohort survives, a unique transaction does not

HT 95's two faces contain the **same six readable quantified labels**, with different headings. Five recur exactly on HT 86a, where a horizontal line divides two headed blocks with different grain compounds. This reproduces the cohort evidence already retained in iteration 010 and LA-H004. Nakassis–Pluta and earlier studies also discuss it. [S1–S3]

| Label | HT 95a: DA-DU-MA-TA, GRA | HT 95b: A-DU | HT 86a amount and block |
|---|---:|---:|---|
| DA-ME | 10 | 10 | 20, A-DU / GRA+B block |
| MI-NU-TE | 10 | 10 | 20, same block; final-sign apparatus retained |
| SA-RU | 20 | 10 | 20, A-KA-RU / GRA+K+L block |
| KU-NI-SU | 10 | 10 | 20, same block |
| DI-DE-RU | 10 | 10 | 20, same block |
| QE-RA₂-U | 7 | 10 | No exact match; QA-RA₂-WA has 10 in the A-KA-RU block |

The grain compounds are conventional digital labels for distinct graphic forms, not independent proof of grain quality, a conversion rate or a common unit across accounts. HT 95b has a difficult unquantified sign at line 2, with multiple proposed glyph readings in the edition. We do not fill this with GRA to manufacture secure same-commodity scope. GORILA also records writing over erasures on HT 95a; the frozen export does not carry all those annotations.

### Exact model checks

- **Unchanged allocation to each label on both HT 95 faces fails.** Four are unchanged, SA-RU rises by 10 from b to a, and QE-RA₂-U falls by 3. “Rises” here describes subtraction of printed values, not historical order.
- **A single multiplier applied to the whole six-member HT 95 cohort fails.** Ratios a/b are 1, 1, 2, 1, 1 and 7/10.
- **A universally componentwise deficit or fulfillment relationship between the two HT 95 faces fails in both directions.** SA-RU is larger on a, whereas QE-RA₂-U is larger on b. Neither vector is everywhere less than or equal to the other. This excludes a simple “same unit, same scope, one face is the fulfilled subset of the other for every entry” model; it does not exclude account corrections or changes of scope.
- **HT 86a is exactly twice HT 95b for the five exact shared labels.** This survives all **120/120** permutations of those labels because every amount in the former subset is 20 and every amount in the latter is 10. The ratio therefore adds no name-specific information. It is compatible with different measures, classes, occasions or account sizes; it identifies none of them.
- **Merging QA-RA₂-WA with QE-RA₂-U would break that uniform factor.** The added ratio would be 1. The strings are not merged in the main analysis.
- **Whole-face sums are 110, 67 and 60** for HT 86a, HT 95a and HT 95b. These are calculated sums of visible listed amounts, not ancient written totals or proof of a common commodity scope. No useful subtraction construction follows from 67−60=7.
- HT 95a/b differ by two order inversions among 15 possible label pairs; the five shared labels on HT 86a/95b differ by five of ten pairs. The cohort recurs without one rigid universal order.

The componentwise test is more discriminating than the aggregate total: the two opposite-signed differences make a universal “all entries on one side are the outstanding/fulfilled portion of the other” reading untenable under unchanged units and scope. This is the inherited LA-H004 restriction reproduced, not a fresh rejection.

## Additional test: packet distinctiveness after withholding the Q forms

The commodity-aware screen was rebuilt at the **physical-object** level: HT 95a/b are one object, as are HT 86a/b. QE-RA₂-U and QA-RA₂-WA were removed globally before analysis. The retained HT 86 and HT 95 sets are then exactly the same five labels. In **96 objects / 286 labels / 360 incidences**, their five-label overlap is also the observed maximum of any object pair.

| Null diagnostic, 1,000 samples | Five-label branch | Excluding MI-NU-TE as a source sensitivity |
|---|---:|---:|
| Shared target labels | 5 | 4 |
| Randomized target pair at least this high | 0 | 0 |
| Any randomized object pair at least this high | 1 | 4 |
| Plus-one global tail fraction | 2/1001 | 5/1001 |

The sensitivity removes MI-NU-TE because GORILA's final-sign note is not represented in the raw export. It leaves 95 objects, 285 labels and 357 incidences. These results distinguish this packet from ordinary frequency-driven overlap under the specified null. They do **not** show that the labels name individual people, that the Q forms are identical, or that either heading specifies a transaction. Archive-specific institutional clustering could itself produce such distinctive sets. The null preserves degree distributions, not all archaeological or scribal relationships; the tail fractions are descriptive diagnostics rather than probabilities of decipherment.

The fixed 20:10 quantity test supplies a complementary negative result: all 120 label permutations preserve the ratio. Distinctive **co-membership**, rather than this constant numerical ratio, is doing the identity-related work. The prior project had already recognized the packet; this test makes the source of its apparent strength more explicit.

## What the original name-list candidates yielded

| Pair | Exact quantified member overlap | Interpretation limit |
|---|---|---|
| HT 87 / HT 117b | DI-KI-SE only; one of six versus two indexed members | Shared headings independently connect the accounts, but this is not a repeated multi-person cohort. |
| HT 88 / HT 117a | KU-PA₃-NU only | The repeated frequent label contributes less evidence than a distinctive set. |
| HT 1 / HT 117a | KU-PA₃-NU only | 109 versus 1 does not identify days absent, people owed, or goods supplied. |
| HT 85b / HT 97a | MA-DI only | Personal-name-type plausibility does not identify a direction. |
| HT 85a / HT 122a | DA-RI-DA and DA-SI-*118 under exact matching | Other proposed variant pairs are not silently merged. |
| HT 85a / HT 85b; HT 117a / HT 117b | Zero member overlap | Physical relation can exist without overlapping members; absence of overlap is not evidence of unrelated accounts. |
| HT 88 / HT 94b | Zero member overlap | A shared KI-RO heading does not require identical members. |

The randomization is a descriptive diagnostic, not confirmatory significance testing. For example, the HT 87/117b overlap tail is roughly 0.03 in either branch, but this pair was already noticed in prior research; nine targeted comparisons, source dependence and imperfect exchangeability preclude a discovery claim from that number. Preserved margins are verified by assertions; mixing and connectedness of the sampling space were not proven. All histograms and seeds are retained.

HT 9a/b and HT 95a/b each share six exact labels in the initial screen. HT 9 was a positive control; HT 95 became the follow-up because its complete six-member match provides a better identity test than the original singleton bridges. HT 86b is a palimpsest fragment; it is not an independent replication.

## Verdict

**Retain the HT 86/95 set as the already established administrative-cohort lead. Do not promote its labels to six named men, or its headings to allocation/delivery/assessment verbs.** The same entities can be grouped under different people, offices, places, dates or categories. A changing heading therefore does not itself exclude personal or geographic heading types.

The previously rejected models remain rejected: unchanged amounts or a uniform scale factor across all six HT 95 members. The simple all-entry fulfillment/subset model also fails in both directions. At least one further distinction—scope, commodity/unit, occasion, account category, or a more complex operation—is required. No surviving distinction uniquely determines action and participant roles. No inherited claim is reopened by repeating its arithmetic.

## Next

Prioritize a source-led study of the HT 95b line-2 sign, the HT 86 grain compounds and the chronological/palimpsest relationship, then look for an independently typed heading in the same cohort. A third account with a different, securely identified commodity or institution could break the current equivalence. Require a prediction before fitting a new translation.

## Sources

- **S1:** Godart & Olivier, GORILA I, printed p. 135 (HT 86) and p. 155 (HT 95), normalized text, facsimile and apparatus. Publisher images and retrieval hashes in this iteration's `sources/` directory. [HT 86 publisher page](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=171&volume_number=21); [HT 95 publisher page](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=191&volume_number=21).
- **S2:** Nakassis & Pluta, “Linear A and Multidimensional Scaling,” in *METRON* (2003), pp. 339–340, especially nn. 27 and 36. [University of Texas scholarly repository PDF](https://sites.utexas.edu/scripts/files/2016/07/nakassis_pluta_1999.pdf). Those pages were rendered and visually read; p. 340 expressly distinguishes five shared words from six if the Q forms are identified. The filename year is not adopted as publication year. Their heading comparison is prior art; their grouping does not independently identify a transaction direction.
- **S3:** Carlo Consani (2002), Collectanea Philologica 4, pp. 15–25. [Publisher/repository scan](https://bazhum.muzhp.pl/media/files/Collectanea_Philologica/Collectanea_Philologica-r2002-t4/Collectanea_Philologica-r2002-t4-s15-25/Collectanea_Philologica-r2002-t4-s15-25.pdf). Search-indexed passages demonstrate prior discussion of both tablets and competing prepositions; live retrieval returned 403, so this source is used for priority/context, not new epigraphic confirmation.
- **S4:** Frozen discovery index, with exact checksum and machine-readable outputs. All quantitative analysis above is newly executed against that input and checked against S1 where expressly stated.
