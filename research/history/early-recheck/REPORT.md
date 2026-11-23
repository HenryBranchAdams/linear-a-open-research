# Linear A: a second-pass test of accounting and grammatical hypotheses

**Research date:** 4 September 2026  
**Outcome:** A targeted, reproducible investigation. No validated decipherment or continuous English translation.

## Scope and provenance

This work manually curates selected published readings from John G. Younger's *Linear A Texts*, as mirrored in the LinearA Explorer repository. The individual source URLs and uncertainty annotations are in `evidence.json`. Most source pages cite Godart and Olivier's *Recueil des inscriptions en linéaire A* (GORILA). The current SigLA site and publisher abstracts by Rose Thomas, Orazio Monti, and Ester Salgarella were consulted for scholarly context. The full texts of the Thomas, Monti, and Salgarella studies were not obtained.

The executable dataset contains **16 ritual/formula-related vessel records**, **eight arithmetic checks including one deliberately incomplete-scope control**, two paired-account comparisons, and two contextual checks. These are selected excerpts, not full transcriptions of every object and not a complete Linear A corpus. Selection was purposeful, so no success rate, p-value, or corpus-wide word frequency is justified. These are not blind held-out tests.

Romanized forms are conventional working labels derived largely from Linear B. The structural comparisons do not require those syllabic values to be correct. In the data, P means preserved in the consulted reading, D means doubtful, R means restored, and G means gap. “Preserved” does not mean that an independent examination of the object was performed here.

## 1. Accounting: retain totals, withdraw the unsupported equation

The previous conversation proposed A-DU = SA-RA2 + KI-RO, glossed as assessed = fulfilled + outstanding. That is not established by the evidence inspected here. In particular, SA-RA2 cannot simply be promoted to the translated word “fulfilled.”

### Actual arithmetic

| Check | Sum from selected entries | Published closing figure | Result / qualification |
|---|---:|---:|---|
| HT85a personnel list | 66 | KU-RO 66 | Matches |
| HT88 KIRO list | 6 | KU-RO 6 | Matches within this section |
| HT94b first KIRO list | 5 | KU-RO 5 | Matches, but total 5 is doubtful |
| HT117a first list | 10 | KU-RO 10 | Matches before the divider |
| HT94a categories | 111 | KU-RO 110 | Does not match as transcribed |
| HT13 literal damaged reading | 131 | KU-RO 130.5 | Does not match; first quantity damaged |
| HT122 subtotals plus late entry | 31 + 1 + 65 = 97 | PO-TO-KU-RO 97 | Compatible; final 7 is doubtful |
| HT122 omission control | 31 + 65 = 96 | 97 | Omitting the surviving KU-DA 1 fails |

The mismatches are retained. A conjectural correction that makes a sum work cannot then be counted as an independent confirmation of that correction. HT122 demonstrates the importance of scope: the entry after a subtotal still contributes to the higher-level total. Its doubtful final digit and incomplete reverse-side itemization also limit what it proves.

KU-RO as a total is established scholarship, not a new decipherment in this work. KI-RO remains compatible with a deficit/missing/outstanding category, but exact English nuances are less secure than the arithmetic function of KU-RO.

Sources: [HT85](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT85.html), [HT88](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT88.html), [HT94](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT94.html), [HT117](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT117.html), [HT13](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT13.html), [HT122](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT122.html).

### HT28: the supposedly “fulfilled” label repeats on both sides

Both sides have A-SI-JA-KA in their headings; side b additionally has U-MI-NA-SI. Both sides also use SA-RA2. Its selected commodity bundles are:

| Commodity | Side a | Side b |
|---|---:|---:|
| OLE+DI | 1 | 5 |
| FIC | 2 | 2 |
| VINa | 3 | 4, doubtful |
| GRA | Not in this selected a-bundle | 20 |

