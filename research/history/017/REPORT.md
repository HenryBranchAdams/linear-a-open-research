# Linear A research — Iteration 17
## HT118: a scope constraint, competing account models, and source-aware verification

**6 October 2026 · Prepared for Henry Adams**

### Result

The main result is a precise condition on a plausible, previously published interpretation of HT118. If the edited numbers are correct, its entries refer to one conserved quantity, and there are no unrecorded flows, a no-error explanation in the tested model family requires **KI to be additional to the main amount in the individual entries, but included in the KU-RO amount at the end**. The unpaired RI-RU-MA 10 must then function as an outflow from the modeled pool. This is a conditional account reconstruction, not independent evidence that RI-RU-MA is a recipient or that KI means debt.

I also ruled out a simple unchanged-main-entry partial total, tested competing numerical repairs, screened three other objects attributed to the same scribe, and implemented an uncertainty-aware replacement for the HT34 verifier. All 39 local tests passed. None of those software results certifies a translation.

## 1. What was actually inspected

The recovered baseline is the critical review through iteration 16, rather than its earlier, stronger breakthrough prose. I reread that review, the original evidence JSON, and the historical derivation function through retrieval tools. The historical release ZIP was not available inside the execution environment, so this is not an authenticated raw-archive reproduction. [P01], [P02], [P03]

For HT118, I read the INSCRIBE catalog record and transnumeration, Salgarella's published transliteration and caption, and Younger's commentary at a pinned GitHub commit. I visually inspected Salgarella's drawing after GORILA. That drawing is derivative: it does not constitute an independent inspection of the original tablet, photograph, or 3D surface. Multiple editions and mirrors of one object do not create multiple ancient witnesses. [S01], [S02], [S03]

The scholarly catalog identifies HT118 as inventory 83734 from Casa del Lebete, room 9, and explicitly classifies its sum as miscalculated. Its archaeological record lists no seal impressions. These facts provide context, not a securely identified counterparty or transaction direction. [S01]

## 2. The evidence and the nonnegotiable discrepancy

