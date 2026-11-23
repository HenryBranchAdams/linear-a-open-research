# Iteration 23 — HT 30: matched commodities and the missing third amount

Executed 15 October 2026, after iteration22's edition-backed scope audit. Code: `code/account_scope.py`; output: `results/account_scope_23.json`.

## Question

Do HT30's SA-RA₂ and KI-RO blocks obey a common rate or difference, and can an independent third amount establish what the relationship means?

## Evidence and test

GORILA I pp56–57 (scans92–93) was inspected in normalized text, apparatus, photograph and facsimile; GORILA V p72 adds a divider correction. The first *303 amount is **]14 J**, not an unqualified14½. The second *23M amount is **1[**, not an unqualified1. Both remain explicit reading branches. `CYP` in the executable output is the discovery index's name for *303; the computation does not require identifying that commodity as saffron. `VIN` likewise identifies the repeated conventional wine sign, without translating the surrounding language.

Two stages were executed. First, compare the pairwise ratios and differences using exact fractions and a symbolic D test. Second, search all435 tablet records for the third amounts predicted by sum and difference models, first under explicit adjacent commodity labels and then under the deliberately permissive rule “a record contains this commodity sign somewhere.” The latter admits false positives; it is a sensitivity check, not a rule for attributing quantities to a commodity. All1406 extracted quantity events are considered, including unlabeled amounts and lowercase sign variants. Only the pairs/values relevant to this test are output; unknown numerical glyphs remain unknown.

## Numerical results

Let A be the first block and B the KI-RO block, without assigning transaction direction.

| Commodity sign | A | B | B/A in nominal branch | A−B | A+B |
|---|---:|---:|---:|---:|---:|
| *303 | ]14½ | 8 | 16/29 | 6½ | 22½ |
| VIN | 8½ | ½ | 1/17 | 8 | 9 |
| *23M | 1 | 1[ | 1 | 0 | 2 |
| OLE+TA | D+D | D | 1/2 if D>0 and repeated D is additive | D | 3D |

The *303 and *23M calculations use the explicitly conditional no-additional-numeral branch. The two complete VIN amounts need no such repair.

**One common percentage does not fit the nominal pairs.** More usefully, VIN fixes B/A=1/17, while OLE+TA fixes B/A=1/2 under an additive reading of the two D signs. No choice of D's positive numerical value can equate these rates. This avoids importing the discovery index's uncertain D=1/5 assignment. If DD were instead an indivisible sign with an independent value, or if the units differ between blocks, the symbolic exclusion would not apply; those are distinct models with extra assumptions.

The nominal differences6½,8,0 also fail a universal numerical-offset rule. A single absolute offset across different commodities is in any event dimensionally questionable. These tests reject simple numerical rules; they do not reject commodity-specific deficits, allocations or balances.

A remainder model predicts an unobserved third vector (*3036½, VIN8, *23M0) in the nominal branch. A disjoint-part model predicts (*30322½, VIN9, *23M2). Both can be made arithmetically true by defining their missing values. Neither receives evidence merely because those values can be calculated.

## Third-amount and account-link search

**Frozen-index result:** no tablet record outside HT30 contains an explicitly adjacent *3036½, *30322½, VIN8 or VIN9 under the exact index labels. A later primary-source correction from iteration31 recovers VIN9 on HT114b; see the source-aware supplement below. Thus the original zero-VIN9 result is not an edition-wide absence claim. Consequently there is no joint two-commodity third-vector match under that strict rule. This is a bounded discovery result, not an exhaustive claim that such amounts never existed or are absent under every possible reading or commodity-inheritance scope.

The looser scan illustrates why a naked numerical search is unsafe:

| Target | Loose candidate | Why it is not a third amount for HT30 |
|---|---|---|
| VIN8 | HT62+73, PA-I-KI8 | VIN occurs elsewhere on a damaged mixed account; same commodity scope and same entity unestablished |
| VIN8 | HT130, index label SI-CYP8 | Primary edition assigns8 alongside *303, while VIN is3 |
| VIN8 | KH103, OLE-TA8 | Different explicit commodity and different site; quantity span damaged |
| VIN9 | HT27a, CYP9 plus unknown fraction | Different commodity, and9 is only the integer part of an incomplete parsed amount |
| *23M2 | HT121, NI2 | The2 belongs to NI; *23M is3 |

HT130 is the most useful structural comparator. I inspected GORILA I p225 (scan261). Its first section has **]SI3**, SA-RA₂ and damaged entries; after a ruled line, a SI sign precedes *3038, NI6 and VIN3. The edition displays SI and *303 separately. Therefore the derivative token `SI-CYP` must not be promoted to a secure ligature or single compound. The shared first sign, SA-RA₂ and commodity sequence establish a structural parallel; neither a shared named account holder nor a common transaction is independently established. In particular VIN3 does not supply the required8 or9.

