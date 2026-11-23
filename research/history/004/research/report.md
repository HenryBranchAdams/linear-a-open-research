# Linear A, round 4
## Separating writers, seal users, and words

**Research date: 6 September 2026**  
**Verdict: a more tightly controlled comparison and a dependency audit; no newly established English word or sentence.**

The strongest new target in this investigation is a pair of roundels bearing the same seal and the same number of impressions, but slightly different written forms. A broader review also shows how word labels, scribal assignments, and seals can be compared without treating them as interchangeable identifiers. The textile connection of sign *301 remains promising as an activity-domain association, but its cross-medium connection in the assembled evidence depends on a single seal.

The forms, seal identifications, and proposed scribal hands are published observations. This report does not claim their discovery. Its contribution is an explicit comparison, sensitivity tests, and a reproducible account of which conclusions survive particular assumptions. Publication priority for this analytical combination has not been established.

### What was actually examined

The core dataset has **31 individually identified objects**: 18 successfully retrieved Haghia Triada roundel entries; eight selected, readable Khania cloth-roundel entries; three Khania comparison roundels; one Khania hanging nodule; and the two-seal Pyrgos roundel. Four additional Khania records are retained as auxiliary, damaged, unassigned, or join-sensitive evidence. A published *74 nodule group contributes one aggregate association, not invented individual records.

This is not the entire Linear A corpus. Twenty-two plain-number HT roundel paths were attempted; four did not return records under those paths. One subsequently appeared in search with an editorially bracketed identifier but was not fetched. Failed retrieval is not evidence that an object or association does not exist.

The working readings come from John G. Younger's commentary mirrored at `mwenge/lineara.xyz`. They were examined as HTML or clean text, not through a new inspection of the original objects. Neither original plates nor PDF images were inspected in this round. Some clean-text results flatten typographical uncertainty, which is why ambiguous cases are excluded from stronger tests or explicitly retained as sensitivity cases. Published scribal attributions are not newly, blindly reassessed palaeographic evidence.

## 1. A matched written contrast

| Property | HT Wc 3009 | HT Wc 3010 |
|---|---|---|
| Main written group | `*333-DI-SU-KA` | `*333-DI-NA-SU-KA` |
| Seal | CMS II.6 142, alias AT31 | CMS II.6 142, alias AT31 |
| Seal impressions | 4 | 4 |
| Published scribal attribution | 109? | 109? |
| Reverse in consulted table | `*188` | No reverse sign listed |

Sources: [HT Wc 3009](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HTWc3009.html); [HT Wc 3010](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HTWc3010.html). The raw HTML was checked for these entries. Neither main word is supplied across a lacuna in these transcriptions. The question marks belong to the hand attributions. A blank reverse field must not be promoted into independently established absence of writing.

The exact sign-level alignment is:

```
*333 – DI –      SU – KA
*333 – DI – NA – SU – KA
```

In the eight distinct main labels associated with this seal in the selected set, the program compared all 28 pairs. This is the only one differing by insertion of one sign. That is a descriptive result from a selected family, not a statistical discovery test. Younger already explicitly compares the two groups as near-identical.

### What is constrained

The contrast is compatible with a grammatical addition, spelling variation, related but distinct words or names, or an error. The extra NA is not recoverable as an English meaning. In particular, the **presence of NA cannot be a deterministic function of the recorded impression count alone**, because that count is four in both examples.

This does **not** disprove grammatical number: the four units could count commodities while a grammatical ending concerns people, and the two forms might not even be inflections of one word. It also does not establish tense, case, receipt versus issue, or a verbal construction.

Two frequently tempting controls do not hold securely: the common hand is only proposed, and the reverse-side information is not matched. Nevertheless, the same known seal and same visible count make this a more targeted comparison than a resemblance between isolated words from unrelated contexts.

### Three competing analyses and future discriminators

| Candidate explanation | What an additional independent example should clarify |
|---|---|
| Spelling variant or scribal omission | Equivalent distribution of the forms, with variation linked to writing practice rather than a consistent change of role. |
| Grammatical or derivational addition | A repeated NA alternation accompanying independently evidenced relationships or agreement, across more than this pair. |
| Distinct but related designations | Independent identity evidence separating the designated entities; a common seal is not enough to establish identity. |

These are predictions for further testing, not confirmations. None is currently selected uniquely.

## 2. The label changes while the seal remains fixed

Twelve retrieved HT roundels carry **CMS II.6 142**. Their main expressions comprise eight distinct labels. This directly rejects a strict rule in which this seal must always be accompanied by one invariant written name. It does not reject multiple names, representatives, titles, or personal names for parties other than the seal user.

