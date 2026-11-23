# Linear A: testing a missing-word hypothesis

**Research date:** 4 September 2026  
**Status:** A new candidate to investigate, not a decipherment or a verified claim of publication priority.

## Result in one paragraph

A damaged ritual inscription, **IO Za 16**, preserves a sign labelled **\*123** immediately before **JA-SA-SA-RA-ME**. The consulted transcription leaves its left boundary broken. Meanwhile, the administrative expression **TA-I-\*123** is attested on HT 9 and HT 39. I tested the counterhypothesis that the ritual fragment preserves the ending of that expression rather than a standalone commodity sign. Both interpretations fit the encoded surviving signs and boundaries. **Only one sign overlaps: the proposed TA-I is entirely conjectural.** This is a concrete reading target and a warning against treating this particular fragment as an unqualified semantic anchor. It is not a recovered word or English sentence. [S1–S3]

A second comparison connects a preserved four-sign sequence in another ritual inscription to administrative records and a published possible Linear B personal-name parallel. That improves the route toward identifying a *kind of participant*, but does not establish whether the participant gives, receives, owns, or consecrates something. [S4–S6]

## Scope: what was actually examined and executed

This continuation uses **19 manually curated administrative word occurrences on four tablets**, plus **two selected ritual fragments**. Eighteen account occurrences are fully preserved according to the consulted readings, representing **14 distinct complete sign groups**. The remaining occurrence is retained in the data but excluded from exact preserved-only matching because its I sign is doubtful. This is a deliberately selected diagnostic sample, not the complete Linear A corpus.

The six objects represented are HT 9, HT 39, HT 47, HT 119, AP Za 2, and IO Za 16. Word identity, sign uncertainty, and boundaries are recorded separately. Numerical strings are contextual metadata: a quantity following an account label is not converted into the number of people named by that label.

Most readings come from John Younger's scholarly transcription/commentary, mirrored in LinearA Explorer and referring to GORILA or the relevant original edition. The mirrors are not independent editions. I also inspected the author-posted full-text extraction of Davis and Valério's 2020 study. The low-resolution IO Za 16 facsimile was viewed, but not measured or treated as a high-resolution autopsy. The original two-page IO Za 16 publication was located but could not be retrieved. That is a real limit on the proposed reading's epigraphic assessment. [S1, S7]

The executable analysis has three parts: boundary-aware matching, preserved-subsequence comparison, and an explicit semantic countermodel check. No language-family model, statistical significance test, random hold-out evaluation, or corpus-wide frequency analysis was run.

## 1. A word-ending alternative for IO Za 16

### Observation versus interpretation

The consulted reading is schematically:

```text
Broken left edge → *123 • JA-SA-SA-RA-ME • U-NA-RU-KA → break
```

The word divider after \*123 is present in the transcription. A boundary before it is not preserved. The later NA-SI supplied by the edition across the right-hand break is deliberately excluded from this excerpt. Younger's commentary also gives the reading AROM for \*123, invoking a possible aromatic-commodity value. [S1]

The accounting records supply a different use of this sign:

| Document | Relevant sign group | Status in the consulted reading |
|---|---|---|
| HT 9a.4–5 | TA-I-\*123 | Preserved |
| HT 9b.4 | TA-I?-\*123 | I doubtful; excluded from strict matching |
| HT 39.1 | TA-I-\*123 | Preserved |

Younger's HT 9 commentary explicitly discusses a phonetic use of \*123 in this group, as distinct from its possible relationship to the Linear B aromatic logogram. The group itself and that distinction are existing scholarship. [S2–S3]

### The counterhypothesis

```text
Candidate A: ... | *123 | JA-SA-SA-RA-ME | ...
                 standalone sign

Candidate B: ... | [TA-I-]*123 | JA-SA-SA-RA-ME | ...
                   two lost signs
```

The square brackets in Candidate B mark **my conjectural addition**, not signs read on IO Za 16 and not an accepted restoration. The proposal assumes that an independently attested three-sign group could have been interrupted by the fracture.

This is a useful candidate because it is not an invented string selected to resemble an English or foreign word. Its proposed complete form is attested elsewhere. Nevertheless, matching a single surviving final sign is weak evidence for a specific completion. Other unexamined words or unattested expressions could end with the same sign. Candidate B cannot be ranked above Candidate A from this match alone.

### Actual executable result

The matching program searches the 14 complete, preserved sign groups in the selected administrative inventory. **TA-I-\*123 is its sole multisign completion of the visible IO Za 16 group**, supported by the two preserved occurrences above. This describes the selected inventory; it is not evidence that it is the only possible completion in the entire language.

I then changed only one condition in a counterfactual test: suppose a preceding word boundary were actually observed.

| Encoded evidence | Standalone \*123 | Ending of TA-I-\*123 |
|---|---|---|
| Current transcription: left boundary unpreserved | Compatible | Compatible |
| Hypothetical surviving divider directly before \*123 | Compatible | Incompatible |

