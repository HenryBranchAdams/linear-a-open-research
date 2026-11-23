# Linear A — sustained research run 045

**Completed 11 November 2026 · Scientific authority: B2026-10-18 plus C038–C045**

## Outcome

This run established a better-delimited fraction constraint, corrected a consequential erasure comparison, rejected a restricted account-scope model, and recovered a vessel-marking sequence new to this campaign from a primary publication. It also strengthened the ceramic challenge to the previous vessel interpretation and corrected misleading corpus representations.

**Linear A is not solved. The project's target—one construction with independently supported action and relevant participant roles—remains unmet.** None of the surviving fraction assignments, object labels, marking stages or quantity patterns is promoted to a translated transaction.

The user asked for sustained work across failed leads rather than another small isolated iteration. C045 therefore ran four coordinated tracks and continued beyond the initial discovery: primary editions and their corrigenda were inspected, exact arithmetic was recomputed, alternative models were constructed, an entire excavation volume was searched for inventory joins, and the leading conclusions were independently challenged. This is one campaign, not a series of administrative milestones counted as decipherment progress.

## What changed

| Question | C045 decision | Main limitation |
|---|---|---|
| Can the preferred H = 1/16 and K = 1/10 jointly explain HT 34's H–K order? | No, if both signs are fractions of one unit and the decreasing-order convention applies. | A reading, scope, convention or value can change; H is not deciphered. |
| Does that eliminate every H while retaining the other proposed values? | No. H = 1/7 and 1/9 survive the restricted reconstruction of the paper's printed domain and constraints. | Feasibility witnesses, not recovered historical values or a replication of the original ranking. |
| Does the reported erasure pattern cleanly separate discrepant and exact accounts? | No under its stated broad rule: 5/6 versus 2/8, not 5/6 versus 0/8. | The positive descriptive contrast remains; the small selected sample does not settle a causal explanation. |
| Does an initial TE-associated quantity always enclose all following amounts? | HT 19 rejects that closed model under common commodity/unit scope. | Independent entries, different scopes and other account structures survive. |
| Can a marked vessel constrain the sequence of activity? | PE Zb 7 has a certainly pre-firing inscription and an apparently post-firing A mark. | Timing does not identify denotation, a transaction or participants. |
| Does HT 31's rounded tripod shape establish bronze? | No. An exact ceramic bowl supplies a positive partial match. | The bronze remains the closest inspected complete configuration, with material extension unconfirmed. |
| Are three new A410 rows three independent witnesses? | No. They resolve to HT 31 and one Knossos ring with duplicated unread placeholders. | No additional PU-KO distribution or independently identified referent follows. |

## 1. Fractions: the counterexample is real, its reach is conditional

The source edition of **HT 34.3** gives **2 H K**. The photograph, facsimile and normalized transcription in GORILA I printed pp. 64–65 were inspected. The facsimile and transcription agree on the order. GORILA V p. 72 lists later corrections to other HT 34 lines, without a correction to line 3. The low-contrast photograph is not treated as a fresh autopsy. [F1, F2]

If both fractions share a unit and the conventional largest-first order applies, the result is **H > K**. With K = 1/10, H = 1/16 fails. This observation was previously identified by Bourdeau; this campaign credits that prior work and independently checks the edition rather than advertising rediscovery. No interpretation of KI-RO, PA3 or PU is used in the inference. [F3, F4]

The next step mattered. The 2021 fraction paper reports a large feasible set, then several ranking and selection stages. Its 28 preferred solutions are not every assignment permitted by its printed expanded domain. Holding its other eleven proposed values fixed, including tentative A = 1/24, we enumerated the 36 printed H candidates with exact rational arithmetic. The 21 Table 9 combinations and the added H–K compound were checked against the stated bounds, order and nonredundancy rules. Two witnesses survived:

| H | J + H | H + K |
|---|---|---|
| 1/7 | 9/14 | 17/70 |
| 1/9 | 11/18 | 19/90 |

A separate implementation reproduced the witnesses, and another reviewer recomputed every compound sum. Both witnesses satisfy the reconstructed restricted constraints. Neither is claimed as H's true value, a superior ranked solution or the output of the original MiniZinc program. The paper motivates 1/7 and 1/9 with a suggestion about D but prints them in its expanded common domain; the original source code has not been inspected. An apparent printed L-series ratio typo is documented, with the calculation following constraint 6 and the paper's final assignments. [F3; calculations and reviews below]

