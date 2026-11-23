# Campaign 047: pipeline audit and numerical constraint report

## What changed

The investigation establishes several reasons why a blank derivative field must not become an ancient numerical omission. It corrects one lost face numeral and animal-sign code, recognizes a second roundel's deliberately separated numerical groups, restores preservation qualifications to an erased tablet face and a damaged livestock entry, and keeps numerical marks over seal impressions separate from face entries. Three further apparent blanks in an online transcription are contradicted by explicit written amounts already correctly represented in the frozen corpus.

The strongest new arithmetic result concerns **HT89's upper account**. Under the accepted total 87 and a closed common aggregate, all five written quantities must contribute, including 24 and 5 in entries without a repeated classifier. Omitting these entries gives 63, 82 or 58. A broader sensitivity test retains only the securely published final 7: every subset ending in 7 still includes at least one entry without a repeated classifier. This constrains aggregate participation without identifying the exact inherited classifier or administrative status. It rejects a specified exclusion model under its stated scope assumptions; it does not establish that a classifier was universally required in each position. [GORILA I, pp. 140–141; `constraint_inputs.json`; `constraints/HT89_all32_subsets.json`.]

The roundel test reproduces a small A-initial association among the source-selected, syllabic-bearing examples but finds that the blanket formulation needs narrowing. **GO Wc3 has face numerical groups and no syllabic designation.** It is not an observed non-A word. If HT Wc3016's disputed strokes are accepted as a numeral, its KA-KU-PA designation supplies a different, genuinely non-A case. Neither branch identifies status. [Younger in Watrous et al. 2015, pp. 446–448, fig. 33; Anastasiadou 2026, pp. 35–42; `roundel_initial/roundel_A_initial_results.json`.]

**C046's scientific numerical results reproduce unchanged.** Its positive written amounts continue to test selected fixed-ratio and enclosing-total interpretations. This audit does not convert those results into evidence for zero, a completed obligation or transaction direction. The exact comparison receipt is `c046_dependency_check/reproduction_comparison.json`.

## 1. Input identity and coverage

The recovered frozen corpus contains 1,721 index records. Its SHA256 is `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`. The code reads both transliterated and Unicode sign arrays and retains the raw support classifications. KNZg57b is the sole array-alignment anomaly: its transliterated array is empty while the Unicode array has ten elements. The object remains in the inventory and is excluded from token-joined discovery.

| Coverage measure | Raw input with repaired parser | Source-corrected working input |
|---|---:|---:|
| Index records | 1,721 | 1,721 |
| Recognized numerical-token records | 394 | 395 |
| Lexical token positions screened | 3,622 | 3,622 |
| Roundel index records | 151 | 151 |
| Provisional roundel objects | 150 | 150 |
| Numerical-token roundel records | 7 | 8 |

The corrected screen contains 664 labels without a following numeral before the next label on otherwise numerical records, 74 numerical links that cross an index newline, and 118 interior unnumbered positions without local raw damage markers. **These are discovery counts, not denominators of eligible ancient omissions.** Expected positions, intact surfaces and documentary roles require the source ledger. A missing raw damage marker is not a preservation judgment.

The 394/395 count means “at least one recognized standalone numerical token,” including fraction-only and comma-separated numeric groups. Six mixed lexical/numerical graphic tokens remain separately inventoried and are not silently split into amounts. Numerical absence therefore cannot be inferred by subtracting the numerical-token count from the corpus total.

A provisional identifier join collapses only a final lowercase face letter after a numeral and retains joined numbers. It yields 1,600 corpus groups. These are neither a fully resolved physical-object census nor independent administrative events. GO Wc1a and b are one object in the roundel analysis. Pictures, editions, tokens, faces and model branches never supply extra independent witnesses.

## 2. Demonstrated pipeline and source problems