| Entry | Main quantity | KI-marked quantity |
|---|---:|---:|
| MA-DI | 15 | 10 |
| QA-QA-RU | 6 | 4 |
| A-RI-SU | 4 | 1 |
| RI-RU-MA | 10 | Not recorded |
| Sum of recorded entries | **35** | **15** |
| Edited summary | **KU-RO 30** | **KI 15[** |

The main figures and final damage marker are retained as published. A missing KI entry is not entered as an observed zero. The marker after 15 does not by itself prove that more numerical strokes are missing; equally, it must not be silently removed. Numerical experiments below condition on the edited endpoint 15. [S01], [S02], [S03]

The header presents SUS and another sign whose interpretation varies across editorial layers; the curated input keeps the different representations rather than normalizing them into a settled commodity analysis. Treating every number as the same unit is therefore an explicit model assumption. [S01], [S02], [S03]

## 3. Completed model comparison

### A. An unchanged-main-entry partial total does not work

I enumerated every unweighted subset of 15, 6, 4, and 10: **16 subsets, none summing to 30**. Therefore “KU-RO totals only some of the listed main entries” is not a solution under unchanged numbers, equal units, and whole-entry inclusion/exclusion.

This does not exclude weighted categories, partial quantities, hidden context, or mixed treatment of KI. It rules out one specific tempting repair, not every possible partial account. The complete enumeration is in `results/ht118.json`.

### B. A compact no-error expression exists, but it is not a new discovery

Define the three naturally observable blocks:

```
A = 15+6+4 = 25       first three main quantities
K = 10+4+1 = 15       their recorded KI quantities
R = 10                unpaired RI-RU-MA quantity
T = 30                edited KU-RO amount
F = 15                edited final KI endpoint, with the break retained
```

Among the 27 expressions `aA+kK+rR`, with each coefficient drawn from −1, 0, and +1, only **A+K−R=30** matches T. In ordinary numbers, `(15+10)+(6+4)+(4+1)−10=30`.

The lineara.xyz author proposed this 40−10 interpretation in November 2021. It cannot be presented as our new decipherment. The contribution here is a formal comparison of its scope requirements and alternatives. Neither this finite search nor the choice of its blocks was preregistered: the text and prior proposal were already exposed. There is no significance claim. [S04]

### C. The hidden requirement is a change in the scope of the main number

A bare 40−10 calculation does not yet explain the final KI 15. To make the assumptions explicit, let:

- **α=1** when each row's KI is additional to its main number; α=0 when KI is already within it.
- **β=1** when final KI is additional to KU-RO; β=0 when it is already within KU-RO.
- **c=−1,0,+1** when the unpaired 10 is an outflow, nonflow, or inflow.

For a single conserved pool without other flows, gross conservation requires:

```
A + αK + cR = T + βF
25 + 15α + 10c = 30 + 15β
```

The twelve combinations yield one solution: **α=1, β=0, c=−1**. Category conservation also works: K=F means no KI-category quantity leaves in the modeled 10-unit outflow. Its implied KI flow is zero; that is a consequence of the candidate model, not a recovered numeral on the tablet.

The candidate therefore reconstructs 40 units before an outflow of 10, leaving 30, **of which 15 are KI-category units**. It does not reconstruct 30 plus another 15 at the end. The first three pairs would have combined amounts 25, 10, and 5.

A switch at an explicit summary word is entirely possible; the result does not refute the interpretation. It identifies what must be established before adopting it. If row and final scope are forced to agree, K and F cancel and no tested flow direction reconciles the remaining amounts. Consequently the matching KI subtotal cannot by itself validate the main-total interpretation.

“Outflow” here is relative to a hypothetical pool. It is not a translation of RI-RU-MA, does not establish that the label names a person, and does not identify a palace, supplier, or creditor.

### D. Flexible models can fit too

To prevent the restricted uniqueness result becoming a false uniqueness claim, I relaxed the requirement that KI be treated uniformly across rows. The 27 expressions `35 + d₁10 + d₂4 + d₃1`, with each d from −1, 0, and +1, produce two additional exact fits:

```
35 − 10 + 4 + 1 = 30
35       − 4 − 1 = 30
```

These use different rules for identically marked KI entries. No independent justification for those exceptions was established. Their existence still matters: fitting 30 is not, by itself, evidence that the 40−10 narrative is correct. A further synthetic endpoint test likewise confirms that changing the assumed final quantity can change which scope configurations survive. No synthetic value is adopted as a reading.

### E. A scribal or numerical error remains a serious competitor

For the ordinary main-column-sum model, four nonnegative, one-cell numerical changes reconcile the total:

| Numerical sensitivity only | Revised main-column sum and written total |
|---|---|
| MA-DI 15→10 | 30=30 |
| QA-QA-RU 6→1 | 30=30 |
| RI-RU-MA 10→5 | 30=30 |
| KU-RO 30→35 | 35=35 |

Changing A-RI-SU 4 by the required −5 would give −1 and is excluded. These are **not proposed transcription emendations**. They measure how much correction an alternative requires; source evidence is still needed to choose or reject one.

The catalog's error interpretation is therefore not displaced by finding one elaborate exact fit. A neat scribal hand does not logically eliminate miscalculation. Nor do we have a defensible probability model for preferring a one-number error over a scope-changing transaction. [S01]; [S05] (abstract only)

### F. The round-number pattern does not decide between the rivals

The pairs give 25, 10, and 5 when added. All three are divisible by 5. However, **all four** numerical sensitivities above preserve that pattern. Requiring each KI quantity to be contained within its row's main quantity removes the QA-QA-RU 6→1 sensitivity, but leaves the other three.

I also enumerated the six assignments of the three KI numbers to the three main entries; one gives the all-multiples-of-five pattern. This is a small descriptive diagnostic of a pattern noticed after exposure, not a valid p-value. It cannot be used to establish a quota system or favor the no-error account over the tested corrections.

## 4. Attempted independent comparison: three same-hand candidates

The retrieved metadata assigns HT26, HT82, HT103, and HT118 to HT Scribe 3. I inspected the three other objects' commentary texts, counting HT26a/b as two faces of **one** object. I did not independently recertify the hand. [S03], [S06], [S07], [S08]

HT26 and HT82 are fragmentary and do not provide a complete comparable repeated-KI/KU-RO account in those texts. HT26's KI+ME ligature was not treated as a standalone KI tag. HT103 has KI-RA and an interesting local subtraction, but not the required matching template. Thus the bounded source screen supplied no independent confirmation of the proposed scope switch. It is not a corpus-wide absence finding. [S06], [S07], [S08]

HT103 is a useful control on overinterpreting arithmetic. Its retrieved transcription contains 6+J, two separate entries of 1, and KI-RA 5+J. Either 1 gives the same symbolic equality `(6+J)−1=5+J`; one is attached to DA-KU-NA and the other to DA-KU-SE-NE. No numerical value for J is needed. The repeated designation may help a contextual analysis, but the equality alone cannot choose the subaccount. Other quantities on the tablet remain outside this local calculation. This is an ambiguity demonstration, not a translation or full reconciliation. [S08]

A derivative graph label RI-RU-MA-TI was encountered, but not traced to a primary inscription in this run. It is explicitly excluded from the evidence and from claims about morphological relationships.

## 5. HT34: repair the verification claim, not the ancient text

The critical review already documented a defect: the historical `derive()` function reads fixed quantities but ignores their source-state fields. I transcribed that retrieved function body into a clearly labeled local historical module. Mutating the seven from erased to written leaves all its returned fields identical; changing HT118's main quantity likewise has no effect on that old output. This reproduces the known defect at function level, not the entire authenticated historical executable. [P01], [P02], [P03]; local regression output

The new interpreter separates three questions: is the seven current or erased, does it belong to the KI-RO quantity, and do 100, 70, and that quantity share accounting scope?

| Hypothetical state, with common scope explicitly assumed | Current KI-RO candidates | Closure |
|---|---:|---|
| Seven erased | 30 | Yes |
| Seven written and associated | 37 | No |
| Seven written and not associated | 30 | Yes |
| Seven written; association unknown | 30 or37 | Unresolved |

With common scope unconfirmed, the default result remains conditional even when 70+30=100. This prevents the program from turning a chosen association or scope into an apparent discovery. Invalid source-state labels fail rather than silently defaulting. Token order does not determine the replacement interpretation.

The 39 tests also check both HT118 columns, the retained break, absence versus zero, model-class sensitivity, and input mutation. They certify these implementation behaviors, not lexical meaning, participant classification, or erasure chronology.

## 6. Disposition and the next discriminator

**Retain:** the edited numerical relations, the failure of simple partial-total repair, and the conditional scope-switch account as a sharply stated hypothesis.

**Do not promote:** the arithmetic to debt semantics, RI-RU-MA to a recipient, the same-hand screen to corpus-wide absence, or an exact fit to an independently deciphered sentence.

The highest-value next test is a complete comparable repeated-KI account whose summary and common scope can be established independently. With no independent flow row, the two-stage aggregate hypothesis predicts **T=A+K**, while a parallel main-column model predicts **T=A**. A nonzero K separates those predictions without requiring an English translation first. A comparable account with an independently established flow row can test whether it is subtracted rather than added.

These future predictions and an eligibility protocol are recorded in `predictions.json`, declared **after** this exploration. Original-surface inspection remains a separate route to adjudicate the written 30, final 15[, and possible correction or layout clues. Independently supported participant roles still require external or transactionally linked evidence.

The outcome is a narrower research problem with an executable discriminator: **what does the summary number include?** This run does not solve the language, but it makes the strongest no-error interpretation carry explicit, challengeable obligations instead of an attractive English story.

## Sources and reproducibility

Source identifiers resolve in `data/source_manifest.json`, with exact URLs, access limits, and source dependencies. S01 is the INSCRIBE record; S02 and S02-D are Salgarella's text and derivative drawing; S03 is Younger's pinned HT118 commentary; S04 is the November 2021 prior proposal; S05 is Montecchi's abstract; S06–S08 are the three same-hand commentary records; P01–P03 are the project review, evidence, and historical function.

Run `python run_analysis.py` and `python -m unittest discover -s tests -v`. Full enumerations, source-state mutation output, the comparison screen, and the test log are included. `MANIFEST.json` hashes this **local** packet. No historical archive hash was authenticated, and no original record, public site, or repository was changed.

### Source links

**S01** — INSCRIBE / Università di Bologna; museum object metadata. [INSCRIBE: Clay tablet HT 118](https://www.inscribercproject.com/Clay_tablet_HT_118.php). Metadata and standard transnumeration read using web retrieval. Interactive 3D model not examined.

**S02** — Ester Salgarella. [Writing images, reading syllables: script creation in Bronze Age Crete](https://www.cambridge.org/core/blog/2021/10/20/writing-images-reading-syllables-script-creation-in-bronze-age-crete/). Full relevant transliteration and caption read.

**S02-D** — Ester Salgarella, after GORILA. [HT118 drawing accompanying S02](https://cupblog.bluefusesystems.com/wp-content/uploads/2021/09/2.-Linear-A-Tablet_HT-118-1003x1240.jpg). Displayed and visually inspected via web. Not an original photograph. No image redistributed.

**S03** — John G. Younger; retained by mwenge/lineara.xyz. [HT118 editorial commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT118.html). Full UTF-8 HTML retrieved through GitHub connector; source also read in parsed form.

**S04** — lineara.xyz. [HT118: Possible readings of tablet HT118 from Haghia Triada](https://medium.com/@mwenge/ht118-9a23fded4ca5). Three alternative proposals read, including additive/subtractive 40-10 and hypothetical final KI16.

**S05** — Barbara Montecchi. [Le frazioni, gli errori di calcolo e le unità di misura nella documentazione in lineare A](https://cris.unibo.it/handle/11585/696859). University repository bibliographic record and abstract retrieved via Exa; full article not obtained.

**S06** — John G. Younger; retained by mwenge/lineara.xyz. [HT26 editorial commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT26.html). Parsed commentary text retrieved via Exa; no photographs inspected.

**S07** — John G. Younger; retained by mwenge/lineara.xyz. [HT82 editorial commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT82.html). Parsed commentary text retrieved via Exa; no photographs inspected.

**S08** — John G. Younger; retained by mwenge/lineara.xyz. [HT103 editorial commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT103.html). Parsed commentary text retrieved via Exa; no photographs inspected.

**P01** — Henry Adams Linear A research project. [Critical review through iteration 16](https://linear-a-open-research.madebyhenry.chatgpt.site/files/research/reports/review-through-16.md). Retrieved text read through Exa; release ZIP could not be downloaded into the execution environment.

**P02** — Henry Adams Linear A research project. [Iteration 16 evidence JSON](https://linear-a-open-research.madebyhenry.chatgpt.site/files/research/history/016/iterations/016/data/evidence.json). Retrieved text read through Exa; release ZIP could not be downloaded into the execution environment.

**P03** — Henry Adams Linear A research project. [Iteration 16 historical verifier](https://linear-a-open-research.madebyhenry.chatgpt.site/files/research/history/016/iterations/016/code/verify.py). Retrieved text read through Exa; release ZIP could not be downloaded into the execution environment.


[S01]: https://www.inscribercproject.com/Clay_tablet_HT_118.php
[S02]: https://www.cambridge.org/core/blog/2021/10/20/writing-images-reading-syllables-script-creation-in-bronze-age-crete/
[S02-D]: https://cupblog.bluefusesystems.com/wp-content/uploads/2021/09/2.-Linear-A-Tablet_HT-118-1003x1240.jpg
[S03]: https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT118.html
[S04]: https://medium.com/@mwenge/ht118-9a23fded4ca5
[S05]: https://cris.unibo.it/handle/11585/696859
[S06]: https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT26.html
[S07]: https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT82.html
[S08]: https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/commentary/HT103.html
[P01]: https://linear-a-open-research.madebyhenry.chatgpt.site/files/research/reports/review-through-16.md
[P02]: https://linear-a-open-research.madebyhenry.chatgpt.site/files/research/history/016/iterations/016/data/evidence.json
[P03]: https://linear-a-open-research.madebyhenry.chatgpt.site/files/research/history/016/iterations/016/code/verify.py
