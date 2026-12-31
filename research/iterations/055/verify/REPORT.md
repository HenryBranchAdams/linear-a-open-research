# Ending correspondences and graphic variants

## One ending in the later archive

[Earlier proposals](https://www.academia.edu/44643375/2020_Names_and_designations_of_people_in_Linear_A_A_contextual_study_of_tablets_HT_85_and_117) compare word-final RE and RO. The comparisons below appear in earlier literature and [transcription lists](https://www.academia.edu/117949876/Linear_A_Texts_and_Inscriptions_in_phonetic_transcription). They do not constitute six new identifications. The question is how well they survive controls.

I retained the 049 comparison inventory and restricted each side to types at least three signs long. See previous049.md for the two-source filter, attribution and limits on preserved readings. Mask the last sign and match the entire remaining string with no spelling flexibility. This gives 40 A to Knossos links on 24 distinct beginnings. Score every pair of A endings against every one B ending by the number of distinct matched beginnings. Six is the unique maximum. RE contributes two of eleven eligible types, RU four of eight. The data include 186 A types, 556 Knossos types and 702 Pylos types.

| Linear A | Objects | Linear B | Knossos |
|---|---|---|---|
| A-RA-NA-RE | HT 1 | A-RA-NA-RO | [As 1516.11](https://liber.cnr.it/tablet/view/2677) |
| PA-JA-RE | HT 29, HT 88, HT 8b, ZA 10b | PA-JA-RO | [As 1519.6](https://liber.cnr.it/tablet/view/2680) |
| A-TI-RU | ZA 4a | A-TI-RO | Dc 1272 |
| DI-DE-RU | HT 86a, HT 95b | DI-DE-RO | Dv 1504 |
| KA-SA-RU | HT 10b | KA-SA-RO | C 912 and Dv 1450 |
| QA-QA-RU | HT 118, HT 122b, HT 93a | QA-QA-RO | As 604 |

The restricted evidence is graphic. [HT 88](https://lineara.eu/documents/HT-88/) places PA-JA-RE with one in a block of six unit registrations. As 1519 puts PA-JA-RO alongside the man sign and one. But [HT 1](https://lineara.eu/documents/HT-1/) assigns 105 to A-RA-NA-RE where the analogous B entry has one man. No gender, person, identity or count unit is transferred. A short common stem or shared local name need not imply genetic kinship of the languages.

## How hard is it to get six?

The designs in plan.md, extension.md and hold.md are successive retrospective checkpoints. Run ending.py, extras.py, hold.py and extend.py. A permutation test assigns the observed A endings to the same beginnings within each group, counts distinct beginning strings, and maximizes over one or two endings and all targets again. Each row uses 19,999 draws and the standard add-one correction. These numbers measure sensitivity to the reference distribution.

| Preserve | Simulated rate of a best score at least six |
|---|---:|
| Word length | 1.495% |
| Length and preceding vowel | 1.985% |
| Length and exact preceding sign | 18.16% |

For the fixed RE/RU to RO contrast, exact counting under the last grouping gives 1627/12096 (13.45%). This is a different statistic from the maximum. Some groups have little or no mobility. Vowel controls use conventional readings. A separate test changes the conventional consonant alignment of the **beginnings** while preserving vowels and the supported set of vowels in each consonant row. Only D/M/N/S and K/R/T permute, for 144 cases including the chart. Only the conventional alignment scores six. This is a restricted check of stem correspondence. It cannot recover an alphabet from scratch.

Removing one entire winning beginning from both languages at a time leaves 6, 1, 2, 3, 6 and 1 equally best maps in the order A-RA-NA, A-TI, DI-DE, KA-SA, PA-JA, QA-QA. Even with all six removed, the conventional chart ties 43 others for first with only three hits. Guessing a single B ending from the strongest untied association on other stems gives 4 correct in 51 calls, with 135 abstentions. Guessing RO every time gives 7 on the same calls. **Do not treat the correspondence as a productive sound law.**

The broader A extraction of 303 types ties RU/RE with RU/JA. Knossos beats Pylos by six to one for RU/RE to RO. Controlling for word length, available RO forms and shared forms gives a one-sided geographic tail about 0.276. In 121 other mainland types the target contrast gives zero. All six Knossos hits occur in As or D series at least once, a post hoc concentration with conditional tail 0.040 by length. Those series and the presumed name contexts are common. In two larger indexes 75 of 97 and 75 of 103 RO forms already occur in the corresponding name-slot file. After excluding R endings, the two parallel TE and TI to TO links both use TA-NA.

## Trying to find additional spellings

The explicit target was one more clean Knossos counterpart for any of the 13 unmatched A types. A second extraction used the four files lb_lexicon.tsv, lb_name_slots.tsv, lb2_lexicon.tsv, lb2_name_slots.tsv at [Zolden/DecipherLinearA, pinned revision](https://github.com/Zolden/DecipherLinearA/tree/e4d7a256f2ee6c646ebe8090f1bc00fe99b6bff6). See DATA_SOURCES.md there for the two digital traditions and prior final-vowel tests. Search derived word forms rather than importing the author's interpretations. With the shared inventory and length filter, 750 and 853 Knossos forms retain the six and add **zero of thirteen**. The two indexes and the earlier screen overlap. Negative lookup does not prove absence. expanded.json contains results and source digests. Supply the four files in a directory argument to extend.py to regenerate.

## Measuring a disputed sign

[HT 117a](https://lineara.eu/documents/HT-117a/) contains a disagreement at line 5 between TE-*56-RE and TE-JA-RE. In the wider reading a seventh partner appears in both expanded inventories. [KN V 479 verso 3](https://liber.cnr.it/tablet/view/676) has a damaged last sign in TE-JA-RO. Keep it out of the main count.

On the printed [GORILA I drawing](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=232) the central vertical strip of the sign in question has four dark bands. Their first-to-last separation is 83.6% of ink height, against 26.2% on an agreed *56 on line 3. Among 11 comparison signs assigned to the same hand, six AB56 forms range from 26.0 to 42.9%, five AB57 forms from 63.9 to 98.8%. Using the midpoint of the two class medians and withholding the whole tablet being classified gives 11 of 11 on those controls. It gets 7 of 7 other selected examples on HT 88 and HT 24. At HT 115 it gets only 3 of 4, missing TI-NU-JA. The disputed HT 115a.1 form itself resembles AB57 in 104 of 108 measurement settings. The main HT 117a target gives 92 AB57, 14 AB56 and two abstentions using all controls. These are dependent measurements of a single drawing. They are not probabilities. The classifier was designed after exposure to the HT 117a disagreement. HT 128a has a different AB55/56 problem outside its scope.

The base setting uses a central strip seven pixels wide, grayscale under 180, row coverage at least 55%, and a long page edge of 1,300 pixels. Threshold, shift, width and coverage vary in graphic.py. Supply the verified volume I PDF to measure again with pdftoppm or use the frozen measurements in ink.json. A draughtsperson could standardize the forms. The result favors AB57 for comparison and cannot remove the alternative from the edition.

## An ending that depends on one sign

[Finkelberg, p. 96](https://gredos.usal.es/bitstream/10366/133931/1/The_Eteocretan_Inscription_from_Psychro_.pdf#page=2) uses a PA-DA-SU / PA-DA-SU-TI comparison. [HT 20](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=73) reads PA-RO-SU. The preferred [HT 104](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=207) reading PA-DA-SU-TI lacks that bare counterpart. The apparatus also allows RO at the disputed position, and TI could have logographic force. With DA there is one Haghia Triada bare and extended pair in the direct glyph scan, DA-KU-SE-NE / DA-KU-SE-NE-TI on HT 103 and HT 104. With RO there are two. Across sites, JA-KU and the damaged-left RI-RU-MA comparison also appear. See ti.py and ti.txt. The scan includes two-or-more-sign bases composed only of Unicode U+10600 through U+1066F. Neither reading establishes an inflection.