Among the entries with unqualified published hand attributions, labels cluster as follows:

| Published hand number | Expression | Relevant entries |
|---|---|---|
| 107 | `PA-SE-JA` | HT Wc 3001–3002 |
| 108 | `TA-NI-KA` | HT Wc 3004–3005; last KA in 3005 treated as doubtful |
| 109 | `WA-DI-NI` | HT Wc 3007–3008 |
| 110 | `ZU-DI-RA` | HT Wc 3011–3012 |

Every entry in this table bears the same seal. Sources are the corresponding individually linked rows in `data/record_index.csv`.

A strict test that excludes the doubtful label and doubtful hand attributions retains seven records. Each of the four hands then has one observed label. Accepting the doubtful KA gives eight records and preserves that pattern. **Accepting the two proposed 109? attributions changes the result:** hand 109 now has three different labels, including the two *333 forms. The apparent writer-name equation is therefore not robust to this plausible attribution scenario.

The useful hypothesis is narrower: **these labels may identify a counterpart, account, or administrative grouping associated with the writing side of the transaction, rather than simply repeating the seal user's identity.** This is a research target, not a deciphered expression. Commodity specialization, task assignment, repeated transactions, and selective preservation remain alternatives. The hand assignments themselves may have been facilitated by repeated sign sequences, so the observed clustering must not be treated as fully independent blind confirmation.

Another simple interpretation fails descriptively: the main label is not just an encoding of the number of impressions. `WA-DI-NI`, for example, occurs with two and three impressions. Conversely, different labels can accompany the same count.

## 3. The textile connection: useful, but one link carries it

The published textile argument associates cloth sign *164 on Khania roundels with a particular seal, **CMS V Supp.1A 169**. A nodule with the same seal carries *301; another published nodule group carries *74. Younger's entry for KH Wa 1011 independently specifies *301 and this seal. Weingarten's 2017 and 2024 discussions already propose the broader textile association; the 2025 follow-up abstract also continues it. This is not a new semantic discovery.

