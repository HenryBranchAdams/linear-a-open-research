# Linear A — Iteration 34

## Repeated labels across graphic categories, and the missing action-and-role anchor

**Completed 16 October 2026.** This iteration continued the multi-agent investigation after Iteration 33. It established two source-checked contrasts in the signs that follow repeated labels, tested the physical division of the HT86/95 cohort, and investigated whether archaeological context or sealing mechanics could identify an action independently. **No construction yet has independently established action and participant roles.**

The strongest new result is a constraint on interpretation. The exact sequence conventionally read **DA-ME** is followed by different grain compounds on HT86a and HT120. The sequence **KI-RE-TA-NA** occurs before an anthropomorphic sign on HT108 and a grain compound on HT120. DA-ME therefore rejects an invariant exact-compound association; KI-RE-TA-NA rejects an invariant broader graphic-family association under the specified readings. Neither result establishes that the sequences name people, that repeated spellings identify the same historical referent, or that the records describe contributions rather than allocations.

The work was divided among an archival-source agent, a physical-role-evidence agent, an independent reviewer, and the lead investigator responsible for the new computation and synthesis. The source leads were followed through original editions. The reviewer reconstructed the results and identified two implementation issues, both corrected before release. Source qualifications and the unchanged discovery snapshot are retained with the executable analysis.

## 1. What actually changed

| Investigation | New result | Limit |
|---|---|---|
| DA-ME on HT86a and HT120 | Two directly following, different grain compounds, with a published shared Hand 6 attribution | Exact written sequence and graphic association; no identity or material-subtype decoding |
| KI-RE-TA-NA on HT108 and HT120 | Source-checked anthropomorphic-family versus grain-compound-family contrast | The database's uncertain VIR+[?] alias remains unchanged; no personal-name or actor-role claim |
| HT86a/95a layout | The retained five-label cohort occupies two blocks, 3+2, on HT86a and one visible list on HT95a | Commodity inheritance is conditional; HT95b's damaged interval prevents unqualified scope propagation |
| Archival context | Complete access to the 2019 monograph and its published diary transcriptions; more precise evidence limits | No tablet-specific physical packet, event sequence, or direction anchor recovered |
| PHWa32/PHWa52 | A concrete contact-versus-attachment rival, explicit source reading branches, and a reported seal link across media | No independently identified source, recipient, issuer, or written action |
| Corpus coverage | Existing Anetaki entries are sparse; the new supplement uses different counting units | No complete new transcription or defensible coverage percentage |

This is not a rerun of the Iteration 33 room-conditioned sampler or of the older 20:10 quantity comparison. No quantity values enter the new category or layout tests. The scholarly texts and ancient objects are already known. The contribution is the project's newly executed, source-graded comparison and the resulting restrictions on models; bibliographic priority is not claimed.

## 2. DA-ME: a narrow model with a decisive counterexample

The two relevant entries are:

| Object | Conventional sequence | Following conventional sign alias | Written integer shown here for locating the entry | Original edition |
|---|---|---|---:|---|
| HT86a | DA-ME | GRA+B | 20 | GORILA I, p135, line4 |
| HT120 | DA-ME | GRA+K+L | 74 | GORILA I, pp204–205, lines1–2 |

The original page images were inspected. The comparison uses the exact repeated sequence and the difference between the two following compounds. It does not require the values 20 and 74 to describe equivalent units, the same batch, or related transactions. On HT120, the edition's physical line break falls within the entry. Literal adjacency in the normalized index therefore means consecutive tokens in reading order, not three signs on one physical line. [S1]

The tested model can be written as a functional dependency: a label uniquely determines its immediately following commodity-sign category. DA-ME violates that dependency because its two verified occurrences have different categories. This is a direct contradiction of the restricted model; a statistical significance test is unnecessary.

The relevant “category” is graphic. GRA+B and GRA+K+L are conventional aliases that distinguish written compounds. This test does not establish a botanical difference, processing stage, quality grade, or metrological conversion between them. A broad word for grain could be compatible with both. So could a context-sensitive qualifier, an account, a place, an office, a person, or distinct homonyms. Rejecting the fixed-sign association leaves those alternatives open.

