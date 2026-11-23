# Independent review of iterations 22–31

Review date: 15 October 2026. This review examines the actual extraction and inference code, saved results, source-correction ledgers and reports. It does not independently reread every archaeological object. Its central question is whether computation has promoted a damaged, restored, post-selected or semantically ambiguous observation into a stronger claim than it supports.

## Findings that affect the conclusions

### 1. The repeated-label null originally had an imprecise category name

`arithmetic_nulls.py` called a regular-expression class “lexical.” It included the known accounting labels KU-RO and KI-RO but rejected groups beginning with an ordinal sign number. That admitted HT25b and HT123+124a because of repeated operators, while excluding some otherwise eligible multisign strings from the comparison category. The six records were therefore not six independently identified entity accounts.

I independently tried a broader shape filter permitting initial ordinal signs, with KI-RO, KI-RA, KU-RO and PO-TO-KU-RO excluded as the repeated label. Four records remain: HT10a, HT24a, HT103 and HT122a. The sole equality remains HT103. The author added this sensitivity branch and described the original category precisely in iteration 30. This resolves the overinterpretation risk for the discovery count. The original shuffle rates continue to describe the original editorial class; they must not be relabeled rates for personal names or individual debtors.

### 2. Source damage removes the only arithmetic discovery under the strict sensitivity

The sole observed `A = B + C` discovery is `6½ = 1 + 5½` in HT103. Its first label and first quantity carry raw damage flags. Independent recomputation verifies the equality and its source token positions. Requiring both quantities and labels to lack those raw flags leaves **zero** discoveries. This does not establish that the proposed ancient equation is false; it establishes that the current search has no unflagged replication.

The 8½ and 18½ branches already remove the match. No choice among them is justified by preferring numerical closure. The two shuffle models and narrower terminal-term rates are exploratory diagnostics of a previously known target. Their histograms reconcile, but post-selection and unknown units prevent a confirmatory semantic interpretation.

### 3. Digital cleanliness is demonstrably weaker than edition-backed completeness

PK Za 27 is the decisive counterexample. Its full formula groups look unflagged in the snapshot, but the primary-source check identifies restoration and contested signs. The source-corrected ritual branch appropriately excludes the full-word hits. The exact marker-filtered J→U replication then disappears. The expanded comparison is a distinct boundary/restoration branch, not a second independent witness.

The same distinction applies to TI base comparisons. RI-RU-MA-TI is a clean encoded type for the string-matching experiment, while the edition shows broken-edge uncertainty. A count of digital base matches cannot be reported as a count of complete independently verified morphological pairs. HT94b's total similarly remains `5[` in the source ledger: its local list supports the surviving numeral but does not make the total unconditionally complete.

### 4. The quantity coverage repair is real, but it is not a translation result

The event extractor includes quantities after lowercase editorial sign identifiers and quantities without an accepted immediate label. All explicit numeric tokens in tablet records are accounted for exactly once. Source spans are preserved, and quantity runs do not cross line/divider boundaries. Independent conversion of unflagged encoded Aegean integers agrees with their editorial integer values.

Synthetic adversarial cases confirm that approximate fractions, an unknown-only fraction and `double mina` cannot become complete amounts; an unknown-only amount does not become zero. Lowercase identifiers retain their numbers. Explicit rules and lacunae stop a stranded accounting marker.

These checks support the extraction repair behind the HT89 result. They do not make mechanical full-prefix or suffix sums dimensionally valid. The KU-RO closure denominators mix accounts, fragments, subtotals and units, as iteration 28 explicitly states. They cannot estimate translation accuracy. A suffix chosen because it closes is discovery, not independent scope evidence.

### 5. Cohort overlap and formula order are useful constraints, not participant identities

The saved cohort incidence sets reproduce the reported overlaps and margins. Filtering raw damage does not add labels. Those facts establish exact graphical recurrence. They cannot resolve homonymy, prove that a label names a person, or identify a direction of transfer. The edge-swap null retains face size and label frequency, but inherited candidate selection and uncertain account populations keep the tail fractions descriptive.

The ritual order counts reproduce the retained source positions. Serialization still does not independently settle reading direction for diverging inscriptions such as IO Za 9. SY Za 4 is a stronger negative control because published completeness is independent of the desired formula: it falsifies the mandatory full-string template. It does not show that any particular semantic role or verb is missing.

### 6. Exact-token absence needs a source-aware tokenization branch

Cross-branch integration identified an important limit in iteration 23's third-quantity search: HT114b is encoded `SA-VIN 9`, while the source permits SA followed by VIN 9. An exact `VIN` label search therefore misses an isolated amount relevant to the proposed additive vector. The literal search result must remain reproducible, but it cannot be generalized to “no VIN 9 exists.” A separate source-aware candidate resolves that gap. It does not supply CYP 22½ on the same account or an independent identity link to HT30, so it does not complete the proposed three-quantity construction. This is a concrete example of why stronger negative conclusions require a boundary audit.

### 7. The strongest new numerical results are conditional model exclusions

The HT95a/b cohort has both positive and negative per-label differences, independently ruling out either vector as a componentwise subset of the other under stable unit and scope assumptions. The HT86a/95b factor of two is weaker than it first appears: each amount in one shared cohort is 20 and each in the other is 10. No reassignment of the five labels can change that ratio. The report correctly prevents this regularity from becoming evidence for an entity-specific operation.

For HT114a/HT121, GRA falls from 10 to 5 while NI rises from 1 to 2. Those two corresponding signs alone rule out one common scale factor and either componentwise nesting direction. No cross-commodity conversion is needed. Independently checking the stated minimax objective gives the reported 5/7 error: the best scale 6/7 attains that error, and the lower and upper feasible scale constraints touch there, proving optimality. This is a deterministic contradiction of the stated simple model, not a calibrated probability or evidence that either heading means a particular action.

## What the validation does and does not certify

Run `python code/validate_campaign.py --rerun`. The validator checks frozen-input identity, source provenance, coverage, independent numeral conversion, uncertainty handling, arithmetic reconciliation, incidence margins, selected source-correction controls and byte-for-byte reproduction in an isolated directory. It writes `results/validation.json`.

Final execution: **35 checks passed, zero failed**, including isolated byte-for-byte reproduction of all seven analysis scripts and their 16 JSON outputs. An initial serialization-only difference in the entity outputs was traced to unordered dictionary keys; sorted output resolved it without changing numerical results. The isolated runner now copies source-overlay JSON dependencies as well as code and frozen data. The object-level cohort null also passes independent withheld-label, overlap and histogram-tail reconciliation checks.

A software pass means the included transformations reproduce their outputs under stated rules. It does **not** certify source readings or establish a deciphered sentence. No tested observation independently fixes both the action and the participant roles required by the project's acceptance gate.
