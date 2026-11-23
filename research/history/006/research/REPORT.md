# Linear A research — Round 6
## Testing KU-MI-NA and its proposed affixes against the actual boundaries of the text

**Verdict: useful hypothesis pruning, not a decipherment. No new English word meaning, action, or participant role has been established.**

This pass followed four linked investigations: the KU-MI-NA family; possible corroboration for final QE; a search for independently recombining beginnings and endings; and source checks on apparent ME and SE extensions. It did not stop at the first attractive match. Several proposed patterns became weaker when checked against the editions.

The most consequential result is that all five apparent four-cell patterns found by the specified index search depend on at least one cell that is not supported as a complete word by the citations audited here. Some of the apparently shorter forms are simply the beginning or end of a word written across two faces. This is a failure of a particular evidential shortcut, not evidence that Linear A lacks morphology.

The positive result is a more discriminating test for KU-MI-NA and two surviving, limited comparison targets: KA-PA / KA-PA-QE and RU-MA-TA / RU-MA-TA-SE. Neither is translated.

### Scope and notation

The executable screen uses the inherited **1,019-label derived index**, of which **946 unique labels** pass its syntactic filter. It is a discovery index, not a critical corpus: its labels omit some damage and reading uncertainty. Thirteen nonlexical or unreadable glyph entries were replaced with excluded placeholders in the preceding round. Its site field is not a complete distribution of occurrences.

This pass adds **29 observation rows covering 18 document identifiers**, including alternative views of the same text. These are not 29 independent inscriptions. Source checks are a selected subset of the index, not a physical re-examination of the corpus.

In this report, `[` or `]` indicates a broken boundary, `?` marks a doubtful reading, and an arrow between faces means preserved continuation. A vertical bar in a proposed analysis is our analytical division, not an ancient word separator. Sign labels such as KU, MI and QE are conventional transliterations; no new phonetic values are assumed.

## 1. What survived of the KU-MI-NA family