GORILA's hand concordance assigns both objects to Hand 6; the newly accessed 2019 discussion independently retains that attribution. This reduces one possible source of variation between the two records, but it is still a scholarly attribution. It does not make the occurrences contemporaneous or identify one historical person. HT95 remains unattributed. [S1, S2]

### A bounded census prevents selective reporting

The new code examined all **205 records marked Tablet with an HT prefix** in the unchanged 1,721-record snapshot. The primary rule requires three consecutive indexed tokens: a multi-component hyphenated label, an allowed commodity alias, and a recognized quantity cue. It retains each occurrence, its original indices, the complete compound alias, the raw sign span, and separate flags for the label/commodity pair and the wider amount span.

This is a transparent discovery rule, not a complete linguistic parser. It excludes single-sign labels, plus-containing label compounds, mixed chunks such as I-GRA+PA, and sequences interrupted by dividers or a horizontal rule. A second tier allows only newline tokens to intervene. It never skips damage, a divider, or a section boundary. All exclusions are retained for inspection.

| Branch | Eligible occurrences | Index records | Distinct labels | Labels with conflicting following aliases |
|---|---:|---:|---:|---:|
| Literal adjacency, all indexed candidates | 57 | 34 | 41 | 4 |
| Literal adjacency, label/commodity pair unflagged in index | 47 | 29 | 34 | 3 |
| Literal adjacency, whole retained span unflagged in index | 41 | 24 | 30 | 2 |
| Literal plus newline-only, all indexed candidates | 59 | 36 | 42 | 4 |

The two unflagged sensitivities have the same counts in the newline-expanded tier. “Unflagged” always describes this index, not certainty in the ancient reading. [D1]

Every primary collision is reported: **DA-ME, KI-RE-TA-NA, KU-RO, and SA-RA₂**. KU-RO belongs to an explicitly annotated operator-control set. Saying that the other three fall outside that set does not establish that SA-RA₂ is semantically a non-operator. These familiar wider contexts are useful controls; their presence is not presented as a newly discovered meaning.

DA-ME survives both automatic flag sensitivities and has its own edition-level check. The disappearance of the KI-RE-TA-NA collision under the pair-flag sensitivity motivated the more careful source follow-up below; its unflagged HT120 occurrence remains. There are no p-values, identity probabilities, or percentages deciphered in this analysis.

## 3. KI-RE-TA-NA: resolving the level of uncertainty

The census places KI-RE-TA-NA in several graphic contexts, including a flagged HT2 entry. Rather than silently accepting every index string, the source follow-up checked **HT108** against GORILA I pp174–175 and **HT120** against p205. This was retrospective checking of a candidate identified by the census, not a held-out prediction.

| Witness | Source-supported graphic observation | Treatment of uncertainty |
|---|---|---|
| HT108, upper section | KI-RE-TA-NA is followed by an anthropomorphic A100/102-family sign and 1; a GRA+H entry and 70 follow before the horizontal divider | Detailed human-form variant, sex and any adjunct interpretation remain unresolved |
| HT120, lines4–5 | The identical four-sign sequence is followed by the compound conventionally called GRA+B and 60 | No dependence on carrying its scope to the following GRA+PA entry |

The archival-source agent, lead investigator and independent reviewer support the contrast between the sign families. The exact raw index alias **VIR+[?]** is preserved. Its question mark is not an ancient sign. The inspected original does not visibly mark that anthropomorphic sign as lost or questioned, but the sources inspected do not explain exactly why the index chose that alias. It would be unjustified to invent a damaged adjunct or a sex distinction to explain it. [S1; D2]

The separate family audit therefore uses only the source-supported possible families. The anthropomorphic-family observation on HT108 and the AB120 compound-family observation on HT120 have no common allowed family. Under these readings, an invariant following graphic-family model fails for the exact KI-RE-TA-NA sequence. The automatic exact-alias census and its flags do not change.

