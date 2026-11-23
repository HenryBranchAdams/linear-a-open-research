# Iteration 33: original-source audit

Completed 16 October 2026. Investigator: repository-recovery/source agent.

## Outcome

The original-source access gate left open in iteration 32 is substantially resolved. The complete Muhly–Olivier 2008 journal issue and the relevant original GORILA plates are now retained as bytes and visually inspected. This improves source control; it does not establish a translated action or participant role.

The most consequential new observation is physical: on KO Za 1, two conventional words cross the boundaries between faces. I-DA-A crosses b→c and I-PI-NA-MA crosses c→d. Consequently, a face or writing-region endpoint cannot be used as an unqualified word, phrase, sentence, or whole-inscription endpoint. The sign conventionally identified as A302/OLE ends the writing in SY Za 2 region b, but A-JA survives in region d, with region c blank. The photographs do not establish a grammatical relationship, or its absence, between b and d.

## Sources and level of access

| Source | Access in this run | Exact locations | Evidential level |
|---|---|---|---|
| Muhly and Olivier 2008, *Linear A Inscriptions from the Syme Sanctuary, Crete*, *Archaiologike Ephemeris* 147 | Complete original issue downloaded; relevant photographs, drawings, transcriptions and prose inspected | Printed pp.197–208, 216–217, 221–222; printed page + 9 = zero-based full-PDF page index | Original publication of SY Za 4; revised critical publication of SY Za 2; SY Za 2 drawings explicitly reuse GORILA |
| Godart and Olivier 1985, GORILA V | Catalogue-linked original image files downloaded and viewed | Printed pp.64–65; Cefael selectors 116–117 | Critical corpus edition, with photograph and facsimile/transcription; not a new ancient witness |
| Godart and Olivier 1982, GORILA IV | Catalogue-linked original image files downloaded and viewed | Printed pp.18–20; Cefael selectors 60–62 | Critical corpus edition of KO Za 1, with photographs, facsimile drawings and normalized transcription; not an excavation report or object autopsy |
| Montecchi, *Rebus compositions in Linear A?*, *Kadmos* 61 (volume labelled 2022; repository publication metadata 2023), pp.97–106, DOI 10.1515/kadmos-2022-0004 | Institutional abstract and author's public summary read; full argument/plates NOT obtained | UniFi repository and author profile linked in ledger | Published rival requiring further evaluation; no claim that its full paleographic argument was reviewed |

The full issue PDF has 264 pages and 102,578,123 bytes. `DOWNLOAD_LOG.json` records retrieval URLs, successes/failures and source digests. `SOURCE_LEDGER.json` maps publication pages to retained images. `OBSERVATIONS.json` separates observations, inherited transliterations, inferences and open questions.

## 1. SY Za 2: the apparent numeral

GORILA V p.64 shows a circular mark after the plant-shaped sign at the end of region a. GORILA V p.65 reproduces it in the line drawing. Muhly–Olivier p.204 renders the mark with the same divider notation used after the opener. The inventory on p.201 lists punctuation and possible logograms, without a numeral category. Most directly, the sign table on p.221 places both circular marks from SY Za 2a in the punctuation row labelled with the generic divider symbol.

**Disposition:** the retained index's numerical `1` is unsupported by these original editions. Preserve the raw index bytes, but use a divider in the critical overlay. This goes beyond iteration 32's disagreement between a discovery index and a later scholarly presentation: the original plate and revised edition have now been checked. It remains an editorial/plate-level determination, not direct examination of the artifact.

The discovery-index conversion pathway that produced `1` has not been audited. Do not claim a specific software bug or historical editor caused it.

## 2. SY Za 2: layout, attachment and possible logograms

The source distinguishes three inscribed regions around the upper surface: a at the top, b at the right, d at the left; c is explicitly *vacat*. These are regions of the top rim, not four separately inscribed vertical faces. The physical layout is therefore also different from KO Za 1's four external faces.

| Region | Source-based conventional representation | Recorded physical features |
|---|---|---|
| a | A-TA-I-*301-WA-JA · JA-SU-MA-TU [AB122?] · | Horizontal left-to-right; 15.9 cm; facing outward; marks after opener and after AB122 are dividers in the revised edition |
| b | U-NA-KA-NA-SI [A302?] | Vertical top-to-bottom; 9.2 cm; no divider between SI and A302 or after A302; the last two signs overlap/attach |
| c | blank | Explicit *vacat*, visible on the original object photograph |
| d | A-JA | 1.8 cm; separate left region, facing outward; no independently established grammatical relation to b |

GORILA V p.65 expressly notes the unusual attachment of the final sign of b to AB41/SI. Muhly–Olivier p.205 says the slight overlap remains unexplained; note 19 states that it was removed from the linearized drawing reproduced in that article but remains visible in GORILA V p.64. Therefore a neat space in the linearized representation is not a physical word divider.

The revised edition underlines AB80/MA, AB122, and A302. Its apparatus prefers AB80 to the CTLA alternative AB39; the alternative is described as poorly founded. It discusses AB27 as an alternative to AB122, and leaves open whether the final sign of b is a syllabogram of undetermined identity. These source-specific doubts must remain separate from damage and from grammatical uncertainty. The two proposed content signs do not constitute independently measured olive/oil contents or an archaeological residue test.