The analysis also handled tempting apparent counterexamples. KH 86's old ABB sequence is explicitly reread AA in the 2021 paper. Possible EJ on ZA 8 and HT 123 was acknowledged as doubtful there. A recent H ≥ 1/4 inference from HT 123 requires disputed readings and column scope; a balanced olive column does not resolve those premises. The unavailable detailed KN Zg 58 fraction sequence was not invented or counted as newly checked evidence: C042 had already reached that boundary.

**Result:** a particular assignment is conditionally incompatible with a source-controlled order, while explicit countermodels prevent an overbroad rejection. The relationship is narrower than decipherment and stronger than another untested guess.

Full analysis: [fraction report](fractions/FRACTION_REPORT.md), [exact output](fractions/fraction_constraint_results.json), [analysis script](fractions/fraction_constraint_audit.py), [independent review](corpus/FRACTION_INDEPENDENT_REVIEW.md), [cross-track review](vessel/CROSS_TRACK_REVIEW.md).

## 2. Erasures: separate physical reuse, numerical change and account history

The 2026 preprint *Erasures, not errors* proposes that discrepancies in Linear A totals reflect incomplete document updating. This was a substantive new lead because it attempted to connect written arithmetic with physical reworking. Its methods define a broad positive as rework in a numeral-bearing or total line. [F5]

The original GORILA pages expose inconsistent treatment of that rule. HT 104 has an erasure at the end of line 4, which contains 29. HT 117a has line 2 written over erasure, and that line contains unit counts. Both were classified as negative controls in the reported sharp contrast. Root independently inspected these pages and the preprint's methods. [F1, pp. 171, 197]

| Coding branch | Discrepant faces positive | Exact faces positive | Nominal two-sided Fisher p |
|---|---:|---:|---:|
| External reported coding | 5/6 | 0/8 | 0.002997 |
| Same broad rule applied consistently | 5/6 | 2/8 | 0.102564 |
| Actual numeral alteration only; general palimpsests excluded | 3/6 | 0/8 | 0.054945 |
| Same, admitting a possible deleted unit on HT 118 | 4/6 | 0/8 | 0.014985 |

These are sensitivity calculations on exposed, selected material. They are not a new confirmatory significance test. Fourteen face records represent twelve objects, and two objects contribute both faces. The positive descriptive association remains. The reported clean separation and p = .003 do not survive the stated broad coding rule.

More importantly, **a palimpsest is not automatically two readable states of the same account**. The old writing may concern a different account. A numerical alteration could repair a copying mistake or reflect another change. To support an unchanged total after a known change in an entry, we need the earlier number, its replacement, and a recoverable total/list scope and chronology. The inspected evidence does not provide that complete causal chain.

Full analysis: [erasure audit](corpus/ERASURE_SOURCE_AUDIT.md), [exact sensitivity results](corpus/erasure_sensitivity_results.json), [reproduction script](corpus/audit_erasures.py).

## 3. A repeated heading constrains account scope

HT 17 and HT 19 share a very similar opening conventionally transcribed **RA-*164-TI · TE · VIN**. Their quantities provide a simple discriminating comparison. [F1, pp. 35, 37; F2, p. 71]

| Tablet | First amount | Later amounts |
|---|---:|---|
| HT 17 | 38 in GORILA I; 37 in the frozen index | 10 and 5 |
| HT 19 | 30 | 5 J and 43 J |

On HT 19 the later amounts sum to **48 + 2J**, exceeding 30 for any positive J. It is unnecessary to settle J at 1/2 for this inequality. With that conventional assignment the sum is 49.

Thus a uniform model in which the initial quantity is a closed total or stock encompassing every subsequent positive entry fails under common commodity and unit scope. A first ordinary entry in a list remains possible; so do multiple scopes or a different account structure. Allowing later unrecorded inflows would be a different model from the closed-stock claim. Nothing in these quantities selects receipt over issue or gives TE a grammatical or lexical meaning.

The HT 17 38/37 discrepancy is preserved as a source branch; neither value changes the result. GORILA V's correction concerns a sign, not a change from 38 to 37. The frozen record was not silently rewritten.

The track also tested an extension of a published circular ordering proposal. A four-label restriction from HT 9a/b conflicts under accepted readings, but the reverse's PA-DE and *306-TU contain uncertain readings. Removing either reduces the test to three labels, for which the flexible circle is automatically compatible. This remains a conditional exploratory calculation, not a robust rejection of the published selected subset. The earlier round-3 packet was recovered to check this preservation issue rather than claim a fresh independent discovery.

Full analysis: [structural audit](corpus/STRUCTURAL_SOURCE_AUDIT.md), [results](corpus/structure_audit_results.json).

