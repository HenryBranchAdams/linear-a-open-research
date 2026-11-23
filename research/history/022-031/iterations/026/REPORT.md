# Iteration 26 — TI occurrence audit and bare-base candidates

Executed 15 October 2026. Input: iteration 21's TI ideogram warning and frozen `data/discovery_snapshot.json`. Code: `python code/ti_morphology.py`. Results: `results/ti_distribution.json` and `results/ti_validation.json`.

Novelty checked against the recovered `context/DO_NOT_REUSE.md`: LA-H021 already rejects selecting HT 104's segmentation from its total. That result is inherited here. The new work is the exhaustive snapshot/raw alignment, candidate denominator, targeted JA-KU source check and PH 31 damage correction. LA-H025–027's TA-NA identity and coverage cautions remain in force.

## Question

Does the corpus provide independently checkable base / base-plus-TI pairs beyond the disputed HT 104 examples, once separate signs, compounds, sequence endings and damage are kept apart?

## Test executed

Scanned all 1,721 snapshot records, retaining the original token index, raw Unicode signs, codepoints, adjacent tokens, support and site. Matched the literal TI component only, not accidental text substrings. Compared every multi-sign final-TI group with an independently indexed shorter group; required exact raw-sign identity after removing the final encoded TI. A raw marker, unresolved private-use character or question/bracket flag excludes the strict digital branch. One-sign bare groups are inventoried but not accepted as strong lexical-base evidence: they can be abbreviations or logograms.

This is a **discovery of graphic candidates**, not a rule for ancient segmentation. `DA-KU-SE-NE-TI` remains compatible with `DA-KU-SE-NE TI`. The digital hyphen cannot decide between these parses.

Downloaded and visually inspected GORILA I photographs/facsimiles and normalized apparatus for HT 118, PH(?)31, MA 2, KN 1 and HT 39. Re-fetched SigLA's annotated sign pages for these and HT 103, HT 104 and HT 20. Sources are retained under `sources/ti/`, with exact URLs and hashes. HT 103/104's GORILA findings are inherited explicitly from iteration 21 rather than represented as a new reading of their numerals.

## Results

The scan contains **106 TI-bearing digital tokens in 90 records**:

| Digital category | No encoded damage flag | Damage/unresolved flag | Total |
|---|---:|---:|---:|
| TI alone | 5 | 7 | 12 |
| Explicit compound/ligature containing TI | 3 | 0 | 3 |
| Multi-sign sequence ending in TI | 33 | 16 | 49 |
| TI only in a nonfinal position | 34 | 8 | 42 |
| Total | 75 | 31 | 106 |

There are 42 distinct final-TI sequence types. Repeated TI within a group makes the count of separately encoded TI signs 111; the three compounds use their own encoded compound signs and are not added to that 111. All raw TI signs have matching transliterated TI components. The sole array-length mismatch is KNZg57b (10 raw tokens, no transliteration); it contains no TI. These are integrity checks, not guarantees of accurate epigraphy.

The three compounds are TI+A on HT 94a and HT 100, and TI+*412VAS on MA 10b. Among standalone examples, HT 119 and ZA 12a/b place unflagged TI before a number. These are useful controls against treating every TI occurrence as a suffix; no lexical meaning is inferred.

### Multi-sign bare-base audit

| Candidate | Digital evidence | Primary-source result | Disposition |
|---|---|---|---|
| DA-KU-SE-NE / DA-KU-SE-NE-TI | HT 103 / HT 104; one unflagged bare occurrence | The repeated sign string is supported; GORILA expressly permits ideographic TI on HT 104 | Retain graphical pair; neither affix nor role proved |
| JA-KU / JA-KU-TI | MA 2b / KN 1a | GORILA I pp.271/257 confirms JA-KU before 2 and JA-KU-TI above AB38 240; MA 2b also has separate TI entries | Retain new source-checked graphical pair; cross-site, different dated contexts, no common referent or role identified |
| RI-RU-MA / RI-RU-MA-TI | HT 118 / PH(?)31b appears raw-clean | **New source qualification:** GORILA p.319 .4 has a damaged left start; facsimile p.318 preserves only part of the first sign. SigLA reads RI, but the snapshot has omitted the damage qualification | Retain reading candidate; exclude from strict complete-pair branch |
| SA-MA / SA-MA-TI | Bare SA-MA repeated; HT 39 derived group raw-damaged | GORILA p.75 .3 likewise retains a broken left boundary | Exclude from strict branch; complete lexical boundary unresolved |
| QA-KI / QA-KI-TI | KNWb33 / SKOZc1 | Both are raw-damaged; not primary-verified in this pass | Exclude from strict branch |

These are all multi-sign-base matches under the stated digital-grouping rules. All one-sign matches, including KA/KA-TI with numerous KA sealings, remain in the JSON inventory but do not increase this table's evidentiary count. Seal impressions are not independent lexical paradigms.

**Negative controls passed:** HT 20 is PA-RO-SU, not PA-DA-SU; no exact bare PA-DA-SU or I-DU occurs in this snapshot. TA-NA-TI also has no exact bare TA-NA. Its comparison with TA-NA-TE would test a different alternation, not literal addition of TI.

## Verdict

The scan supplies **two source-supported graphical pairs without the newly identified PH 31 left-boundary qualification**, one inherited and one newly checked: DA-KU-SE-NE and JA-KU. It also finds a potentially useful RI-RU-MA comparison whose apparent cleanliness was overstated by the digital snapshot. None independently demonstrates suffixation, same-entity identity, an action, or a participant role.

This is not evidence that TI cannot be an affix. It prevents the stronger claim that a large verified inflectional paradigm already exists. The distinction between **raw-clean** and **edition-clean** is essential; three raw-clean matches must not be reported as three secure grammatical pairs.

## Next test

Iteration 27 compares the rate of shorter-base matches for TI with other final signs under matched opportunities, retains the PH 31 source sensitivity, and asks whether cross-context behavior favors an affix or an accounting marker. It uses the complete candidate denominator, not only the successful examples.

## Sources

- Godart & Olivier, GORILA I (1976), HT 118 pp.200–201: [scan236](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=236), [scan237](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=237).
- GORILA I, PH(?)31 pp.318–319: [scan354](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=354), [scan355](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=355).
- GORILA I, MA 2 pp.270–271: [scan306](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=306), [scan307](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=307).
- GORILA I, KN 1 pp.256–257: [scan292](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=292), [scan293](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=293).
- GORILA I, HT 39 pp.74–75: [scan110](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=110), [scan111](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=111).
- Salgarella & Castellan, SigLA: [HT 118](https://sigla.phis.me/document/HT%20118/), [PH 31b](https://sigla.phis.me/document/PH%2031b/), [MA 2b](https://sigla.phis.me/document/MA%202b/), [KN 1a](https://sigla.phis.me/document/KN%201a/), [HT 39](https://sigla.phis.me/document/HT%2039/), [HT 20](https://sigla.phis.me/document/HT%2020/). Sign labels were extracted from retained HTML; they are not exposed in the web tool's plain page text.

All fresh sources accessed 15 October 2026. A photograph's presence is not claimed to resolve traces below its scan resolution.