| Document | Edited expression | Context that is actually available |
|---|---|---|
| ZA 10 a.1–2 | A-KU-MI-NA | Written quantity 1 |
| ZA 10 a.3–4 | A-DU-KU-MI-NA | Written quantity 1 |
| HT Wc 3014 a–b | KU-MI-NA-QE | Modern joined reading across faces; CAP sign on the reverse; three seal impressions |
| HT 54 a.2 | ]KU-MI-NA-QE[ | Both boundaries missing; no complete additional word |

The two ZA 10 forms were independently checked against SigLA's researcher-maintained sign and sequence views as well as Younger's transcription. Their shared internal sequence is real at the level of those editions. The quantity is the same for both, and they occur on the same tablet. That removes a difference in the written quantity or site as a complete explanation of this particular contrast. It does not identify an infix, grammatical case, or the persons involved. [S01, S02]

The third form remains a legitimate comparison, but its segmentation needs its own evidence. The modern reading joins the four signs across two faces of the roundel. Three impressions are not automatically a written numeral three, and the goat sign does not automatically identify the preceding expression as a person's name. [S03]

### An older segmentation has to remain in the comparison

Nagy's 1963 article discusses `KU-MI-NA` on one side of a roundel and a “countermark qe-L67” on the other, under the older designation **Cr IV 5a**. His cumin proposal compares the expression with Linear B, while explicitly considering personal names, place names and commodities as contextual alternatives. [S04, p.187]

The layout makes this a relevant comparison with modern HT Wc 3014, but the old-to-modern identifier concordance was not independently established here. The records must not be counted as two independent attestations, nor should the older analysis be silently substituted for the modern edition. The competing possibilities are:

```
Modern joined analysis:   KU-MI-NA-QE | CAP
Alternative analysis:    KU-MI-NA | QE ...
```

A face change does not by itself establish a word break: section 3 gives an actual word continuing across faces. Conversely, agreement among the signs does not independently prove that final QE is a grammatical suffix.

The historical cumin comparison is not new to this project. Nagy revisited it in 2019; Raison's 1959 survey also records an older tentative cumin interpretation of a QE-bearing expression. Identifier systems and earlier sign readings require care. No lexical translation is adopted here. [S04, S05, S23]

### Competing interpretations are still live

A shared lexical base, related personal or institutional names, and a word plus separate annotation can each account for parts of the observations. The cumin comparison offers a lexical resemblance, but it does not explain all the surrounding material or establish transfer direction. A personal-name interpretation likewise lacks an independently identified bearer. We have no justified probability ranking among these meanings.

**Disposition:** keep KU-MI-NA as a candidate shared sequence; downgrade any claim that its prefixes and suffixes have already been shown to combine independently.

## 2. The precise missing test: a crossed pattern, not just three related strings

For a deliberately strict combinatorial test, provisionally accept the modern joined expression as one word and draw this table:

| Proposed beginning | No ending | Proposed QE ending |
|---|---|---|
| None | Not in the index as a bare form | KU-MI-NA-QE |
| A- | A-KU-MI-NA | Not in the index |
| A-DU- | A-DU-KU-MI-NA | Not in the index |

There is no fully observed two-by-two rectangle. We have different beginnings before the core and a different ending after it, but not their recombination.

I exhaustively enumerated the missing cells of this finite table. **No single new cell closes a two-by-two rectangle. Two are required, in any of three minimal combinations:**

| Minimal additional evidence set | What it would complete |
|---|---|
| Bare KU-MI-NA and A-KU-MI-NA-QE | None/A crossed with none/QE |
| Bare KU-MI-NA and A-DU-KU-MI-NA-QE | None/A-DU crossed with none/QE |
| A-KU-MI-NA-QE and A-DU-KU-MI-NA-QE | A/A-DU crossed with none/QE |

**These are unobserved strings in the packaged index, not newly found inscriptions or proposed restorations.** Reinterpreting the same roundel as both a bare word and an extended word cannot fill two cells independently.

A single new form could still be informative. Two are necessary only for this particular crossed-pattern diagnostic. Genuine morphology can be sparsely attested, restricted, or expressed by changes other than detachable prefixes and suffixes. Failure to close a rectangle neither disproves the family nor proves anything about the language's overall type.

Even a completed rectangle would be structural evidence, not a translation. Related names, compounds and other non-inflectional formations must still be compared with an inflectional analysis. Meaning would need its own contextual test.

**Reproduction:** `results/kumina_completion_test.json` lists the observed cells, exhaustive minimum sets, and assumptions.

## 3. Testing the diagnostic on the wider index exposed a false-pattern mechanism

The screen allowed a core of at least two signs and up to two signs before and after it. It searched every eligible label for a core occurring with two different beginnings and two different endings in all four combinations.

It returned **five candidate decompositions**, but only **three distinct sets of four full strings**. Several decompositions select overlapping parts of the same expressions; five is not five independent paradigms.

One apparent pattern is:

```
A  | SA-SA-RA | —
A  | SA-SA-RA | ME
JA | SA-SA-RA | —
JA | SA-SA-RA | ME
```

This looks like reusable initial material combined with an optional ME ending. The editions do not support that conclusion from the cited shorter forms:

| Index label | Source observation | Consequence |
|---|---|---|
| A-SA-SA-RA | PK Za 4: A-SA-SA-RA[ | The end is missing; absence of ME is not observed. |
| JA-SA-SA-RA | IO Za 16 a: JA-SA-SA-RA-; b: -ME | ME is preserved on the next face. It has not been omitted. |
| JA-SA-SA-RA | IO Za 2: JA-SA-SA-RA followed by a gap | A broken prefix of a word does not establish a shorter complete form. |
| SA-RA-ME | IO Za 12 b: continuation from JA-SA- on a | This is not an independently complete SA-RA-ME; two readings are also doubtful. |

Younger's commentary explicitly identifies the cross-face continuation on IO Za 12 and supplies the joined reading for IO Za 16. These are published observations, not newly deciphered strokes. [S08–S11]

Every one of the five candidate decompositions needs at least one of these unsupported complete-word cells. Masking the three index labels in a sensitivity run removes all five. None of the candidate grids is fully supported by this source audit.

That wording matters: **the mask is not a corpus-wide emendation**. A different, secure occurrence of one of those shorter words would require updating the result. I have not proved that such an occurrence cannot exist. The check establishes that the presently cited fragment or face segment cannot do the evidential work assigned to it.

### A countermodel with no optional ending

Start with only two hypothetical complete word types:

```
A-SA-SA-RA-ME
JA-SA-SA-RA-ME
```

Observe each once intact and once with only its prefix entered into a simplified index. The resulting four strings generate the same apparent optional-ME rectangle, although neither true word ever lacked ME.

This synthetic control is not a restoration of PK Za 4. It demonstrates that the index-level pattern has an alternative data-generating explanation. The actual continuation on IO Za 16 independently shows that the mechanism is relevant to these materials.

The sensitivity table varies the minimum core length from two to four signs and the maximum material on either side from one to three signs. The tested variants still produce no remaining rectangle after the same three-label mask. This is a finite descriptive search, not a p-value.

**Reproduction:** `results/rectangle_audit.json`, `rectangle_sensitivity.json`, and `boundary_countermodel.json`.

## 4. QE, ME and SE were then checked separately

The next iteration asked a simpler question: does the proposed addition recur on more than one independently established base? The index located the candidates; their cited occurrences were then checked for boundaries and uncertain signs.

| Ending screened | Minimum base length | Index comparisons | Both members complete and unqualified in the audited readings |
|---|---:|---:|---:|
| QE | 2 signs | 2 | 1 |
| ME | 3 signs | 4 | 0 |
| SE | 3 signs | 2 | 1 |

These are counts of matched string pairs under stated thresholds, not counts of all words ending in these signs. A sign at the end of a word is not necessarily a suffix. A candidate rejected by the strict filter may remain worth investigating conditionally.

### QE: one surviving comparison, different record positions

HT 6 has `KA-PA` in its opening heading and `KA-PA-QE` later on the same face, followed by `5 J E`. Both are complete in the consulted transcription. This is better evidence for an actual string difference than a fragment ending in QE. [S06]

It is compatible with a modifying or relational element, an attached particle, word formation, or different designations. It does not establish that both expressions refer to the same entity. The heading and entry have different document positions, but those positions do not independently name their semantic roles.

The other index pair, `SA-RO / SA-RO-QE`, fails to establish a complete extended word: the relevant occurrence on the small HT 73 fragment is `SA-RO-QE[`. Digital pages titled HT62, HT73 and HT62[+]73 reproduce the combined commentary. They do not supply three independent occurrences. The bare SA-RO member was not separately audited here because the broken extended member already blocks this comparison from confirming final QE. [S07]

**Disposition:** retain KA-PA / KA-PA-QE as a controlled comparison; do not translate QE as “and,” a grammatical case, or a transfer marker.

### ME: apparent replication does not survive the strict check

Two comparisons are the SASARA cases discussed above. The other two are:

- `I-JA-PA / I-JA-PA-ME`: the shorter cited occurrence is `I-JA-PA[` on IO Za 5. The complete longer expression on KH 7 therefore does not demonstrate addition of ME to an independently complete shorter form. [S14, S15]
- `A-RA-TU / A-RA-TU-ME`: the first is complete on ZA 7; the last sign of the roundel expression is explicitly doubtful. The latter also accompanies OVISf and six seal impressions. It remains a conditional comparison, but cannot be counted as an unqualified ME contrast. [S16, S17]

The latter is not disproved. Confirmation of the final sign would improve the reading-level evidence; a repeated contextual contrast would still be needed to identify its function.

### SE: one clear string comparison, one uncertain base

`RU-MA-TA` on HT 29 and `RU-MA-TA-SE` on ZA 20 are complete as edited. The first quantity is damaged/doubtful, but that does not make the word itself doubtful. This comparison survives the boundary screen. [S18, S20]

The candidate `DU-RE-ZA / DU-RE-ZA-SE` is weaker: KH 20 has a missing left boundary and a doubtful initial DU, with SE explicitly offered as an alternative reading. The right boundary is preserved, so it is not the same problem as a missing suffix; rather, the identity and completeness of the proposed base are uncertain. ZA 10 preserves the longer expression. [S19, S02]

Neither surviving pair fixes a meaning. A shared base with SE, a related name, a place-derived designation, and coincidental similarity remain alternatives. The cross-site distribution of one or two examples cannot establish a dialectal ending.

**Reproduction:** `results/suffix_audit.csv` and `suffix_audit.json`; uncertain quantities are stored separately from uncertain word signs.

## 5. What is new in this project, and what is not

The new work here consists of the executable finite-table completion result, the exhaustive bounded rectangle search, its nested-pattern deduplication, and the source-linked failure checks for the selected cells and suffix pairs. These are results of this pass, not established decipherment discoveries.

The inscriptions, cross-face readings and historical cumin comparison are published evidence. The investigation of inflectional patterns and the I-*301 candidate root also predates this project. Thomas's manuscript expressly starts from assumptions about word order and verbal structure and labels its conclusions tentative. Repeating its hypotheses does not independently establish them. [S21]

Publication priority for the exact computational checks has not been established. A targeted literature review is not a proof that nobody has previously made an equivalent observation. No claim of a newly deciphered morpheme, noun, verb, or sentence is made.

## 6. A concrete, falsifiable research target

The immediate target is no longer “find another similar-looking word.” It is **find a securely bounded occurrence that distinguishes a missing ending, a face continuation, an independent countermark, and a genuine morphological contrast**.

For KU-MI-NA, the minimum completion sets in section 2 specify which combinations would strengthen independent recombination. For ME, a secure new occurrence of a genuinely shorter form or confirmation of the doubtful roundel sign would change the audit. For QE, more complete base/QE comparisons in matched record positions could distinguish a general operation from a particular name relationship. These are evidence requirements, not predictions that an excavation must deliver them.

A future candidate action or participant role must then be tested separately. Recognizing repeated names or inflectional shapes cannot by itself choose between giver and recipient. None of this pass's observations independently assigns an action or that directional relationship; the data fields for both remain null.

### Research decision

Keep the KU-MI-NA shared-sequence hypothesis active but stop treating its three forms as an established prefix–suffix paradigm. Retain KA-PA / KA-PA-QE and RU-MA-TA / RU-MA-TA-SE as limited source-checked comparisons. Preserve A-RA-TU-ME? as a conditional reading target. Do not spend evidential credit on optional-ME grids built from broken words or face segments.

That is progress in the reliability and specificity of the attempt. It is not progress that can honestly be described as reading a new Linear A sentence in English.

## Reproducibility and access limits

Run `python code/reproduce.py` from the extracted bundle. The substantive screen and tests use only Python's standard library. The supplied report is readable offline. Regenerating its HTML uses the optional `mistune` package, but that is not required to reproduce the calculations.

The 24 implementation tests include positive controls, a fragment-generated false-grid control, preservation of reading uncertainty, the minimum-completion enumeration, and checks that no semantic result is silently inserted. Passing tests verifies those program behaviors—not the truth of a decipherment.

Source text was available through scholarly websites, GitHub-hosted transcriptions and research retrieval tools. Attempts to render PDF pages and inspect the roundel facsimiles did not succeed in this pass. Consequently, this report makes **no new stroke-level judgment, space measurement, or physical joining claim**. The inherited index is manually materialized rather than a byte-exact copy of its upstream file; its provenance and checksum are included.

Ancient sign strings and quantities are recorded as data with attribution. This bundle does not redistribute modern source PDFs, photographs, facsimiles, or font files.

## Sources

The source register below is generated from `data/sources.json`. Source identifiers in the text refer to these entries; access qualifications apply even when the original page is linked.

<a id="s01"></a>

**S01. Salgarella and Castellan, SigLA: ZA 10a.** [researcher-maintained sign database](https://sigla.phis.me/document/ZA%2010a/). 29-sign view and sequence view Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s02"></a>

**S02. John G. Younger, ZA10 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA10.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s03"></a>

**S03. John G. Younger, HTWc3014 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HTWc3014.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s06"></a>

**S06. John G. Younger, HT6 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT6.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s07"></a>

**S07. John G. Younger, HT62[+]73 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT62[+]73.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s08"></a>

**S08. John G. Younger, PKZa4 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/PKZa4.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s09"></a>

**S09. John G. Younger, IOZa16 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa16.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s10"></a>

**S10. John G. Younger, IOZa12 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa12.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s11"></a>

**S11. John G. Younger, IOZa2 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa2.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s12"></a>

**S12. John G. Younger, IOZa6 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa6.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s13"></a>

**S13. John G. Younger, PKZa11 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/PKZa11.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s14"></a>

**S14. John G. Younger, IOZa5 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa5.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s15"></a>

**S15. John G. Younger, KH7 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KH7.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s16"></a>

**S16. John G. Younger, HTWc3024 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HTWc3024.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s17"></a>

**S17. John G. Younger, ZA7 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA7.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s18"></a>

**S18. John G. Younger, HT29 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT29.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s19"></a>

**S19. John G. Younger, KH20 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KH20.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s20"></a>

**S20. John G. Younger, ZA20 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA20.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s24"></a>

**S24. John G. Younger, HT54 transcription and commentary (digital mirror).** [scholarly transcription / commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT54.html).  Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s04"></a>

**S04. Gregory Nagy (1963), Greek-like Elements in Linear A, GRBS 4, 181–211.** [primary research article](https://grbs.library.duke.edu/index.php/grbs/article/download/11991/4031). p. 187, item 1: Cr IV 5a; ku-mi-na on one side, qe-L67 countermark on the other Access: PDF text obtained through Exa; PDF rendering/download attempts failed. No plate inspection.. Consulted 2026-09-06.

<a id="s05"></a>

**S05. Gregory Nagy (2019, corrected 2020), Minoan and Mycenaean fig trees.** [author retrospective on earlier research](https://classical-inquiries.chs.harvard.edu/minoan-and-mycenaean-fig-trees-some-retrospective-and-prospective-comments/). §§1–3; older corpus identifiers not automatically equated with modern ones Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s21"></a>

**S21. Rose Thomas, Some reflections on morphology in the language of the Linear A libation formula (author-posted manuscript).** [primary research manuscript](https://www.finnishsyntax.co.uk/wp-content/uploads/sites/3/2022/01/Reflections_on_Morphology_in_the_Language_of_the_Linear_A_Libation_Formula.pdf). Explicit assumptions in abstract; nominal/verbal alternatives in body. Bibliographic indexing identifies Kadmos 59 (2020), 1–23, DOI 10.1515/kadmos-2020-0001; final publisher version not inspected. Access: Full parsed PDF inspected. web screenshot calls failed invalid-ref resolution; download also failed. File carries placeholder page/DOI header.. Consulted 2026-09-06.

<a id="s22"></a>

**S22. Salgarella and Castellan, SigLA methodological description.** [primary project methodology](https://www.inscribercproject.com/SigLA/paper.html). Epigraphic uncertainty, sign function and limitations of existing transcriptions Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

<a id="s23"></a>

**S23. Jean Raison (1959), Aux approches du linéaire A.** [historical scholarly survey](https://www.persee.fr/doc/bude_0004-5527_1959_num_1_3_3865). p.323: ku-mi-na-qe with tentative et du cumin interpretation and old HT53 designation; identifier mapping not verified Access: Full text inspected through research tools; no new physical-object reading. Consulted 2026-09-06.