**Endpoint conclusion:** b has a supported physical writing-region endpoint. It does not have an independently established sentence endpoint or whole-inscription endpoint. Treating b as a complete independent clause would be an additional hypothesis. Conversely, the continued existence of d does not prove that A-JA is in the same clause as b.

## 3. KO Za 1: physical word crossings

GORILA IV p.18 identifies HM 2627 as a parallelepiped base and displays faces a and b; p.19 displays c and d. Page 20 gives a face-by-face drawing and a normalized continuous transcription. The conventional labels below are inherited from the project's transcription and aligned to those observed glyphs; this run does not independently decipher their sound values.

| Face | Conventional signs on that face | Within-face dividers |
|---|---|---|
| a | A TA I *301 WA JA | None |
| b | TU RU SA · DU *314 RE · I DA | After SA and after the sign conventionally transcribed RE |
| c | A · U NA KA NA SI · I | After A and after SI |
| d | PI NA MA · SI RU TE | After MA; blank preserved surface after TE |

Two word crossings follow directly from aligning the existing conventional transcription with the source's face labels:

- I-DA-A = I DA on b + A on c. Its trailing divider is on c.
- I-PI-NA-MA = I on c + PI NA MA on d. Its trailing divider is on d.

U-NA-KA-NA-SI is on face c and is followed by a divider. The ensuing I-PI-NA-MA → SI-RU-TE sequence continues onto d. There is preserved blank area after TE in the edition photographs and facsimile; this provides a physical terminal feature for the edition's ordered inscription. No equivalent whole-inscription terminal feature is established after SY Za 2's A302 while A-JA remains elsewhere. Physical blank space is still not a translation of a sentence-ending morpheme.

**Consequence for the replacement test:** a model that replaces each physical region boundary with a linguistic END token would split established comparison words in KO Za 1. Such a rule is not justified as a general boundary detector. An inscription-specific rule could be proposed, but would require evidence other than the hoped-for lexical equation.

## 4. KO disputed sign: preserve a published rival

The plant-shaped glyph in KO's middle group is conventionally transcribed AB27/RE by the inherited serialization. Montecchi's institutional abstract favors AB122 on paleographic grounds and proposes that some apparent logograms could be used through rebus spelling. The author's public summary uses the narrower wording that AB122 is the most convincing paleographic comparison.

This is sufficient to record a real published AB27/AB122 rival. It is insufficient to reproduce or endorse a full sign correction, since the paper's comparisons and argument were not accessed. The original GORILA drawing's visual resemblance is not used to settle the dispute. The paper's possible rebus function also illustrates a distinct question: identifying a sign as AB122 does not by itself prove that it refers semantically to olives in this particular inscription.

The normal author-listed Academia download returned HTTP 403; the institutional item marks its PDF closed; the publisher web retrieval failed. No access-control bypass or message to the author was attempted. These limits remain in the ledger.

## 5. SY Za 4: apparatus behind the uncertainty

Muhly–Olivier pp.207–208 provide the original drawing, photograph and critical text. In JA-I-NWA-ZA, the final sign AB17/ZA is qualified. The apparatus explicitly records AB02/RO as a more difficult alternative. The first divider is circular and the second vertical; the normalized transcription uses the same generic divider for both. Thus divider shape alone is not a numerical distinction.

The familiar three-word serialization remains available, with the stated reading alternative. This is a source refinement, not a new repetition of iteration 29's already established result about the absence of the longer canonical tail on this complete object.

## What changed relative to iteration 32

1. Original publication/plate access is now successful for SY Za 2/4 and KO Za 1. A library, model or web-tool size error is no longer the research bottleneck for these pages.
2. The `1` interpretation in SY Za 2's index is rejected by the critical source overlay on original-edition evidence; its raw bytes remain untouched.
3. SI–A302 attachment and its deliberate removal from one linearized drawing are documented. A normalized gap cannot be used as a photographed word boundary.
4. KO's two cross-face word spans are recorded explicitly. They provide a concrete negative control for turning physical region endings into linguistic endings.
5. Source-specific AB80/AB39, AB17/AB02 and KO AB27/AB122 alternatives are now explicit, with unequal editorial support and a full-text access limit for Montecchi.

None of these changes adds an ancient object, establishes the U sequence as a verb, identifies I-PI-NA-MA with oil, or assigns a donor/recipient. The work is a critical-source advance and a testable boundary-control input for root's analysis. The next discriminating evidence would have to add a linguistic or independently grounded participant constraint rather than repeat the prior alignments.

## Independent QA correction

An earlier version of this audit incorrectly claimed that the numerical sequence on Muhly–Olivier pp.217 and 222 differed from p.204. Independent review flagged this, and enlarged crops confirm that all three pages print `10-06-77-06-41`. The claimed `10-67` reading was this investigator's visual inspection error, not a source discrepancy. That claim is withdrawn and must not be retained as an alternative reading or a research result. The correction and two close crops are recorded in `OBSERVATIONS.json`; the numeral-divider and physical-layout findings are unaffected.
