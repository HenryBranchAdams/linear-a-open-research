# Administrative scope after the erasure lead

Date: 11 November 2026. This is an exploratory analysis of exposed documents, not a preregistered validation or new decipherment. The frozen corpus remains unchanged. Conventional sound values identify graphic strings; they do not establish the language's phonology.

## 1. A concrete constraint on a TE heading model

The repeated opening on HT17 and HT19 is useful because its graphic structure is very similar, but the relative sizes of the recorded amounts differ. GORILA I pp.35 and 37 were inspected directly; GORILA V p.71 was also checked for later corrections. The relevant opening is AB60–AB164–AB37, then AB04/TE, then AB131a, conventionally VIN.

| Object | First recorded amount | Subsequent entries | Subsequent sum |
| --- | --- | --- | --- |
| HT17 | 38 in GORILA I; 37 in the frozen index | SA-RO 10; SI-DA-RE 5 | 15 |
| HT19 | 30 | SA-RO 5 J; DU-ME-DI 43 J | 48 + 2J |

The relevant result does not require deciding J's exact value. If J is positive, HT19's subsequent amounts exceed 48, and therefore exceed the opening amount30. With the conventional J = 1/2, their sum is49.

This rejects a **uniform closed enclosing-total or available-stock model** in which that first quantity includes or bounds every following positive entry in the same unit and commodity scope. HT17 alone would be compatible with a stock balance containing the later entries as a subset; HT19 is not. An exact-total version fails on both tablets.

This constraint is conditional on commodity/unit carryover. It does not show that every line belongs to one account, that amounts are contemporaneous, or that unrecorded inflows cannot exist. In particular, it does not disprove all possible stock accounts. It also does not identify TE as a verb, preposition, source marker, recipient marker, or an abbreviation for a particular operation.

### Competing models

| Model | Prediction for the displayed amounts | Outcome |
| --- | --- | --- |
| First quantity equals the sum of every later entry | HT17 first =15; HT19 first =48+2J | Fails for both under common scope |
| First quantity is closed stock sufficient for all later positive entries | First quantity is at least the subsequent sum | Fails on HT19 under common scope |
| First quantity is its own entry in a common list | No necessary equality or upper bound | Survives |
| Initial designation governs an account, with several amount scopes or categories | No necessary equality without an independent scope rule | Survives |
| Opposite transfer directions assigned to the same entries | Same observed quantities | Both survive; amounts do not choose direction |

The 1976 edition's HT17 reading38 is an explicit source overlay. GORILA V corrects a RO graph in HT17.2, without changing that numeral. The frozen37 is preserved as a separate branch pending a later reading's provenance; it is not silently overwritten. Both branches have the same implication for the test. GORILA V adds an erasure observation for a sign in HT19.3, without changing30,5J,43J.

The literal discovery census finds26 rows with standalone TE among records labelled Tablet. Those rows mix different layouts, fragmentary examples, isolated signs and header constructions. They are not26 independent instances of one grammatical construction. The exact IDs and raw records are in `structure_audit_results.json`.

## 2. A limited extension test for the published circular order

Davis and Valério (2020), *Names and designations of people in Linear A*, pp.27–29, discuss a selected19-word sequence and possible spatial interpretation. The project already audited the flexibility of a freely started, reversible circle under stable claim LA-H009. That prior result remains controlling: three-label lists do not discriminate this model, and combinatorial acceptance fractions are not empirical p-values. It is not a new result here.

The exploratory delta checked here is narrower: **can the proposed kind of fixed circle be extended to all same-format repeated labels in a single two-face roster?** DI-NA-U and QE-PU are absent from the published19-word selection. GORILA I p.19 supplies the following four-label restriction under accepted readings. Although this avoids the doubtful *324 reading on the reverse, **it still includes doubtful readings**: the recovered round3 critical-source control marks PA and DE in HT9b PA-DE, and TU in *306-TU, as underlined/doubtful. The frozen index does not preserve these flags.

| Face | Relative order of the four selected labels |
| --- | --- |
| HT9a | PA-DE → *306-TU → DI-NA-U → QE-PU |
| HT9b | PA-DE → *306-TU → QE-PU → DI-NA-U |