The code checks sign-and-boundary compatibility, not whether a missing fragment physically existed or could accommodate a particular inscription. No dimensions were inferred from the thumbnail facsimile.

### What this changes

On the evidence encoded here, the sign is not automatically a standalone commodity merely because it resembles a commodity sign. A broken word could leave exactly the same visible ending.

Consequently, an argument that uses IO Za 16 as independent proof of a commodity occupying this position needs an additional premise establishing the sign's standalone status or logographic function. That premise cannot simply be the desired translation of the surrounding formula.

This does **not** refute the aromatic interpretation. It identifies an alternative that should be checked against the original edition, original object, high-resolution images, and any joining fragments before this context is used as decisive semantic evidence.

### Falsifiers and supporting observations

A witnessed divider immediately before \*123 would exclude this particular lost-prefix completion. A secure join showing different preceding signs could also exclude it. A join preserving TA-I immediately before \*123 without an intervening divider would support the proposed sign group. Even that result would not establish whether the group names a person, place, institution, title, or something else.

Failure to recover any missing fragment is not a falsifier. Neither is a small surviving fragment by itself: the size and extent of the lost portion remain an independent question.

## 2. The strongest identity connection is not yet a giver identification

The relevant comparison is:

```text
HT 47 / HT 119:       KU-PA3-NA-TU
AP Za 2:       ]I?-   KU-PA3-NA-TU-NA-TE[
Published Linear B parallel: KA-PA3-NA-TO
```

The administrative-to-ritual comparison is explicitly made in Younger's AP Za 2 commentary. Davis and Valério independently discuss the possible relationship between the Linear A group and the Linear B personal name KA-PA3-NA-TO on KN As 1516. These are **published connections**, not discoveries attributable to this continuation. [S4–S6]

The implemented matching test confirms that the four relevant signs survive as a consecutive span in AP Za 2 without relying on its doubtful initial I. It also records the subsequent NA-TE as visible material. However, AP Za 2 is broken after TE. Thus the result is not “a complete -NA-TE suffix has been deciphered.” The expression may be longer, compound, differently segmented, or derived in some other way.

The Linear A/B comparison has two differences in its conventional sign labels: KU versus KA and TU versus TO. The published phonological explanation is a hypothesis, not permission to change those labels freely in unrelated words. Nor does a related personal name identify the same historical individual in both corpora. [S6]

### A dependency that must remain visible

Younger's commentary proposes reversing AP Za 2's fragment order **conditional on** the extended expression being a personal name or comparable expression, thereby fitting it into the familiar formula. [S4]

That proposal may be worthwhile. But the following inference would be circular:

```text
Assume a personal name → reorder fragments to the expected name slot
Expected name slot → claim independent proof that this is the donor
```

The onomastic comparison provides a separate reason to investigate a personal designation. It does not make the proposed fragment order an independent observed fact, and it does not give the designation a donor role.

### What survives

The four-sign correspondence is a robust textual comparison within the consulted transcriptions. A connection to a personal designation is a serious published possibility. Morphological analysis of the extension is worth testing. **The action, grammatical case, and direction of transfer are still unassigned.**

This distinction gives a better research target than a forced translation: seek another securely complete occurrence of the extended expression or its base in a context whose participant role is established independently.

## 3. A deliberately strong test: grant the syntax and the person, then reverse the action

To check what is still missing, I granted more than these fragments actually establish:

```text
P X Y
P = predicate position
X = a person
Y = a material / offering-like entity
Context = compatible with ritual activity
```

These are **hypothetical grants**, not extracted facts about AP Za 2 or IO Za 16. Under them I constructed four distinct candidate interpretations:

| Candidate | X's possible role | Relation |
|---|---|---|
| X gives Y | Source/agent | Transfer |
| X receives Y | Goal | Transfer |
| X consecrates Y | Agent, potentially also source | Change of sacred status |
| X owns Y | Possessor | Possession |

All four satisfy the granted layout, participant types, and contextual compatibility. The program verifies that neither recognizing a person nor recognizing a material distinguishes these candidates under those constraints.

In a second counterfactual check, independent evidence identifying X specifically as the source excludes RECEIVE and OWN in this intentionally small model set, but leaves GIVE and CONSECRATE. Thus even that useful participant-role anchor would not by itself choose the exact action. Additional evidence that identifies consecration selects that candidate within this set—but it is precisely the semantic evidence not supplied by the sign patterns alone.

This is not a quantitative linguistic result, a probability estimate, or an exhaustive list of all possible meanings. The four candidates were constructed deliberately to expose an ambiguity. It formalizes a dependency already recognized in our discussion; it does not prove that all Linear A is undecipherable, or that the existing corpus cannot resolve the ambiguity through other evidence.

## 4. What is and is not new