SA-RA₂ occurs in20 discovery records, so shared occurrence is weak identity evidence. SA-RA-RA occurs only on HT30 and supplies no cross-document bridge. Exact SI4 also occurs on KH22 and KH76 in damaged spans, at a different site. Repeated single sign plus numeral cannot identify the same entity. Primary-document metadata and searches for HT30's account/scribe context supplied no independently demonstrated seal, join or external entity link to a separate third-quantity account in this pass. An attribution to the same scribe, even if verified, would not alone establish common account identity.

## Later integration supplement — HT114b supplies an isolated VIN9

Iteration31's primary-source review found a material segmentation limitation in the search: the frozen index merges `SA-VIN 9` on HT114b, whereas GORILA I p187 (scan223) displays **SA / VIN9** separately. The account-scope agent re-inspected that normalized edition and apparatus. The original exact-token result is preserved; `source_overlay.json` adds a distinct edition-backed parsing branch without changing the frozen corpus.

The revised executable test finds **one source-aware VIN9 candidate, HT114b**. It matches the predicted VIN sum 8½+½=9. This is an attested isolated amount, so “no VIN9 exists” would be false under the edition's segmentation. However, neither HT114b nor the combined HT114a/b object supplies the accompanying *30322½, and the broader explicit-label search supplies no such amount. The two faces provide an independent object relationship to each other, not to HT30. SA on HT114b does not establish identity with HT30's SA-RA₂ or SA-RA-RA; the recto's KI-RI-TA₂ is absent from HT30, and its shared SA-RA₂ belongs to the recurrent heading set.

**Outcome:** retain HT114b VIN9 as a genuine arithmetic candidate and reject its promotion into an independently linked HT30 third quantity. The numerical coincidence makes a future account-link investigation concrete, but it does not establish common account holder, date, unit scope or transaction direction. The supplement records both the original bounded negative result and this later positive source branch.

Primary source: [GORILA I scan223](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=223&site_id=1); cached at `iterations/031/sources/HT114_GORILA_I_p187.jpg`, with source provenance in iteration031. This is explicitly a later integration result, not evidence available before iteration23's initial run.

## Verdict and next decision

HT30 offers a real, testable constraint: its matched blocks are incompatible with a single common rate under the stated unit/sign assumptions. The source supplement supplies an isolated predicted VIN9 but still lacks an independently linked third account needed to choose between complementary parts, recorded versus expected quantities, allocation versus reserve, or other differentiated inventories. It identifies neither debtor/creditor nor source/recipient direction.

Keep HT30 as a structured accounting parallel, not a translation anchor. The more promising next evidence would be an independently linked account or externally identifiable entity, followed by a prediction about an unselected quantity. Do not treat newly computed third amounts as attested data. Preserve the separate-sign HT130 reading as a candidate improvement to the discovery index.

## Sources and reproducibility

- Godart & Olivier, GORILA I (1976), pp56–57: [scan92](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=92&site_id=1), [scan93](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=93&site_id=1). Cached under iteration022/sources, with checksums.
- GORILA V (1985), p72, [scan124](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=5&sp=124&site_id=1). Cached under iteration022/sources.
- GORILA I p225, [HT130 scan261](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=261&site_id=1). Normalized/apparatus inspected; photograph not independently inspected in this iteration. Cache and checksum in this iteration's sources/.
- SigLA [HT30](https://sigla.phis.me/document/HT%2030/), [HT130](https://sigla.phis.me/document/HT%20130/), [HT62+73](https://sigla.phis.me/document/HT%2062%2B73/): document identities and source locators. Their metadata do not establish the proposed inter-account link.
- `data/discovery_snapshot.json`: derivative discovery input frozen from iteration21. Query terms included `"HT 30" "ki-ro"`, `"HT 30" "scribe"`, `"HT 30" "SI" "4"`, and `"HT 30" "GORILA" "corrigenda"`; unverified secondary claims were not promoted.

Run `python code/account_scope.py`. It executes iteration22 first, then this dependent test. Primary corrections are recorded separately and do not overwrite the frozen input. The strict search requires an explicit label; the loose search retains possible inherited-scope candidates for source review. Neither search merges faces or treats unknown fraction renderings as integers.