## 4. Petras: a physical sequence and consequential reading repairs

The strongest new archaeological packet is **PE Zb 7 / P89/533 / SM 12069**. The official 2012 Petras volume was acquired in full. Hallager's original photographs, facsimile and text show two inscriptions on the same restored pithos. His published assessment is asymmetric: inscription b is certainly before firing; isolated A in inscription a appears to have been added afterward. [F6, pp. 270–271]

That conditionally excludes the narrow model that all its marks were applied before firing. It does not imply two proven actors: one person can act at different stages. Nor does a mark applied after firing have to denote a later transaction. It could still concern production, inspection or a batch. Marking time and denotation remain separate.

The primary source also differs materially from the frozen transcription:

| Object | Frozen index | Source-controlled analytical treatment |
|---|---|---|
| PE Zb 7 | A / JA-WA-PI 1 | A / JA-WA followed by a disputed sign and unresolved terminal mark. Proposed A100/102, alternatives AB21f and A306; numeral 1 is not secure in this edition. |
| PE Zg 6 / P00/139 | Stone object; I-NA divided from TE | Terracotta rod. First line I-NA-[unidentified]-TE is one edited group ending in a dot. |
| PE Wy 5 / PE Zg 5 | Separate tablet/stone rows | Identical concatenated glyph strings and a possible alias. Original inventory concordance remains missing; do not count two independent supports or collapse them as certain. |

The correct AB21 alternative is **f**, not the OCR's r. Source-specific uncertainty is retained: the 2012 entry does not establish a numeral 1, but it does not demonstrate that every numerical reading is impossible. The later human-sign/rebus proposal is documented at abstract level only. [F6; anchor ledger]

The investigation continued through the entire 370-page volume for exact inventory joins. It found a meaningful contextual observation: Tsipopoulou (p. 55) describes 36 North Magazines pithoi as probably storing oil, including the two inscribed examples. Warren (p. 358) reports about 20,000 litres collectively. Neither provides a target-specific sample, content observation or individual capacity for SM 12069 or SM 11906. Those group-level suggestions are retained, without turning them into a translation of A. [F6, pp. 55, 358]

The volume search used inventory and OCR variants, then inspected the relevant storage chapters. It did not find a source joining an inscription to a particular contents sample, person or transfer. This is a bounded result for the inspected volume, not proof that no such evidence exists anywhere.

Full packet: [archaeological report](anchors/RESEARCH_NOTES.md), [reading and physical overlay](anchors/EVIDENCE_OVERLAY.json), [volume join audit](anchors/VOLUME_JOIN_AUDIT.json), [source ledger](anchors/SOURCE_LEDGER.json).

## 5. The HT 31 material argument becomes narrower

C044 compared the first HT 31 vessel sign with a bronze cauldron and a particular fragmentary ceramic kiln waster. C045 pursued more serious ceramic competitors rather than simply repeating that comparison.

**Knossos MM IIA no. 532**, reproduced in Knappett 2025 Fig. 9a, is an exactly identified ceramic shallow rounded tripod bowl. Its actual drawing was obtained and independently inspected. This is a positive match for the general basin and tripod construction. Its body-side horizontal handle and tapered/splayed supports differ from the target's above-rim upright loops and approximately straight support strokes. Reconstructed dashed parts remain distinguished from extant outlines. [F7]

**Alatzomouri Pefka catalogue 534 / PAI 616** provides another control. Its catalogue describes a ceramic globular vessel with vertical handles and thin oval leg sections. The exact Fig. 71 was not obtained despite multiple legitimate routes. This is text-level component evidence, not an inspected full-form match or a failed comparison. Vertical handles generally and thinness in one leg-section dimension cannot individually prove metal. The body of one object and handles of another cannot be combined into an invented complete ceramic rival. [F8]

The nearest inspected combined configuration remains the bronze comparator, so a **conditional prototype preference** survives. Its two-versus-three handle discrepancy remains visible. The new evidence reduces the material-discriminating force of basin shape and tripod support by themselves. A material-neutral conventional vessel category remains a strong live alternative; PU-KO's meaning and heading-versus-entry scope remain unresolved.

Finally, the apparent increase from one to three A410 index attestations was audited. Literal frozen `*410-VS` returns HT 31, while the raw glyph also occurs in the Knossos ring record. A newer derivative contains two identical explicitly unread placeholders for that same ring. Three rows are two carriers, not three independent edited witnesses. The primary Anetaki overview confirms a tripod depiction but does not bind it to an independently known material. [F9; index provenance in the vessel ledger]