This is a stronger category contrast than DA-ME's two grain compounds, but it does not solve the referent. A label adjacent to a counted human figure might name that person, a group, a place from which personnel are registered, an account, or a function. Even accepting a personal-name analysis would not determine whether the person contributes, receives, supervises, owes, or is merely counted. The new observation is useful because it constrains a model at the level the source supports.

The unchecked or damaged HT2 witness was not needed to establish this result. No numerical ratio was fitted between personnel and grain; no ration period, conversion or economic event was supplied by assumption.

## 4. The five-label cohort changes its layout grouping

Iterations before34 had already identified the recurring cohort. Iteration33 tested its distinctiveness under room membership and incidence margins. The new question is whether that cohort can simply be treated as one invariant header/commodity block.

The source-checked layout gives:

| Visible block | Header | Explicit commodity context | Retained cohort labels |
|---|---|---|---|
| HT86a, above the horizontal rule | A-KA-RU | GRA+K+L at KU-NI-SU | KU-NI-SU, SA-RU, DI-DE-RU |
| HT86a, below the horizontal rule | A-DU | GRA+B at DA-ME | DA-ME, MI-NU-TE |
| HT95a, one visible list | DA-DU-MA-TA | Initial GRA | DA-ME, MI-NU-TE, SA-RU, KU-NI-SU, DI-DE-RU |

The first two groups are disjoint and together contain the five retained labels: **3+2**. HT95a contains all five in one visible list. The full upper HT86a block also contains QA-RA₂-WA, while the HT95a list contains QE-RA₂-U. These two distinct strings remain separate; neither is silently merged into the other or used in the five-label cohort. [S1; D3]

The computation validates each manually mapped header, label, commodity and divider position against the frozen input. Its disposition is derived from the resulting partition. Commodity carryover beyond an explicitly adjacent entry is a separate bounded-scope assumption. The physical division itself is sufficient to reject the strongest claim that the entire retained cohort always occupies one block.

HT95b is deliberately not made into a clean third column. Its line2 contains uncertain traces between SA-RU and DA-ME in the original edition. A continued A-DU scope and a commodity reading beyond that interval are not independently secured. Leaving those fields unknown is consequential: otherwise an apparent three-way comparison would contain a context that the analysis itself had supplied.

This result does not identify the headers as recipients. It shows that repeated co-membership and invariant local grouping are different propositions. A set of recurring persons, places, accounts or categories can be distributed differently across records. The known numerical regularities still do not identify which possibility is correct.

## 5. What full archival access resolved

The complete **Montecchi 2019 monograph** was recovered from CNR's open repository. It supplies the contextual and scribal discussion missing in33, together with published excavation-diary transcriptions. The inspected material does not identify HT86/95 as a tablet-specific packet or establish a before/after sequence. The transcribed diary allows several original deposits and dispersal. The two elevation statements remain source-specific: the 1977 synthesis describes Room 7 finds above the threshold; the 1912 Room 9 account, accessed through the 2019 transcription, says below it. Neither statement is assigned to individual HT86/95 find points. [S2, S3]

The full discussion also withholds an evidential A-DU–Bastione-granary link and permits both predetermined allocations and fiscal collection. No HT120 conversion equation was found in the targeted sections. Militello (2011) remains unavailable in full through the inspected routes. [S2]

The practical implication is that the next account test needs a different kind of observation. Increasing the number of co-occurrences, tightening the room pool, or adding another equal quantity cannot by itself supply chronology or direction. A source-specific stock change, a transaction-linked receipt, or a physical relationship with an identified consignment could do so, provided the relation connects to a stable written designation.

This bounded negative is more informative than an unspecified access failure. The 2019 source gate is now completed for the inspected questions. It should not be reopened merely as “obtain the book.” Conversely, the result is not a claim that no relevant archive information exists anywhere. The exact pages and access levels—including later transcription versus original manuscript inspection—are retained in the source ledger.

## 6. Phaistos: contact does not yet identify a document or a role

The external-role branch examined PHWa32, a hanging nodule, because material contact might offer evidence independent of numerical or morphological interpretation. The original 2023 report describes tentative papyrus-like contact and awaits specialist results. On the same printed page, PH12b's impressions are interpreted as contact with a skin/parchment-covered working surface. That supplies a concrete competing mechanism for an organic trace. It does not show that PHWa32 was made in the same way or disprove attachment to a document. [S4]