Under the proposed interpretation that the sides distinguish completed and future/outstanding transactions, SA-RA2 therefore occurs in both categories. The safer model treats it as a recurring account entity, institution, office, or transaction category whose exact meaning is unknown. The contrastive heading U-MI-NA-SI is worth examining, but this one pair does not translate it either.

This is conditional counterevidence to the earlier equation, not a proof that the two sides' transaction directions have been deciphered. Missing grain on one side is not automatically a zero.

Source: [HT28](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT28.html).

### HT95: two-sided comparison is not automatically a debt calculation

Six labels recur under DA-DU-MA-TA on side a and A-DU on side b. Side b lists 10 for each. Side a has four 10s, SA-RU 20, and QE-RA2-U 7. Thus a minus b gives +10 for SA-RU and −3 for QE-RA2-U. The difference has both signs. Assessments, revisions, advances, or other relationships remain possible; arithmetic alone does not select “paid” and “owed.” This does not disprove the existing assessment hypothesis for A-DU, but prevents treating it as established from these numbers.

Source: [HT95](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT95.html).

## 2. The strongest structural lead: an interchangeable middle

Two preserved sequences are:

```
IO Za 6: TA-NA | I-*301 | U-TI-NU
IO Za 2: TA-NA | RA-TE  | U-TI-NU
```

Vertical bars are proposed analysis, not ancient word dividers. The words share their first two and last three signs, with two-sign centers that differ. The simplest working analysis is a common grammatical or word-forming frame applied to different bases. Alternatives include related compound formulas rather than inflection; the semantic values remain unknown.

The script searched all 36 pairs among the nine distinct, fully preserved sequences of at least five signs in this selected dataset, requiring at least two matching initial and two matching final signs and nonempty differing centers. This was the sole match. That result describes this hand-selected sample; it is not statistical proof of morphology or a claim of discovery priority.

The I-*301 family also includes:

```
A-TA | I-*301 | WA-JA
A-TA | I-*301 | WA-E       [initial A doubtful in PK Za 11]
TA-NA| I-*301 | TI
TA-NA| I-*301 | U-TI-NU
A-TA | I-*301 | DE-KA     [TA doubtful in ZA Zb 3]
```

This favors analyzing a recurring base with changing surrounding material rather than assigning the entire six-sign opening an indivisible foreign word. It does not establish that every prefix combines with every ending. Monti independently argues that I-*301 is probably a verbal root; Thomas explores verbal/nominal morphology under explicit VSO and polysynthetic-verb assumptions. Those are research proposals, not known translations.

The ZA Zb3 form is on a wine-storage jar, alongside VINa 32. A candidate gloss restricted to one named god or one sanctuary must explain this additional context. A general act such as providing, dedicating, or transferring is a possible semantic family, not a demonstrated meaning.