| Finding | Novelty assessment | Confidence / limit |
|---|---|---|
| I-\*301 may be a verbal base | Existing scholarly proposal, including Monti | Not newly deciphered here |
| KU-PA3-NA-TU connects accounts to AP Za 2 | Existing observation in Younger | Four-sign comparison reproduced |
| Possible Linear B KA-PA3-NA-TO parallel | Published by Davis and Valério | Correspondence remains proposed |
| IO Za 16 might preserve the end of TA-I-\*123 | New candidate investigated in this continuation | Weak as a positive restoration; requires two wholly lost signs |
| Boundary sensitivity of that candidate | New executable check in this project | Exact under the encoded transcription; no physical validation |
| Recognizing a person does not identify a giver | Existing methodological point, explicitly tested here | No novelty claim for the general logic |
| Independently translated action and participant roles | **Not achieved** | No English sentence claimed |

I did not locate the exact IO Za 16 completion in the accessible sources searched. That is not evidence that nobody has proposed it. The original IO Za 16 article and some detailed recent grammatical studies were not obtained in full. Therefore no publication-priority claim is justified.

## 5. Revised research position

The most useful positive output is now a **specific reading to test**:

```text
IO Za 16: [TA-I-]*123 • JA-SA-SA-RA-ME • ... ?
```

The two bracketed signs are not recovered. The question mark is essential. Confirmation would connect an administrative expression to the position immediately preceding SASARA in this ritual text. Rejection would remove a concrete competitor to the standalone-sign interpretation. Neither outcome alone translates SASARA or supplies a verb.

For AP Za 2, the independent name comparison is more informative about entity type than its speculative placement in a reconstructed formula. The next meaningful evidence would be a preserved boundary or controlled grammatical contrast involving the same designation, not another unconstrained English paraphrase.

The sentence-level goal therefore remains open. This continuation advances a falsifiable reading target and makes its dependencies inspectable. It does not establish a novel decipherment, and it does not turn a failed semantic identification into a theorem of impossibility.

## Reproduction and audit

The bundle uses Python 3.10+ and the standard library only:

```sh
python build_data.py
python analyse.py
python -m unittest -v test_analysis.py
```

`build_data.py` recreates the manually entered excerpts; it does not fetch source material. `results.json` contains the actual matching and sensitivity results. Fifteen software checks pass, including tests that prevent restored or doubtful signs from being counted as preserved, enforce boundaries, and keep the incomplete AP Za 2 extension distinct from an established suffix. Those are software checks, not fifteen independent archaeological confirmations.

The bundle also includes a claim ledger, source-access notes, this report in Markdown and browser-readable HTML, and file hashes. No full scholarly articles, font files, or complete corpus are redistributed.

## Sources and access notes

**S1.** John G. Younger, [IO Za 16 transcription and commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa16.html), with [linked facsimile](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/images/IOZa16-Facsimile.jpg). Original edition cited as Karetsou/Godart/Olivier 2002–2003, pp. 443–444. Transcription and low-resolution facsimile inspected; original article not retrieved.

**S2.** Younger, [HT 9](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT9.html), citing GORILA I, pp. 18–19. Includes the phonetic-use discussion of \*123.

**S3.** Younger, [HT 39](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT39.html), citing GORILA I, pp. 74–75. Retrieved through Exa when direct web access failed.

**S4.** Younger, [AP Za 2](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/APZa2.html), citing GORILA IV, pp. 4–5. The conditional fragment reordering is the editor's proposal, not a physical join established here.

**S5.** Younger, [HT 47](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT47.html) and [HT 119](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT119.html), citing GORILA I, pp. 90–91 and 202–203.

**S6.** Brent Davis and Miguel Valério (2020), *Names and Designations of People in Linear A: A Contextual Study of Tablets HT 85 and 117*, in *Neôteros*, Aegaeum 44, pp. 23–32. [DOI](https://doi.org/10.2307/j.ctv1q26kwq.9); [author-posted full text](https://www.researchgate.net/publication/352343395_Names_and_designations_of_people_in_Linear_A_A_contextual_study_of_tablets_HT_85_and_117). The comparison with KN As 1516 is in the prose discussion on p. 25. The original Linear B tablet was not independently collated in this continuation.

**S7.** [Original IO Za 16 article / galley located at Salamanca](https://revistas.usal.es/dos/index.php/0544-3733/article/view/16498/17135). Attempts through direct web and Exa access timed out. No conclusions are attributed to its uninspected contents.

**S8.** Monti, [*Some observations on the language of Linear A*](https://doi.org/10.1515/kadmos-2022-0005); Thomas, [*Some reflections on morphology in the language of the Linear A libation formula*](https://doi.org/10.1515/kadmos-2020-0001); Davis, [*Linear A Syntax and Orthography*](https://www.cambridge.org/core/books/abs/undeciphered-aegean-scripts/linear-a-syntax-and-orthography/2A6AFD14486F04532021EBBB3557FA1B). Publisher abstracts or summaries, not the complete texts, were available for the prior-art comparison. They are not used as unpublished corroboration of the proposed IO Za 16 completion.