| Case | Demonstrated issue | Working treatment and inferential effect |
|---|---|---|
| HT Wc3024 | The frozen arrays contain A-RA-TU-ME and *22F, omitting the written 6 and miscoding the animal sign. | The new working copy records AB21f / OVISf 6. This removes a false face-numeral absence and restores an explicit-six control. |
| GO Wc3 | The raw token `𐄑,𐄈` contains a comma; a strict numeral-character parser missed it. The primary publication treats the strokes as face numerical groups, not seal-reference numbers. | Recognize numerical presence and preserve separate groups with unresolved relation. Do not assign an observed scalar 22. |
| HT Wc3004 | Perna's table records A713 over a seal impression, absent from frozen text arrays. | Retain as a separately located numerical graphic. Do not append it to an ordinary face quantity or assign its arithmetic value. |
| HT86b | Normalization removed the source edition's erasure qualification. Its terminal DI-DE looked like a clean unnumbered entry. | Add `all_text_erased=true`. The face remains in discovery evidence, but its terminal label is excluded from intact current-entry omission claims. |
| PH(?)31b | The index supplies complete RI-RU-MA-TI and AU-SI-RE where the source has a damaged designation and an incomplete following compound. | Preserve a source qualification rather than choose a restored reading. Do not use the normalized name as an unqualified identity link; retain the modifier/lost-quantity rival. |
| HT49a .7; HT50a .3; KH11 .6 | An archived Younger HTML table displays blank numerical cells, but the original edition has KI 1, OLE+E J and *306 1. | The frozen corpus already has the explicit amounts. Regression checks preserve these written controls; no corpus correction is necessary. |

