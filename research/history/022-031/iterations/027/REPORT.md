# Iteration 27 — TI against matched ending opportunities

Executed 15 October 2026, after iteration 26's occurrence/source audit. Code: `python code/ti_morphology.py`; results: `results/ti_controls.json`.

The inherited LA-H021 disposition is preserved: HT 104's arithmetic cannot select its segmentation. This iteration adds matched corpus opportunities and source-qualified sensitivity; it does not present the old segmentation impasse as a new discovery. Consistent with LA-H009/036, numerical reference distributions and software checks are not independent semantic evidence.

## Question

Is the shorter-base match rate for final TI unusually high compared with comparable other endings, and do its source-checked pairs independently discriminate a role suffix from an adjacent accounting sign?

## Test executed

Constructed 355 distinct raw-clean syllabic digital types with at least three signs, excluding compounds, unresolved characters, numbered signs and uncertain boundaries encoded in the raw token. Removing exactly one final sign must leave at least two signs. A match requires another raw-clean group with exactly those signs; loose phonetic resemblance is not accepted.

For each TI type, controls have the same sign-length class (3, 4, 5+), frequency class (one or multiple clean occurrences), dominant support (Tablet/other), and site class (HT/nonHT). No TI type lacks controls. Endpoint: an independently occurring shorter *graphic string*, not an independently identified lexical stem.

Computed both descriptive other-ending expectations and an exact conditional random-label reference. The latter permutes the TI label within each matching stratum, preserving the number of TI types and all base-match outcomes, using hypergeometric convolution. The reference assumes conditional exchangeability of types; related lexemes, editorial grouping, genre and unmeasured chronology can violate it. The tail values below are exploratory diagnostics, not a probability of decipherment or evidence for a particular meaning.

Then excluded (a) the source-qualified PH 31 candidate and (b) all three HT 104-only TI types. Finally scanned records for concentration of identical endings among directly quantified, raw-clean multi-sign labels, excluding KU-RO, PO-TO-KU-RO, KI-RO and KI-RA total/category tokens.

## Results

| Analysis branch | TI opportunities | Shorter-string matches | Conditional-reference mean | Reference fraction at least as large as observed |
|---|---:|---:|---:|---:|
| Digital clean | 21 | 3 | 1.994 | 0.319 |
| Digital clean, HT 104 removed | 18 | 2 | 1.725 | 0.543 |
| PH 31 source qualification applied | 20 | 2 | 1.871 | 0.590 |
| PH 31 qualified and HT 104 removed | 17 | 1 | 1.602 | 0.840 |

The simpler expectation calculated from other-ending controls only is 1.834 matches for the 21 digital TI opportunities, and 1.788 for the 20 source-qualified TI opportunities. These differ from the conditional means because the random-label calculation pools TI with controls before permutation.

**The data do not show an exceptional generic TI shorter-base pattern under this test.** The final branch leaves the newly confirmed JA-KU pair; one remaining pair is ordinary under the stated reference. This does not exclude a real but rare TI affix, or a grammatical use localized to HT 104.

For scale, common alternative ending rates are JA 5/18, ME 4/8, RO 2/11, RA 2/13, TE 2/27, NA 2/24 and TI 3/21 in the digital-clean branch. These are comparison denominators, not rival decipherments. No claim is made that the same underlying morpheme occurs in every one of an ending's instances.

### Local concentration survives; its interpretation does not become unique

There are 43 records with at least three eligible directly quantified labels. **HT 104 alone has all eligible labels ending in the same sign: three of three end in TI.** HT 97a has three TI endings among five eligible labels; HT 10b has two among five. This is descriptive and conditioned on the chosen parser. It excludes single-sign labels, numbered signs, damaged groups and labels separated from their quantity by another sign; it does not imply that every physical entry on these records has been parsed.

HT 104's repeated TI is therefore a real local pattern worth preserving. But a shared case ending, a repeated adjacent commodity/category sign, or a local formula all predict it. The GORILA ideogram alternative remains live. A post-selected 3/3 pattern cannot settle among those models.

### Cross-context tests

| Pair | Independent contextual facts | Discriminating result |
|---|---|---|
| DA-KU-SE-NE, HT 103/104 | Repeated four-sign string; HT 103 has NI in its heading, HT 104 A505; only same-site digital-clean base match | Different accounts/products are compatible with an entity label under either parse. No independent source/recipient direction |
| JA-KU, MA 2b / JA-KU-TI, KN 1a | GORILA confirms JA-KU 2 and JA-KU-TI AB38 240. SigLA dates MA 2 to MM IIIB and KN 1 to LM IA. MA 2b also writes TI separately elsewhere | Cross-site, different-period pair; neither common real-world referent nor opposed grammatical roles independently established |
| RI-RU-MA, HT 118 / RI-RU-MA-TI, PH(?)31b | HT 118 uses a pig sign in its heading; PH 31b has an animal logogram after the TI group. PH first sign/left boundary damaged | Administrative/livestock association is useful, but it does not identify the label as person/place, show lexical identity, or isolate TI. Excluded from strict branch |

The newly recovered JA-KU comparison broadens the research question but does not supply the needed independent semantic anchor. Nor does a standalone TI establish that HT 104's final TI is ideographic: the same sign can have different uses.

## Verdict

**Retain:** HT 104 has a concentrated local terminal-TI pattern; DA-KU-SE-NE and JA-KU offer source-supported shorter/longer graphic pairs. **Reject as unsupported:** treating TI as an established general case suffix, converting its repeated position into a supplier/recipient role, or treating three raw-clean digital pairs as three epigraphically secure paradigms.

The count of independently established action-plus-participant sentence constructions remains zero. The combined test weakens the argument from apparent corpus-wide productivity while preserving a narrower, testable HT 104 ambiguity.

## Next

The useful next observation is an independently identified label or linked transaction that selects a role without using TI. Additional suffix counts alone will not provide that. For the PH pair, investigate the partial initial sign and word boundary before using RI-RU-MA-TI as a secure form; a photograph or publication merely repeating the transcription is not independent referent evidence.

## Reproducibility and sources

The script writes deterministic JSON, preserves the frozen input hash, and applies source qualifications in a separate `sources/ti/source_reading_overrides.json` ledger. Ten integrity assertions pass, including the HT 20 negative control and the PH 31 exclusion. These checks validate execution and explicitly asserted source branches, not the decipherment.

Primary sources, full URLs, local images and the distinction between newly inspected and inherited evidence are listed in iteration 26's report. The contextual statements above rely on GORILA I pp.201, 257, 271 and 319, and the corresponding retained SigLA pages; they do not use the discovery site's English translations.