Full packet: [vessel comparison](vessel/VESSEL_COMPARISON.md), [A410 crosswalk](vessel/A410_CROSSWALK_RESULT.json), [source ledger](vessel/SOURCE_LEDGER.json).

## Research state and next discriminators

The useful changes are narrower permitted models, stronger source control and a new physical-stage packet. No percentage deciphered is assigned. No new administrative word meaning is counted. Several promising observations still fail to distinguish direction, role or referent; those unresolved alternatives are explicitly part of the result.

The next valuable observations are concrete:

1. **Petras:** a critical reading or autopsy resolving the disputed sign and terminal mark, plus an exact target-specific contents, production or use relationship. Firing-stage refinement alone will not identify a role.
2. **Fractions:** a controlled H/K reading and scope comparison, the original model code, or a new H/F relation that actually distinguishes surviving numerical alternatives. No repeated calculation of the same exposed bounds is necessary.
3. **Account revision:** a readable earlier numeral and replacement with independently controlled total/list scope and chronology.
4. **Vessel material:** Pefka Fig. 71 or another exact complete ceramic counterpart; more directly, an A410 occurrence whose actual referents have independently established material.

Access failures are documented without being used as archaeological negatives. PE1's numerical relation remains prior scholarship with unresolved transfer direction. GO Wc 3's device/quantity observations do not independently identify a responsible person or removal event. The already inspected KN Zg 58 overview and earlier Akrotiri and nodule packets were not rerun as new discoveries.

The previous frozen corpus, claims and evidence are preserved. New readings are analytical overlays. The current entry point, state, queue and registries now incorporate C045. Earlier source captures and archives retain their history. Computational reproduction checks arithmetic and file continuity, not ancient meanings. Full source books are retained separately; their identifiers and hashes are recorded in [source capture references](SOURCE_CAPTURE_REFERENCES.json).

## Principal sources

- **F1:** Godart and Olivier, *GORILA* I (1976), especially pp. 19, 27, 35, 37, 58–59, 64–65, 151, 169, 171, 197, 201, 211. [Access copy](https://lineara.xyz/papers/GORILA-Vol1.pdf). Primary edition; mirror is the access route.
- **F2:** Godart and Olivier, *GORILA* V (1985), corrigenda pp. 70–74. [Access copy](https://lineara.xyz/papers/GORILA-Vol5.pdf).
- **F3:** Corazza, Ferrara, Montecchi, Tamburini and Valério (2021), *Journal of Archaeological Science* 125, 105214. [DOI](https://doi.org/10.1016/j.jas.2020.105214); [university Version of Record](https://cris.unibo.it/retrieve/e1dcb336-9b0e-7715-e053-1705fe0a6cc9/Montecchi_JAS_125_2021.pdf).
- **F4:** Bourdeau (2026), “Linear A: how far the tablets can be read without knowing the language,” section 04. [Explicitly labelled unchanged mirror](https://ciphers.jic.io/en/lineara.html). Prior analysis, not an ancient edition.
- **F5:** Gurdzhi (2026), *Erasures, not errors*, draft v0.2. [Manuscript and repository](https://github.com/deemkeen/linear-a-arithmetic/blob/main/MANUSKRIPT_DRAFT_EN.md). Unreviewed proposal under audit.
- **F6:** Hallager (2012), “Literacy at Petras and three hitherto unpublished Linear A inscriptions,” pp. 265–275, in Tsipopoulou, ed., *Petras, Siteia: 25 years of excavations and studies*; contextual chapters cited above. [Official volume](https://tidsskrift.dk/MoDIA/article/download/127204/173518/268446).
- **F7:** Knappett (2025), “A space for time: Containers as space for duration,” Fig. 9a reproducing Macdonald and Knappett (2007), Fig. 3.32 no. 532. [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12662597/); [DOI](https://doi.org/10.1177/13591835251390166).
- **F8:** Betancourt and Brogan, pottery catalogue in *Alatzomouri Pefka* (2020), p. 73, no. 534. [Indexed institutional PDF](https://repository.cyi.ac.cy/bitstream/CyI/1134/1/AlatzomouriPefka_9781623034252.pdf). Catalogue text read; Fig. 71 not inspected.
- **F9:** Kanta, Nakassis, Palaima and Perna (2024), Anetaki overview, *Ariadne* Supplement 5, pp. 27–43. [Primary paper](https://ejournals.lib.uoc.gr/Ariadne/article/download/1841/1751/3474). Reinspection of an already known source, not a new ancient witness.

Detailed source lineage, exact hashes, read-versus-unread scope and retrieval limitations are preserved in the track ledgers.