Sources: Hallager, Godart and Olivier 1989, BCH 113, pp. 431–437 ([original](https://www.persee.fr/doc/bch_0007-4217_1989_num_113_2_4733)); Younger in Watrous et al. 2015, *Hesperia* 84, pp. 446–448 ([author-uploaded full text](https://www.researchgate.net/publication/281443284_Excavations_at_Gournia_2010-2012)); Perna 1994, table 1, pp. 102–104 ([author upload](https://www.academia.edu/2115721/The_Roundels_of_Haghia_Triada_Kadmos_33_1994)); GORILA I, pp. 92–93, 96–97, 134–135, 318–319; GORILA III, pp. 38–39. Physical inspections and images are retained in the campaign source dossier.

The numerical-link parser also stops at an explicit section dash. Treating this dash as ordinary whitespace would attach a further number across the boundary in five demonstrable index cases: HT8b, HT49a, HT101, KH31 and PH8a. The corrected links retain 1, 1, 2, no linked amount and 2 respectively; numbers beyond the boundary remain available as separate observations. This is a conservative boundary rule, not an archaeological claim that every dash has identical function. Newlines are deliberately not treated as universal boundaries, because quantities can continue on a following line; the 74 such links are flagged for source review.

## 3. What computational zero means here

No absent quantity is converted to zero or one. An unknown quantity remains null or a variable. A written fraction may have an integer component of zero as bookkeeping, but `has_integer_sign=false` preserves the absence of an integer sign; its fraction signs remain explicit. GO3's disconnected numeric groups have a null aggregate integer field. Empty sums, determinants, observation counts and modeled residuals are modern arithmetic objects, not transcribed zero numerals.

The bounded historical review found no missing-to-zero conversion in the examined C028 event parser or C031 basket comparison. C028 keeps unknown-only fraction quantities null, retains incompleteness flags and prevents incomplete events from passing complete-total equality. Its earlier lowercase-label omission was already repaired in prior work and is not claimed as a new finding here. C031 compares explicit common resource dimensions without padding absent resources to zero. C046's lower-bound sums start at the modern additive identity and omit unobserved resources; that is a lower bound, not a statement that omitted resources equal zero. [Retained historical source scripts and `audit/transformation_audit_results.json`.]

One omission-sensitive restriction was found in the historical HT30 residual search. A predicted `*23M = 0` arises from modern subtraction, 1−1. Requiring an explicit zero in a hypothetical third account is overrestrictive if omitted zero is a candidate mechanism. The rerun therefore requires only the positive CYP 13/2 and VIN 8 dimensions and permits the predicted zero component to be absent. No new same-record or provisional-object match appears. This does not establish that no related account could exist; it leaves the project's retained absence of an independently demonstrated third account unchanged.

Corazza et al. (2021) do not provide a blanket missing-quantity rule. Their tabular zeros count sign attestations, while fraction assignments use additional mathematical and typological assumptions. The omission pipeline consequently retains raw fraction signs and exposes any chosen values. The paper's reconstructions and the project's earlier C045 review are prior work, not new discoveries of this phase. [Full paper: DOI 10.1016/j.jas.2020.105214; `corazza_audit_note.md`.]

## 4. HT89: aggregate membership without a repeated classifier

The upper block's five quantities are 23, 22, 24, 13 and 5. The source pairs graphic classifiers with the first, second and fourth positions; MA-I-MI 24 and TA-RA 5 lack a repeated classifier. The source edition reads KU-RO 87, qualifying the 8 but leaving the 7 unqualified. Enlarged facsimile inspection shows four upper and three lower unit strokes; the fracture lies below those units and affects the lower tens stroke. [GORILA I, pp. 140–141; source dossier crops `HT89_total_edition_crop.png` and `HT89_total_facsimile_crop.png`.]

The primary test assumes these five amounts form the closed upper aggregate, share a counting scope and are not supplemented by invented lost entries. Enumerating all 32 inclusion subsets gives one match to 87: all five entries. Excluding 24 gives 63, excluding 5 gives 82, and excluding both gives 58. The two entries together contribute 29 under the accepted 87 reading.

The source-sensitive test does not insist on the doubtful tens digit. Among every possible subset of the same observed amounts, only 27, 37, 47 and 87 end in 7. Every one includes at least one of the two entries without a repeated classifier. Thus the model “all entries lacking classifiers are outside this aggregate” fails even when only final units 7 are retained. The stronger conclusion that both contribute requires 87 or stronger independent scope information.

Two alternatives remain arithmetically indistinguishable: a classifier inherited from context, and different local subclasses included in a broader aggregate. These are not separate numerical supports for the same interpretation. The construction does not independently identify the classifier's meaning, the participants, payment, exemption, delivery or fulfillment. If the aggregate is not closed, or its numerical reading cannot constrain even the units, the proof of inclusion is unavailable. Removing HT89 removes this witness; 32 mathematical subsets are not 32 independent documents.

The advance is a defensible restriction on an omission-based exclusion model, with a precise reading sensitivity. It is not yet a reproducible status convention. The next semantic step requires another independent contrast establishing what the aggregate counts and why the local classifier appears or disappears.

## 5. HT118: why a conditional zero does not select a status

The three written secondary KI quantities are 10, 4 and 1. There is no secondary KI-plus-quantity group after RI-RU-MA 10. The closing amount is KI 15 followed by damage, and the source team found no independently reserved empty position. The omitted-slot expectation therefore depends on a repeated schema. [GORILA I, pp. 200–201; campaign source dossier.]

If all four designations belong to one closed secondary scope, write the unknown closing total as T and the unwritten quantity as q. Then **q = T−15**. Choosing complete T=15 forces q=0, but this is an inferred value conditional on reading and scope. If T=15+r, q=r. If RI-RU-MA is outside this secondary scope, no q equation is justified. Illustrative r values in the result file are mathematical witnesses, not restorations of a broken numeral.

Zero amount, an inapplicable secondary field, different scope and information not entered can reproduce the present observations. Even a secure q=0 would not distinguish zero due, zero delivered, no stock, exemption or fulfilled obligation without identifying what KI measures and the stage of administration. The visible primary column's 35 against KU-RO 30 cautions against assuming every putative column has a secure exhaustive boundary. Earlier HT118 work on the discrepancy is retained, not repackaged as a new discovery.

## 6. Roundels: representation, chronology and designation

The corrected index has eight roundel records with recognized numerical tokens. HT3001 J and HT3019 E belong over seal impressions, while the source-supplied HT3004 A713 is an additional separately located mark. This gives nine documented numerical-graphic records/objects in the inventory under those source reports, with possible PYR Wc4 rim-unit marks retained separately. It does not give nine ordinary face-numeral slots. PH Wc41 is Protopalatial; KE Wc2's region and chronology were not individually resolved by this analysis. These qualifications prevent indiscriminate pooling.

The only four provisional roundel objects with an A-initial token in the frozen index are GO1, HT3024, MA5 and ZA2. The published Neopalatial face-numeral comparison selected these examples. GO1, HT3024 and MA5 have secure face numerical presence; the last sign of ZA2 is a 2 versus an erased MI reading branch. A small association among these source-selected syllabic designations is reproduced, but it supplies no independent semantic label. [Anastasiadou 2026, pp. 35–42, [full chapter](https://nepub.lib.uoa.gr/index.php/aura/article/download/2642/pdf_73/5535).]

Primary reinspection adds GO3, whose face has a novel logogram and numerical groups, but no syllabic designation. The secure expanded cohort therefore has four objects: three A-initial designations and one absent designation. Accepting ZA2 gives five objects: four A-initial designations and one absent designation. Accepting HT3016's numeral branch adds KA-KU-PA, an observed non-A designation, to either cohort. The released JSON preserves all four branches.

There is no justified significance test here. The remaining 146 objects without A-initial index tokens are not 146 source-certified positions at which an A-word was required. Chronology, preservation, documentary function and word-category meanings are not fully controlled. A feature of written designations, a difference between identified and purely logographic records, or a small selected sample remains compatible with the observations. A status interpretation requires an independent bridge and cannot be obtained by relabeling these categories.

## 7. Restricted livestock route

The screen deliberately includes bare or explicitly compound AB21–23 and AB85 graphics. It is overinclusive: AB23 may be syllabic MU and AB85 can have a different function. It finds 47 graphic candidates, 34 immediately followed by a numeric token after the HT3024 correction. Seven unnumbered tablet candidates remain for review; most are damaged or have heading/function alternatives. The screen supplies no clean independent example proving that two animal categories share one following quantity.

PH(?)31b remains the strongest source-qualified case: no numeral lies between the sheep sign and the following incomplete compound. The right edge is lost, and segmentation is disputed. A following compound that modifies the sheep and takes a lost numeral competes with a separate animal category, an implicit one, a shared amount and other interpretations. No secure total constrains the missing quantity. The complete-name and complete-compound appearance of the frozen index is explicitly withdrawn as evidence. This is a surviving conditional opportunity, not a zero or status convention. [GORILA I, pp. 318–319; `livestock/livestock_screen_summary.json`; source dossier.]

## 8. Reproduction and remaining barriers

`run_analysis.py` reproduced all results and passed 21 checks, including source immutability, five section-boundary cases, three explicit-quantity HTML controls, GO3's unresolved numeric groups, all HT89 subsets and units sensitivity, HT118's unknown/scope branches, four roundel designation branches and the unchanged C046 scientific JSON. `REPRODUCTION_CHECK.json` records the observations and hashes.

The strongest remaining discriminators are physical or contextual, not additional significance tests on the same tiny samples: a firmer source reading of HT3016; complete and comparable numeral/designation positions across independently inspected roundels; an independent account boundary or semantic bridge for the secondary KI field; and a preserved livestock parallel resolving whether the compound after OVIS is a modifier or a separate counted item. For HT89, a comparable independently inspected aggregate would test whether classifier absence reproducibly preserves membership and whether a contextual distinction accompanies it.

The present analysis changes the permissible inference: **documentary absence does not by itself imply a zero amount or exclusion from an aggregate, and a reproducible numerical relationship does not identify a transaction's direction.** The source corrections, narrowed rival models and exact conditional constraints are retained as positive research results, with the obstacles to status identification explicit.