Sources: [IO Za6](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa6.html), [IO Za2](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa2.html), [PS Za2](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/PSZa2.html), [ZA Zb3](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZAZb3.html), [Monti](https://doi.org/10.1515/kadmos-2022-0005), [Thomas](https://doi.org/10.1515/kadmos-2020-0001).

## 3. A promising-looking agreement pattern fails strict tests

Compare:

```
KO Za1 / SY Za2: U-NA-KA-NA-SI
PK Za11:        U-NA-RU-KA-NA-TI
PK Za12:        U-NA-RU-KA-[NA]-JA-SI
IO Za16:        U-NA-RU-KA-[...]
```

On PK Za12, RU and terminal JA-SI survive even though the internal NA is supplied. The opening ends WA-JA, not WA-E. IO Za16 preserves JA-SA-SA-RA-ME alongside its RU-containing sequence; the UNA word's ending does not survive.

Executable tests reject these strict rules:

| Proposed rule | Counterexample |
|---|---|
| RU always requires final TI | PK Za12 |
| RU always requires opening WA-E | PK Za12 |
| RU always requires initial A rather than JA in SASARA | IO Za16 |

These tests reject a rigid package of changes, not the possibility that RU expresses number in a more complex grammar. The word endings could mark different grammatical features, or phonological/dialectal alternations could be involved. We have not determined singular/plural, person, case, or tense.

A descriptive family U-NA-(RU)-KA-NA-(SI / TI / JA-SI) can organize the evidence, but its bars and parentheses are not proven morpheme boundaries. PK Za12's NA stays marked as a restoration.

Sources: [PK Za11](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/PKZa11.html), [PK Za12](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/PKZa12.html), [IO Za16](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa16.html).

## 4. Do not convert restoration into confirmation

IO Za2 is often presented as if it completely preserved U-NA-KA-NA-SI. In the consulted edition, U-NA-KA-NA is supplied and only the terminal SI survives at that location. TL Za1 similarly has restorations across breaks in the standard tail. They support compatibility and reconstruction, but are not independent complete examples.

By contrast, KO Za1 and SY Za2 preserve U-NA-KA-NA-SI in the consulted readings. Their evidence should carry more weight in an exact-sequence comparison. The software explicitly distinguishes these cases rather than counting a filled gap as another observation.

Sources: [IO Za2](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa2.html), [TL Za1](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/TLZa1.html), [KO Za1](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KOZa1.html).

## 5. A possible route from structure to meaning

SY Za2 places the oil logogram OLE after U-NA-KA-NA-SI. KO Za1 has U-NA-KA-NA-SI followed by I-PI-NA-MA and SI-RU-TE. This suggests testing whether the following position admits a substance, offering, or related qualifier. It does not imply I-PI-NA-MA literally means oil: there can be omitted clauses, abbreviations, modifiers, and different spatial organization. SY Za2 is written across differently oriented surfaces. The other proposed olive logogram on it is itself disputed against the syllabic reading RE.

HT88 offers a second context anchor: FIC beside KI-KI-NA. Duhoux previously proposed a double-writing explanation, in which a commodity is both pictured and spelled out. A fig-related noun, variety, or description is plausible, but the exact meaning and pronunciation are not recovered here.

These are better semantic experiments than unconstrained searches for vaguely similar words in unrelated languages. They still do not supply a full translation.

Sources: [SY Za2](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/SYZa2.html), [KO Za1](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KOZa1.html), [HT88](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT88.html).

## 6. Working hypotheses and discriminating evidence

1. **Shared word-forming frame:** TA-NA … U-TI-NU may enclose distinct bases. Further independently preserved forms in which RA-TE takes another ending also found with I-*301 would strengthen this. A form such as TA-NA-RA-TE-TI is a conditional analogical prediction, not an attestation or guaranteed grammatical form.
2. **Separate UNA features:** RU insertion and the ending should be modeled separately until a rule connects them. A fully preserved U-NA-RU-KA-NA-SI would be informative; a proposed restoration ending this way is not a new confirmation.
3. **Meaning from substitution:** An independent inscription that reliably alternates an offering/material word with a known commodity logogram in the same construction could select among semantic models. Mere adjacency in one abbreviated text does not suffice.
4. **Accounting categories rather than assumed equations:** Retain physical sections, commodity types, recurring account labels, and erasures before solving equations. Do not merge quantities of people and figs without an independently supported conversion.

No language family was ruled in or out by an implemented comparative model in this work. Lack of an identified relative is not proof that Minoan was an isolate. No percentage of the language was deciphered. The results are a clearer set of constraints and a candidate grammatical frame, not a Rosetta Stone.

## Reproduction

Python 3, standard library only:

```sh
python analyse.py
python -m unittest -v test_analysis.py
```

`results.json` contains arithmetic residuals, uncertainty-aware feature records, counterexamples, and candidate frame matches. Nine software tests passed when the bundle was prepared. These verify implementation behavior, **not the truth of a proposed translation**. `build_data.py` re-creates the manually curated `evidence.json`; it does not fetch the corpus.

The original previous-thread reports were not present in this session. This bundle contains only files actually created and checked in this continuation.
