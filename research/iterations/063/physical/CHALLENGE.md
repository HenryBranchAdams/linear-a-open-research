# Two strokes that look joined

31 December 2026 UTC. **Of two further strict predictions of SU, both succeed, each in a different spelling in Knossos.** With weaker joins admitted, five positions out of twelve are wrong. Three of those five are ZE. A separate attempt to identify RI from the third outline fails to recover any of the three RI positions. These are the results of [one reading](Q_CALLS.md) at `0be0b2c`. Separate calls by any other reader of these images are replications of the measurement on the same ancient material.

[Protocol](CHALLENGE_PLAN.md) · [secondary test](SECONDARY.md) · [key commitment](CHALLENGE_MASK.md) · [position calls](q_calls.tsv) · [identity and scoring key](q_identification.tsv)

## First contour

* [KN Ai 739.1](https://liber.cnr.it/tablet/view/2503), Q30 position 2. Short upper bars seem joined to the right, directly below the edge, with a separate low foot above a ruling. The right join is less even than on the other correct call. LiBER attributes it to 207 **with a question mark**, DĀMOS gives 207.
* [KN Sg 888 + 978](https://liber.cnr.it/tablet/view/517), Q34 position 3. High bars clearly meet a short right vertical, which projects beyond them. The tall left shaft has a low curved foot. No assigned hand. The two strict successes have different spellings. Neither survives a requirement for an unqualified hand in both editions. Distinct scribes cannot be claimed here.
* The five P calls on SU at Q07.2, Q19.7, Q33.2, Q35.2 and Q45.3 include one exact repeated spelling in MY Au 102 and Au 657, attributed to 52 and 62. For the other three, hand 140, hand 61 and unassigned respectively. None establishes a new word in A. Position numbers here count prefix signs, excluding dividers. For Q19, six signs precede the divider. For Q33 the relevant row follows .7 vacant. Both counts were insecure on the first pass.
* P misses ZE at Q01.1, Q17.1 and Q28.2 if taken to mean SU. Q01 shares a spelling with Q41, the secondary ZE hit. Q17 and Q28 share hand 1 in Pylos. The remaining P calls are NE at Q31.3 and TA at Q39.3. In MY Au 653.3 two uprights and bars can mimic the closed upper area, with the base obscured. At PY Eo 224.6 the crowded, partly fractured row makes both the angular return and ordinal uncertain. The scored positions are those originally supplied. No retrospective credit for a different sign in the vicinity.
* Z misses on ME at Q36.4 and DO at Q39.9. Neither is the ZE pattern sought. E correctly identifies ZE in [PY Fn 79.10](https://liber.cnr.it/tablet/view/4985) when projections above the lower foot are admitted. A single success does not license recoding the other calls. The apparent returns on [PY Fn 50.9](https://liber.cnr.it/tablet/view/4984), [Un 267.4](https://liber.cnr.it/tablet/view/5379) and [Vn 130.1](https://liber.cnr.it/tablet/view/5410) stay P. The first of these lies next to a fracture, the last against a curved upper boundary.

|Site|Tablets and positions|SU by code|ZE by code|Other R or P calls|
|---|---|---|---|---|
|KN|15, 72|2 R, 1 P, 2 U|none|none|
|MY|12, 59|4 P|none|1 P|
|PY|18, 188|none|3 P, 1 E, 3 U|1 P|

All 45 rows combined give 319 positions, 113 unreadable. The 9 SU positions have 8 spellings. Strict recovery is 2/9 overall, 2/7 on readable positions. R plus P recovers 7/9 across six spellings with 7/12 of the calls correct. There are seven ZE positions in six spellings. A predictions at the R or P positions fail 12/12, with 11 of 19 actual A readable. Site is **completely confounded** for SU versus ZE in this second sample. The first Pylos sample has both readings if LiBER is followed on [PY An 192](PYLOS.md), which may have prompted the very test. No inference of site-independent discrimination is warranted.

## Third contour

|Independent test|Matches|Observed omissions and false calls|
|---|---:|---|
|L → RI, J → RA|0 L, 0/1 J|J calls WE at PY Es 648.4 position 4. The curved end near the rule is insufficient.|
|K → RI, H → RA|0 K, 2/2 H|H recovers KN Ai 739.1 position 1 and [KN Vc 205](https://liber.cnr.it/tablet/view/839) position 3. The latter may be over erasure. No H outside Knossos.|

All three RI in three spellings were readable and missed, two on one Pylos object and one at Mycenae. Of eleven RA in ten spellings, ten were readable. Two WA include only one readable position, on MY Ue 652. No L match means zero evidence for L against WA in this test. The contrast on the **local Linear A tablets** remains a within-script comparison.

## Identification, exposures and attrition

All 45 DĀMOS rows map to a unique LiBER tablet by site, base number and series after omitting subseries parentheses and a trailing dash. Prefixes on the first face agree on the letters under test. A vacant .0 does not count as .1. KN inventory numbers are missing in DĀMOS except for Q30. Five MY references to Nauplio face different Mycenae museum numbers and Q43 gives BE against MM. These are different catalogues. Q08, MY Go 610, has a same-catalogue conflict, NMA 7705 versus 7708. It was withheld before scoring. On Q11 MY Fo 101.6, flagged as overlapping another investigation, the entire three-sign prefix was unreadable, with no test sign. Removing it leaves 316 positions, 110 unreadable and no score change. Q08 removal alone removes four U including one A, with no correct or incorrect call removed.

A conservative registration check removes **every row with any U**. Of the remaining 25 objects and 140 positions, the two strict calls still succeed and R plus P now yields 5/8. Seven actual A remain. This condition selects easier surfaces and cannot repair every counting mistake. The H, J and E calls are unchanged. Only one Z remains, still wrong.

Run `python3 -B photos.py` for the offline assertions and optionally give the [DĀMOS input](MASK.md) as an extra argument for full re-selection, key hash, inventory, hand, word identity and position checks. Spelling IDs were assigned by order of first occurrence among evaluated positions and predictions in Q. The table omits full prefix spellings to protect other lexical tests.

Attribution follows [the first sample](PYLOS.md). The 46 photograph digests refer to LiBER images credited to the Hellenic Ministry of Culture (HOCRED). Pylos material also credits the Palace of Nestor Excavations and Emile Seraphis. A second photograph on Q26 also credits the PA-I-TO Epigraphic Project. DĀMOS text and metadata derivatives retain attribution to F. Aurora, University of Oslo and [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Resolve LiBER via `https://liber.cnr.it/tablet/view/ID` and DĀMOS via `https://damos.hf.uio.no/ID`. No photographs included.