The distinction matters because a physical trace must first identify the relevant relationship. Contact with organic material can be compatible with several histories. To select a written-document attachment, one would need object-specific attachment geometry, surviving writing, or similarly discriminating evidence. Even secure document attachment would not automatically identify the inscription's named issuer, sender or recipient.

The reading also retains two explicit source branches. SigLA's stored third-sign record gives **SU-KI-RA-TA**, with AB60. The2023 report and Montecchi (2017) use **SU-KI-RI-TA**. The GORILA II plate is printed p90, web selector150. No fresh adjudication of the third sign is claimed. The digital certainty markup cannot erase the published alternative, and the proposed place comparison cannot choose the sign it needs. [S4, S5, S6]

Even granting the RI reading and a place identification would not settle direction: Montecchi (2017) explicitly retains both receipt from and dispatch to the proposed place. An independently established place name would be valuable, but identifying a place and assigning it a source/recipient role are separate achievements. [S5]

PHWa52 provides another concrete link. Hallager's original edition reports that its dog-head seal also stamped two small-box sealings. It qualifies the AB131a reading and its possible WINE value, and derives the suggested room assignment from catalogue practice. The bridge concerns a sealing device across media; it does not establish one named user or a direction. [S7]

The resulting evidence packet keeps action and participant fields null. Its next discriminators are precise: completed material results, attachment topology, accessible RI/RA apparatus, exact linked box-sealing identities, and a transaction sequence that constrains direction. Which evidence is required depends on the selected object and role model. A seal motif or an organic impression does not already supply these missing relations.

## 7. Coverage check: sparse entries are not negative attestations

The Anetaki ivory material remains a known lead from earlier work. The original overview treats the ring and handle separately and does not provide all the critical sequences needed for a new matched-text or fraction-order computation. A renewed reading of that overview therefore does not create another parallel translation or a new discovery of the objects. [S8]

The index check is concrete: KNZg57a has 17 nonblank normalized token slots; KNZg57b has no normalized tokens despite 10 raw slots; KNZg58 has one empty slot in both representations. These are representations of incomplete entries, not complete transcriptions against which lexical absence can be tested. [D4]

CNR's May 2025 announcement describes the 2024 RILA supplement as adding 107 documents and 427 signs, with totals of 1,534 inscriptions and 7,574 signs. The project's 1,721 index records use a different unit. Without an object/face/inscription crosswalk, subtraction or a coverage percentage would be meaningless. The inspected repository attachment is restricted frontmatter/index, not a recovered full supplement. No full supplement or later complete Anetaki edition was claimed as read. [S9]

## 8. Review, reproducibility and retained limits

The independent reviewer reconstructed every eligible occurrence and exclusion, all six census branches, the collision comparisons, the source-mapped layout blocks, and the family contrast. **111 checks passed.** The reviewer also inspected the critical original pages. This validates the documented reconstruction, not an interpretation of the language.

Two defects were corrected during review. The first implementation attempted to identify fraction signs through a Unicode name prefix that does not exist. It now uses the official chart's explicit U+10740–U+10755 group, without adopting numerical values. The correction recognizes an HT129 tail as fraction signs and changes none of the census totals. The second implementation emitted the layout-model disposition as fixed text; it now derives it from the validated block mapping, including negative regression cases. Both corrections and their effects are recorded. [S10; D5]

The portable checkpoint preserves the exact prior checkpoint and all 67 inherited claim records. Six new claim records and four experiment records are appended, giving 73 claims and 22 experiments. Source entries preserve access status; their count is not a count of independent ancient witnesses. The immutable snapshot retains its original SHA-256:

`9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`

Fresh extraction verifies the manifest, reproduces the small analyses, and checks continuity. The package contains the raw discovery index, explicit human-coded observations, code, results, source locators/digests, review, and cumulative research context. Newly acquired full external publications and page images are not redistributed. Re-examining a source requires the cited edition; reproducing a calculation uses the retained observations. Earlier archive paths retain their historical scope.