Sources: [KH Wa 1011](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KHWa1011.html), [KH Wc 2036](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KHWc2036.html), [Weingarten 2017](https://www.academia.edu/35702481/WHEN_ONE_EQUALS_ONE_THE_MINOAN_ROUNDEL), [Weingarten 2024](https://doi.org/10.1093/oso/9780198908746.003.0008), [2025 author abstract](https://bsa.academia.edu/judithweingarten/Papers).

The program represents only reported co-occurrences, without translating them:

```
*301 on a nodule ── seal 169 ── *164 on roundels
*74  on nodules  ── seal 169 ── *164 on roundels
```

The connections from *301 and *74 to *164 both disappear when this seal node is removed. **The minimum number of seal nodes whose removal disconnects the link in this selected graph is one.** Multiple documents supporting the same connection are not multiple independent seal-user routes.

This result does not invalidate the textile hypothesis. It identifies its dependence. Nor is it a universal result for every object in every collection; the graph is explicitly incomplete. It also does not show that *301 means “cloth”: a workshop can handle wool, finished textiles, workers, equipment, obligations, and transfers, and a single sign can act as an abbreviation or a logogram. The *301 embedded in a longer ritual word must additionally be separated from its standalone documentary use.

### A control against turning association into translation

Two different roundels bearing **CMS V Supp.1A 170** carry different categories: a vessel sign *411 on KH Wc 2017 and the human-based composite *568 on KH Wc 2032. The same seal connects them, but that does not make the signs synonymous.

Sources: [KH Wc 2017](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KHWc2017.html), [KH Wc 2032](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KHWc2032.html).

Both seal 169 and seal 170 are described as butterflies in the catalogue. They must not be merged by motif: their full catalogue identifiers designate different seals. Using “butterfly” as an entity key would manufacture an apparent cross-category connection. Similarly, a bird seal at Khania and a bird seal at HT are not the same physical seal merely because their images resemble one another.

### What happened in the search for a second connection

The HT roundel scan did not identify a *164 roundel bearing CMS II.6 110, the bird seal discussed in the HT nodule context. A broader cloth-designated entry, HT Wc 3019, uses **TELA and CMS II.6 33**. A targeted search for that seal's alternative identifier, AT132, returned roundel entries but did not establish a *301/*74 nodule connection. This is a failed corroboration attempt, not proof that corroboration cannot exist. TELA and *164 were not silently equated.

The next decisive check for this domain association would be a second independently identified seal with the required cross-medium connections. One new repeat using seal 169 would add evidence about that seal but would not by itself remove the single-seal dependence.

## 4. An independently numbered allocation—but not a sentence

PYR Wc 4 has five impressions from two seals, divided two and three. The published discussion reports a numeral 1 on each impression. Its partial phonetic expression is conventionally represented `TI-[?]-I-SI?`; its reverse category is uncertain. A comparison with gold has been proposed, but is not adopted here.

Sources: [Younger, PYR Wc 4](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/PYRWc4.html); Weingarten 2017, p.101 n.6 and p.104 n.19. The individual catalogue is ordered 234 then 235 beside 2+3; the dataset follows that association but also tests the swapped association because the original plate was not checked.

A cautious functional rendering is:

> **An account with two seal-defined allocations: two units under one seal, three under the other; five in total.**

This rendering depends on the ordinary one-impression/one-accountable-unit interpretation, here supported by the reported numeral marks. A seal group is not automatically a uniquely named human being. One person could control multiple seals, or a seal could represent an institution or delegated authority.

The arithmetic survives swapping the two catalogue assignments. It also survives reversing the transaction: one model has the recordkeeper receiving the two-and-three units; another has the recordkeeper issuing them. Both retain every numeric observation represented in the model. They are constructive alternatives, not an exhaustive enumeration of ancient transaction types.

**No written action has been identified.** “Gave,” “received,” “delivered,” “owed,” and the commodity name must not be inserted into the inscription as translated words. This is a partial reading of a record's architecture, not success at the original goal of decoding a sentence.

The published outgoing-goods interpretation and Weingarten's alternative incoming-production interpretation cannot be treated as jointly proving a direction. The disagreement is precisely why the seal user's source/recipient role remains a variable in the analysis.

## 5. Results that can be reproduced

Running `python analyse.py` regenerates the JSON results and source-linked CSV. The outputs include:

| Check | Result |
|---|---|
| Fixed seal CMS II.6 142 | 12 records; 8 distinct main labels |
| One-sign insertion comparison | 28 distinct-label pairs examined; one matching pair |
| Strict hand-to-label mapping | 7 usable records; no observed within-hand label conflict |
| Accept tentative hand 109? | Conflict with a strict one-writer/one-label rule |
| *301 / *74 to *164 connections | Each depends on seal 169 in the selected graph |
| PYR Wc 4 allocation | 2 + 3 = 5; direction remains unconstrained by these numbers |
| Newly decoded English sentence | None |

The twelve software tests check implementation: deduplication, sensitivity to uncertainty, exact sign insertion, graph deletion, catalogue identity, and quantity conservation. They do not validate decipherment. A synthetic second bridge is used only inside a unit test; it is not an archaeological observation and is absent from the evidence file.

## 6. Uncertainties deliberately left unresolved

The cloth appendix retains a join-sensitive entry, `KH Wc 2044+2096`, separately. The consulted mirror and the 2017 discussion do not describe the possible relation of fragment 2096 identically; no joint total is computed. A missing seal identifier on KH Wc 2045 is not filled using neighbours. Lower-bound impression counts are not reported as exact quantities. Fraction-marked HT roundels are not assigned one whole unit per impression without discussing the modification. There is also a count/range mismatch in the published *74 group: six objects are described, while the range 1006–1010 names five. The program retains one aggregate edge and does not invent a sixth ID.

These issues matter because false joins, category merges, and specimen duplication can produce apparently strong associations in a small corpus.

## 7. What has changed since the previous round

The prior two-roundel comparison now sits within a larger, explicit set of word–seal–hand relationships. The concrete new working target is the *333-DI-(NA)-SU-KA contrast, evaluated while holding seal identity and impression count fixed. The fact that Younger already links the words is credited; the new work here is the controlled comparison and its limit tests.

The broad textile proposal has also been converted into an auditable dependency: one particular cross-medium seal connection, with an unsuccessful targeted search for a second. That prevents hundreds of related nodules from being mistaken for hundreds of independent semantic identifications.

The most useful research question is now **which difference in a matched record predicts a difference in the written form, after accounting for hand, commodity, amount, and seal?** The NA pair is a concrete starting point. A replicated form change tied to an independently identified participant relation would advance grammar; a genuinely directed transaction would then help constrain the action. Neither relation has been demonstrated here.

**Bottom line:** these tests narrow the target and expose the exact assumptions that remain. They do not constitute a newly deciphered word, a linguistic-family identification, or a sentence in English.

## Sources and access

All object-level source URLs appear in the CSV and JSON. Scholarly sources consulted include Weingarten 2017 (author-posted HTML), Weingarten 2024 (HTML chapter), and the 2025 follow-up abstract. Ina Berg's 2025 experimental research summary was consulted for the limits of physical-document interpretation, not as evidence for a specific word meaning. The original Pyrgos edition and complete primary plate sets were not examined. No exhaustive novelty search is claimed.
