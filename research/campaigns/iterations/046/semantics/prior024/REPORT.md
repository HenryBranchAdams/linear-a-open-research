# Iteration 24 — Entity evidence before role assignment

Executed 15 October 2026. Parent checkpoint: iteration 21. Analysis: `code/entity_identity.py`; frozen output: `results/entity_identity_24.json`.

## Question

Which recurring strings can be independently identified as people or places, and which merely resemble names? Can any identification anchor a participant role without using a proposed grammatical ending?

## Test executed

Read the primary study by Davis and Valério, checked an independent excavation catalogue for Linear B **ma-di**, and consulted the Pa-i-to epigraphic project's identification of the Linear B place. Inspected GORILA I normalized texts and apparatus for HT 85a/b, 87, 88 and 117a/b. Ran an exact-string census for 15 selected targets across the frozen 1,721-record discovery index. No translation fields, fuzzy spelling, suffix normalization, or name-family merger entered the scan.

Each occurrence retains its record, token index, raw spelling, surrounding tokens, possible quantity, raw uncertainty flag, and whether a VIR-class sign occurs anywhere on its record. A record-wide VIR occurrence is deliberately **not** treated as a local personal-name determinative.

## Results

The census returned **37 occurrences** of the 15 targets. **Six occurrence contexts** carry raw damage/uncertainty markers. Seven targets appear only once in this snapshot. These are machine-visible source flags, not a complete apparatus audit; GORILA can record erasures or reading alternatives that the raw index omits.

| Target or class | Exact-token evidence in this snapshot | What the independent evidence permits |
|---|---|---|
| PA-I-TO | HT 97a and HT 120 | Strong place-type candidate: the same Linear B spelling identifies Phaistos. Transfer to Linear A is still an inference; neither source nor destination is specified. |
| MA-DI | Six occurrences, including HT 85b 1, HT 97a 5 and HT 118 15 | A full Linear B personal-name parallel independently supported by Hallager's catalogue. It identifies a plausible name type, not one historical person shared between documents. |
| KU-PA₃-NU | Eight tokens in seven records, including two on HT 122a | Repeated administrative label. The proposed Linear B match requires more than an ending change. |
| KI-DA-RO | HT 47a and HT 117a; the former context is flagged | Exact Linear B comparator, but its personal-name status is uncertain. |
| DI-KI-SE | HT 87 and HT 117b, each followed by 1 | Contextual recurrence with an independent heading link; no external personal-name identification is asserted. |
| KU-KU-DA-RA, TE-JA-RE, NA-DA-RE, U-SU, KU-RU-KU | One occurrence each | Insufficient internal replication to distinguish a name, title, group or other designation. |
| TA-NA-TI / TA-NA-TE / A-TA-NA-TE | Four / one / one tokens | No merger. The latter two share ZA 10a, but common context does not establish one referent. |

Davis–Valério's comparisons include final-vowel differences, additional internal-vowel differences, and uncertain Linear B name classifications. Their inter-tablet argument is a contextual hypothesis, not a person determinative. Their caution about assuming that every unit list is a list of personal names is retained. [S1]

The direct primary-edition check supplies a useful separation:

- **HT 85a** has a person-class logogram in its heading; its seven visible amounts sum to 66. This supports a count of people under the heading, but does not decide whether each preceding label names a location, institution, supervisor or group.
- **HT 85b** has eleven visible unit amounts. Three are attached to single signs rather than multi-sign candidate names. Consequently a count of eleven entries cannot simply become eleven independently named people.
- **HT 117a** contains a ten-entry unit block closed by 10 and a separate five-entry block; **HT 117b** adds two entries. Neither face has a local VIR determinative identifying these entries as persons.
- **HT 88** has a person sign in an earlier block, then a visible blank separation before its KI-RO unit list. Export-wide “record contains VIR” would blur that scope boundary.
- **HT 87 and HT 117b** repeat the same three-sign heading conventionally transcribed QI-TU-NE; the frozen index calls it `*21F-TU-NE`. MA-KA-RI-TE connects HT 87 to HT 117a. DI-KI-SE is the shared listed entry. This is a demonstrable administrative connection with no necessary English role.

Hallager's catalogue identifies **ma-di** on KN As 603 and Db 1168 as a personal name while retaining two possible readings of the final sign on KH Z 3. That preserves a useful external type anchor without treating a disputed jar form as a unique person's identification. [S2] The Pa-i-to project independently identifies the Linear B spelling with Phaistos and documents its broad attestation. [S3]

## Verdict

**Entity type is partially anchored; unique participant identity and direction are not.** PA-I-TO is the strongest place candidate in this set. MA-DI is the strongest exact personal-name-type comparison. Neither supplies “from,” “to,” “owes,” “receives” or an independently known action. A name reused at another time cannot establish the same human being.

The strongest next test is a distinctive **set** of recurring labels, independently linked by headings or the physical tablet, rather than adding more phonetic look-alikes. Iteration 25 executes that test.

## Source gates and next step

The scholarly names list has been checked as an argument, not accepted as a decipherment. Seven target labels are singletons; six contexts have raw flags; local human determinatives are absent from the HT 117 unit entries. DĀMOS' public landing page and help loaded, but the individual Linear B comparator records were not independently re-edited in this iteration. Claims based only on Davis–Valério retain that provenance.

Proceed to quantified overlap while keeping headings, members, person-class signs and commodities separate. A successful overlap can strengthen a same-account population hypothesis; it cannot select transaction direction by itself.

## Sources

- **S1:** Davis & Valério (2020), “Names and Designations of People in Linear A,” Aegaeum 44, pp. 23–30. [Author-uploaded study](https://www.academia.edu/44643375/2020_Names_and_designations_of_people_in_Linear_A_A_contextual_study_of_tablets_HT_85_and_117). Full retrieved text consulted; distinctions summarized above, not its full tables reproduced.
- **S2:** Erik Hallager, “The Linear B inscriptions and potter's marks,” catalogue p. 415, KH Z 3. [Excavation publication PDF](https://ecsi.se/wp-content/uploads/2022/04/ActaAth-4-47-4-1-414-426.pdf).
- **S3:** Greco, Flouda and colleagues, [Pa-i-to epigraphic project](https://www.paitoproject.it/en/pa-i-to-project-2/), purposes and geographical identification. Its separate Linear A project page currently says “coming soon”; it supplies no new Linear A edition.
- **S4:** Godart & Olivier, GORILA I, pp. 131, 133, 137, 139, 197 and 199. Publisher images visually inspected and retained in `sources/`; URLs, byte lengths and hashes in `sources/retrieval.json`. Inspection of published editions is not physical autopsy.
- **S5:** Frozen discovery index from the iteration-21 lineara.xyz export. Exact checksum is in the machine-readable results; it is not independent corroboration of GORILA.