The script enumerates every rotation and reversal of the first sequence. The second is absent. Therefore, **if both doubtful reverse readings are accepted**, and the four repeated graphic strings each stand for one fixed position, the two roster orders cannot both be subsequences of one traversal around the same circle. This is a conditional accepted-reading branch, not a robust rejection across the source uncertainty.

The executed sensitivity removes either or both doubtful groups:

| Reading branch | Remaining labels from the quartet | Circular-order compatibility |
| --- | ---:| --- |
| Accept PA-DE and *306-TU | 4 | Incompatible |
| Exclude PA-DE | 3 | Compatible; three labels cannot discriminate this model |
| Exclude *306-TU | 3 | Compatible; three labels cannot discriminate this model |
| Exclude both doubtful groups | 2 | Compatible; only DI-NA-U and QE-PU remain |

Thus a strict no-doubt policy removes this particular exclusion, just as it removed the earlier selected four-group confirmation. This is not a finding that the doubtful readings are wrong. It records exactly which reading assumptions make the result discriminating. Even a three-label retained subset would still be nondiscriminating under the freely started reversible-circle model.

This does **not** refute consistency of the authors' deliberately selected19-word subset. A special subclass could preserve a fixed order while other entries have another function. The source does not independently demonstrate such a distinction for the two omitted labels. Nor does the result decode an action, establish historical-person identity, or turn the two faces into independent objects. The root recovered the earlier nested round3 packet during integration; its REPORT.md and evidence.json have now been reviewed. That packet does not test this omitted-label extension, but it explicitly records the uncertainty of the retained PA-DE and *306-TU readings. The current report and executed result preserve that inherited control. No discovery-priority claim is made.

## 3. PE1 was investigated and retained as prior scholarship

PE1 pairs a personnel logogram and grain-type logogram in two apparent entries. Corazza et al. (2021), p.3, explicitly discuss72 personnel with36 grain units and50[ personnel with26J. The latter numeral is damaged; restoring53 follows the proposed common1:2 relation and is not an independently observed integer. The authors themselves retain both allocation and contribution as explanations. It cannot independently select giver and recipient roles.

The frozen index joins U-KA-RE-A-SE-SI-NA, whereas critical discussions divide U-KA-RE and A-SE-SI-NA. No morphological inference was made from the flattened string. The original1996 SMEA paper was located bibliographically but not acquired: the official issue route returned403, and the old excavation-host PDF link now redirects to unrelated material. No content was inferred from that redirect.

The2012 Petras primary publication was available through the parallel anchor track. Its archaeological overview, printedpp.54–55 (zero-based PDF indices55–56), states that the Linear A tablets came from disturbed contexts with mainly Byzantine pottery, in the west palace area above the older hieroglyphic deposit. This constrains claims of a closed original-use association. Hallager's chapter, pp.265–275, does not supply a newly linked counterpart selecting PE1's transaction direction. Accordingly, the numerical pairing is useful prior scholarship, not a C045 semantic advance.

## Reproduction and source paths

Run `python3 audit_structures.py --corpus /absolute/path/to/discovery_snapshot.json`. It produces `structure_audit_results.json`, with the complete literal TE discovery census, an explicit critical overlay, exact arithmetic and the four-label circular-order test. The default resolves the shared project checkout in this session. The frozen input's SHA256 is checked into the output, not modified.

Sources and hashes are in `sources_ledger.json`. Relevant local renderings are `sources/gorila_p19.png`, `gorila_p35.png`, `gorila_p37.png`, and `gorila5_p70.png` through `gorila5_p74.png`. Full scans are private research source material; an open report should link to the publication/access URLs and reproduce only material permitted by the relevant rights.

## Result for the mission

The sustained search produced an explicit conditional scope exclusion and an exploratory, reading-dependent failure of a universal circular-order extension, alongside the source-corrected erasure audit. The circular-order exclusion disappears under strict removal of doubtful readings. It did not establish an action and its participant roles. Progress here is clearer conditional boundaries for the competing models; no new word meaning is promoted.
