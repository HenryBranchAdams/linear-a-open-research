# What the reader can actually read

> Historical instructions for the original checkpoint. For this public checkout, follow the [current reproduction guide](../../README.md).

This is a minimal index reader and a deliberately severe reference test. Run it on the full checkpoint with Python 3.11 or later. For example, from the checkpoint root run `python iterations/049/reader/read.py HT116a`. Use HT123+124a for the joined tablet. With no argument it rebuilds the local tables. Work on a copy. The compact evidence packet also includes the pregenerated JSON lines. On a system without Aegean fonts, read the aliases or the Unicode names in signary.json.

Each line has the edition-derived transcription, editorial token order, indexed sound or quantity aliases, a conservative interpretation, source locator and explicit unknowns. A token has [offset, glyphs, conventional alias, type, minimal reading]. The alias column contains inherited conjectures, including fraction conversions. It is not a translation. Preserve alternatives in the notes, critical reports and corpus version from which each form was taken. For an original image check use the named object and volume. A cross-reference inferred from an image URL alone may point to a different face or an inaccurate index page. No inspection of all plates is claimed.

## Scope of coverage

The universe is the 1,721 C047 working index records derived from the discovery snapshot. These are indexed faces, objects and joined or duplicate records, not 1,721 independent messages or a census of everything published. The two token arrays are not aligned for KNZg57b. Null aliases avoid invented matches. The raw C047 forms stay unchanged in the benchmark. The minimal layer carries the noted C048 and C049 qualifications. It does not replace the apparatus. Only selected objects received that level of review.

coverage.csv separates token occurrences from exact glyph-string types by support, site and visible lacuna marker. The latter proxy fails when the index suppresses uncertainty (HT 94b) or uses gap marks in another role. Among the 1,721 records there are 977 intact number tokens of 110 graphic types, 317 fractional tokens in 43 groups, 132 occurrences of five chosen bare commodity/person icons, 43 intact occurrences of two proposed account operators and ten intact tokens in two of three selected formula spellings. Counts exclude gap-marked tokens from these classes. No secure new personal names, ordinary word translations or grammatical relations. The 2,467 remaining intact sign groups include possible names, singletons, compounds, other ideograms and ordinary words. Splitting them by presumed reference would assume what the test seeks to establish. Coverage is indexed recognizability, not the fraction of language translated.

## P08 and P10

In KU-RO.csv all 37 exact instances or indexed KU-RO aliases are kept, including exclusions and repeats. See pi/PRE08.md and pi/PRE10.md. An eligible entry must have two intact preceding integers, an immediate whole numeral, no earlier gap, anomalous boundary or fraction, and no fraction tail there. Last means last clear whole slot, not necessarily the real end. This over-rejects damaged texts, arbitrary marks and separator lines. The benchmark is purposely independent of flexible editorial repair. It tests 72 two-or-more-sign label types, 84 positions on 23 tablet records.

| Model | Result |
|---|---|
| Sum all previous amounts at KU-RO | 3 of 7 on HT 89, 94b and 117a |
| Last amount, maximum or median at KU-RO | 0 of 7 each |
| Sum all previous amounts at other groups | 1 of 77, SA-RU 20 at HT 95a |
| Position alone, final eligible label followed by the last clear integer | 0 of 11 |
| Reset after a KI-RO followed by a divider | 4 of 7, adding HT 88 |
| Reset after any last divider | Same four |
| Only count contiguous preceding ones, length two or more | 3 of 3 for KU-RO, 0 of 21 at other labels |

The 4,999 within-face amount shuffles obtain three hits for any single label zero times. Shuffling intact multi-sign labels instead gives nine trials with at least three hits for a single label. Corrected simulation fractions are .0002 and .002. Label shuffling includes intact multi-sign groups elsewhere on the face, not only scored positions. Both nulls disrupt conventional layout. Both reuse known rediscoveries. Neither is a trial on independent material. Results motivate testing a KU-RO construction, without establishing a transaction verb. Only Haghia Triada survives the KU-RO screen.

**Plate correction.** GORILA I 138–139 shows a blank third line before KI-RO in HT 88. V 73 supplements punctuation. Six individual unit rows and 6 follow. The old 39 counted 20, 6 and 7 before the blank. HT 94b, I 152–153 and V 73, actually has **5[**. The first five entries permit the prediction five, but a lost continuation cannot be ruled out. HT 117a, I 196–197, puts a rule below KU-RO 10 and continues with a different series. The header includes other signs. HT 89 remains subject to C048. Thus only two of the strict raw hits have an unbroken exact output under the stated edition choices. The raw misses in HT 94a (111 versus 110), 118 (50 versus 30, KI mixed in) and 119 (159 versus 160) remain. No ±1 repair in the strict test.

The sole false lead from the other 77 slots gives 10 + 10 = SA-RU 20. In I 154–155, HT 95a continues with several more groups and the reverse puts SA-RU next to a 10 at the start of the list. A simple repeated-row label survives both faces without a total. SA-RU also occupies an individual slot before KU-RO on HT 94b. A hit by itself is not a licence to translate.

For analysis/scope.json each detail row gives ID, conventional label, indexed value, most recent delimited KI-RO offset, last divider, unrestricted prediction, consecutive-one prediction, any-divider reset and KI-RO reset. Minus one means no such marker. P10 was proposed after the errors were visible. HT 88 is the only KU-RO rescue, and removing the special treatment of KI-RO costs nothing in that comparison.

Version 049.2 adds critical notes for cross-face groups, the restored PL Zf 1 ending and the two Petras vessels. The proposed numeral on PE Zb 7b is left unidentified in the minimal layer. The frozen counts still describe the inherited index. Use analysis/FORMS.md for cases where concatenating token arrays invents adjacency or a line boundary breaks it.

Version 049.3 excludes the supplied seal expansion on Samothrace and qualifies the HT 123b ten and final five, the HT 8 edge repeat, the HT 9a revision and the scope of the stucco progression. The critical apparatus takes precedence over aliases. Consult analysis/REVERSE.md before using the reverse account.

## Version 049.4

Try `python3 -B iterations/049/reader/read.py KH7a` and `KH11`. The last field of each token takes precedence over the raw index alias. Keep the qualified third group and the alternative boundary before line 6. A571 and A624 are sign identifiers. No person, commodity or payment direction is assigned. The candidate amounts, rules and reverse tests in analysis/KHANIA.md and analysis/transfer_kh.json remain outside the translation lexicon.

## Version 049.5

Run `python3 -B iterations/049/reader/order.py KH11` for the limited order rule and `python3 -B iterations/049/reader/read.py HT94a` for the corrected reading. The original token 38 on HT94a retains the old alias 14. Its minimal layer supplies the correction ]11 and the separate uncertain *303 sign. The subsequent J and terminal D remain qualified. HT27a has a corrected overlay for 355? against 335. All frozen benchmarking retains the original tokens. Nothing in the prediction software inserts an amount at a damaged edge.