## 9. The next evidence decision

The most useful outcome is a more constrained search. Exact repeated labels can occur across graphic categories, and the familiar cohort does not stay within one invariant block. These facts support pursuing recurring designations across different administrative contexts. They do not authorize a translation of those designations or their grammatical roles.

The next candidate should be selected for an external relationship that a role model must respect: a demonstrated attachment to identifiable goods, a linked stock sequence with independently known order, or another record that fixes who supplied or received something. Its inscription, referent bridge and physical relation must each survive source review. A new morphological or numerical pattern is useful only if that added evidence makes competing roles predict different observations.

The completed 34 tests should not be rerun as another advance without new evidence. The remaining task is to obtain a discriminating relationship, then see whether a proposed construction predicts it on a genuinely unused witness. Until that happens, the defensible result is a set of sharper constraints and source-checked candidates.

## Sources and evidence files

**S1.** Godart and Olivier, GORILA I: [p135 / HT86](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=171&volume_number=21), [p155 / HT95](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=191&volume_number=21), [p175 / HT108](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=211&volume_number=21), [pp204–205 / HT120](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=241&volume_number=21). Hand attribution: GORILA V pp85–86, retained in `data/scribe_metadata.json`.

**S2.** Montecchi, *Contare a Haghia Triada* (2019), especially pp66,68,82,85,120–121,368–375: [CNR repository](http://eprints.bice.rm.cnr.it/23866/). Full access and page mappings: `agents/archive_context/source_ledger.json`; component follow-up: `agents/archive_context/component_check.json`.

**S3.** Halbherr, Stefani and Banti, *Haghia Triada nel periodo tardo palaziale*, ASAtene 55 (1977; published 1980), p258: [official institutional linking page](https://www.scuoladiatene.it/el/apo-to-1971-eos-to-1980/1977.html). Selected original OCR accessed; no full PDF or original notebook paragraph inspected.

**S4.** Notti and Greco, epigraphic section in *Scavi della missione archeologica italiana a Festòs*, ASAtene 101 (2023), pp506–507: [institutional PDF](https://cris.unibo.it/retrieve/f31e104d-26f2-44d5-951e-178816f7ebe9/Annuario%20Scuola%20Atene%202023_Scavi%20di%20Fest%C3%B2s.pdf).

**S5.** Montecchi, *Classification, Use, and Function of Hanging Nodules in the Neopalatial Administrative Practices*, AA 2017/1, especially p11: [publisher PDF](https://publications.dainst.org/journals/aa/article/download/2025/6624).

**S6.** [SigLA PHWa32 third-sign record](https://sigla.phis.me/document/PH%20Wa%2032/index-3.html); GORILA II p90, selector150. Source branches and hashes: `agents/role_anchors/SOURCE_LEDGER.json` and `CANDIDATE_OBSERVATIONS.json`.

**S7.** Hallager, *Four inscribed hanging nodules in the Heraklion Museum* (1995), pp11–13: [original publication](https://tidsskrift.dk/pdia/article/view/15453).

**S8.** Kanta, Nakassis, Palaima and Perna, Anetaki overview, Ariadne Supplement 5, pp27–43; copyright 2024, online 2025: [publisher](https://ejournals.lib.uoc.gr/Ariadne/article/view/1841).

**S9.** [CNR announcement, 20 May 2025](https://www.cnr.it/en/news/13529/a-major-addition-to-the-linear-a-corpus) and [RILA-S1 institutional record](https://iris.cnr.it/handle/20.500.14243/544142). Metadata and access only, not a full supplement reading.

**S10.** [Unicode Linear A chart](https://www.unicode.org/charts/PDF/U10600.pdf), final page, fraction-sign group; numerical values not used.

**D1–D5.** `results/commodity_context_results.json`; `results/graphic_family_results.json`; `results/source_scope_results.json`; `results/coverage_results.json`; `agents/review/REVIEW_CHECKS.json`. The full row/exclusion tables, exact source overlay and analysis decision record accompany them. These are project computations and explicit human-coded evidence, not new ancient documents.
