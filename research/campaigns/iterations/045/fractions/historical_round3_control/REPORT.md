# Linear A: competing readings and the search for an independent participant

**Research continuation · 5 September 2026**  
**Verdict:** The proposed `TA-I-*123` restoration is not unique. A different attested group, `TE-*123`, also fits the surviving ending. Two sealed documents provide a more concrete way to investigate participants, but neither their written label nor the direction of the transaction has been independently decoded. No new English sentence is established in this pass.

## 1. What changed

This pass moved from a very small restoration inventory to four explicit tests: competing completions of IO Za 16, the information supplied by ordered account lists, quantity relationships between ZA 4 and ZA 15, and written labels paired with physical seal impressions.

The strongest new constraint is straightforward: **a longer word ending in `*123` is possible, but `TA-I-*123` is not the only known group that could supply that ending.** The strongest new research direction is also concrete: **use documents that combine writing with seal impressions, so that the participants can be investigated through evidence other than the presumed meanings of their words.**

These are tests and constraints, not deciphered vocabulary. The inscriptions and the published ordered-list hypothesis are earlier scholarship. This pass contributes an expanded candidate comparison, an exact order-information calculation, and narrowly specified countermodel tests. I have not established publication priority for these analyses.

### Scope of the executable analysis

| Component | Material actually analyzed |
|---|---|
| Restoration inventory | 23 selected group occurrences, including 19 inherited from the preceding bundle and four additions |
| Strict restoration inventory | 21 fully readable occurrences, representing 17 distinct complete groups in the consulted transcriptions |
| Ordering analysis | 14 reduced lists published by Davis and Valério; not fresh transcriptions of 14 entire tablet faces |
| Quantity comparison | Four paired labels on ZA 4 and ZA 15; three pairs retained when doubtful label readings are excluded |
| Seal comparison | Two roundels carrying `KA-KU-PA`; one separately catalogued roundel as a numerical/physical control |
| Software checks | 35 passing unit tests; these verify implementation, not a decipherment |

The Explorer corpus was searched in the browser to locate candidates. It was **not downloaded and computationally parsed in full**. The resulting small inventory is therefore not a corpus-frequency census or an exhaustive list of possible completions. New records were checked against the mirrored scholarly transcriptions where accessible; one explicitly marked internal-sign negative control remains derivative-only.

## 2. IO Za 16: a restoration now has a concrete rival

The consulted edition preserves the end of a group followed by a divider:

```text
]*123 • JA-SA-SA-RA-ME • U-NA-RU-KA[
```

The missing left edge is not an observed word boundary. The final continuation of the UNA expression is not used here: the mirror supplies additional signs after the break. [S1]

In the preceding pass, `TA-I-*123` was the only complete multisign match in a deliberately small inventory. It is attested on HT 9a and HT 39; an occurrence on HT 9b has a doubtful I. The broader search found `TE-*123`, followed by 12 on ZA 20.3. [S2–S4]

| Candidate group | Source of the comparison | Prefix that IO Za 16 would have lost | Present status |
|---|---|---|---|
| `*123` | Standalone interpretation of the fragment | None | Compatible, not proved |
| `TE-*123` | ZA 20.3 | `TE` | Compatible, not proved |
| `TA-I-*123` | HT 9a.4–5; HT 39.1 | `TA-I` | Compatible, not proved |
| `…A?-ME-*123` | KH 53.1 | Incomplete and partly doubtful | Evidence of another possible ending environment, not a complete lexical candidate |

The exact matcher returns **two complete multisign candidates**, not one. Both are comparisons to already published sign groups. Neither has been restored on the object by new physical evidence.

The short group is not automatically more likely simply because it requires fewer missing signs. Conversely, the longer group is not automatically more likely because it occurs on more than one tablet. The number of missing signs in this particular group has not been established, and frequency estimates from a selected sample cannot provide an appropriate prior.

### Boundary and capacity tests

| Additional evidence, hypothetically established | Consequence within the three displayed candidates |
|---|---|
| A divider immediately before the surviving `*123` | Rejects both longer groups |
| Space for at most one missing sign of this group | Permits the standalone interpretation and `TE-*123`; excludes `TA-I-*123` |
| Space for at most two missing signs | All three remain possible |
| A joining fragment preserving `TA-I` immediately before `*123`, without a divider | Supports the longer identification |

These are conditional discriminators, not measurements made in this pass. Even an exact physical capacity would not exclude unattested words of the same length. I could not retrieve the original two-page IO Za 16 publication for a new examination, and did not measure a break from an inadequate image.

### A transcription label must not become a meaning

The Explorer displays the corresponding groups as `TA-I-AROM` and `TE-AROM`. It likewise has `A-AROM-TE` and `DU-AROM-A`. The program converts this source-specific display alias to neutral `*123`, retaining the sign’s position in the group. It does not interpret every occurrence as “aromatics.” The HT 9 commentary explicitly considers a phonetic use of the sign there. [S2, S5, S6]

`A-*123-TE` and `DU-*123-A` are useful negative controls: **they contain `*123`, but do not end in it**. Because a right divider survives on IO Za 16, these entire groups cannot match its surviving ending. The matcher rejects them.

This establishes neither a universal syllabic value nor a universal commodity meaning. A sign can have different functions in different contexts; the editorial hyphens alone do not constitute a new physical demonstration of linguistic word division.

## 3. Ordered lists: what repetition really contributes

Davis and Valério identify a 19-label series, including `TA-I-*123`, with a proposed circular order readable in either direction. Their first six listed faces construct the sequence; eight further faces are described as conforming to it. Their discussion also records exceptions and editorial decisions. This is their published finding, not a newly discovered corpus pattern. [S7]

I asked a narrower mathematical question: **under that flexible model, how much can a short matching order tell us?**

Assume a fixed circle, an unknown starting point, either direction, and permission to omit intervening labels. For three distinct labels A, B and C, the clockwise rotations give ABC, BCA and CAB. The opposite direction gives ACB, CBA and BAC. Together they exhaust all six orders.

Therefore, a three-label list supplies no ordering discrimination under this model. This does not mean it supplies no archaeological information, or that a longer list is uninformative. It means its order alone cannot distinguish one underlying circle from another when both directions are permitted.

### Exact enumeration

The program enumerates all permutations for one through eight distinct labels. For k ≥ 3, the compatible fraction is `2 / (k − 1)!`.

| Distinct labels | Accepted orders | All orders | Fraction compatible with a fixed reversible circle |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 1 |
| 3 | 6 | 6 | 1 |
| 4 | 8 | 24 | 1/3 |
| 5 | 10 | 120 | 1/12 |
| 6 | 12 | 720 | 1/60 |
| 7 | 14 | 5,040 | 1/360 |
| 8 | 16 | 40,320 | 1/2,520 |

**These fractions are combinatorial properties, not empirical p-values for Linear A.** The label set and circle were selected using the inscriptions; tablets are not demonstrably independent random permutations. Multiplying the fractions would not yield a justified significance level.

Applying this information check to the published reduced lists, only **three of the eight additional faces** contain enough distinct selected labels for their order to discriminate under the model: HT 13, HT 10a and HT 9b. The other five have two or three distinct labels. The two simple A–B–A closures do not remove this ambiguity.

A preservation sensitivity check is important for HT 9b: the mirrored edition marks uncertainty within each of its four selected groups—PA-DE, *306-TU, *324-DI-RA and TA-I-*123. A strict “no doubtful signs” policy therefore removes that particular four-group confirmation. [S2] This is not a judgment that those readings are incorrect, nor a claim that all other faces have been freshly collated. It shows the dependence of that confirmation on accepted uncertain readings.

**Practical consequence:** longer, independently preserved sequences deserve more evidential weight than many short sequences that the model must accept anyway. Ordered-list agreement can support a structural proposal; it cannot by itself tell us whether its entries are people, offices, places, donors or recipients.

## 4. ZA 4 and ZA 15: equal quantities do not identify the action

Younger connects KA-DI’s three units on ZA 4 with its three units on ZA 15 and interprets the latter as payment of the former obligation. That is a scholarly interpretation worth testing—not a literal, separately deciphered occurrence of the words “owed” and “paid.” [S8, S9]

The paired labels provide a useful control:

| Published label | ZA 4 | ZA 15 | Change, ZA 15 minus ZA 4 |
|---|---:|---:|---:|
| QE-SI-ZU-E | 4 | 57 | +53 |
| Ib-NU-MA-RE | 13 | 6 | −7 |
| SI-PI-KI | 5 | 2½ | −2½ |
| KA-DI | 3 | 3 | 0 |

The PI in SI-PI-KI is doubtful on ZA 15, so that pair is excluded from the strict test. Its quantity uses the explicit assumption J = ½. “Ib” is retained as the edition’s sign-variant label, not analyzed as a grammatical ending.

### A deliberately narrow settlement model

Suppose these are the same entities, the same comparable commodity units, and one closed assessment/settlement interval, with no advances, overpayments, revisions or carryovers. Then settlement quantities cannot exceed assessed quantities.

Taking ZA 4 as the assessment and ZA 15 as its settlement fails at QE-SI-ZU-E: 57 exceeds 4. Reversing the documents fails at Ib-NU-MA-RE: 13 exceeds 6. Both counterexamples use the strictly readable label pairs.

This **does not refute every possible account relationship** or the possibility that KA-DI’s particular entries are connected. It rejects the simple blanket model under its stated assumptions. An expanded explanation needs independent evidence for intervals, subtypes, revisions or other distinctions, rather than using the desired meaning to supply them.

The within-tablet check also retains a discrepancy. On ZA 15, the first five quantities sum to 78½; the last four sum to 17; all nine sum to 95½. The two closing figures are 78 and 17, totaling 95. This half-unit issue is already noted in the source commentary. It is not a new discovery, and the code does not silently remove it to create an exact reconciliation. [S9]

### Why the direction remains ambiguous

The code constructs a hypothetical set of transfers from the named entities to an unspecified account centre, and reverses every transfer. When the observations consist only of the same entity labels, commodity labels and quantities, both constructions reproduce them.

This is a restricted symmetry demonstration. It is **not** a proof that the whole Linear A corpus is incapable of revealing direction. It identifies the missing kind of evidence: something that distinguishes source from recipient independently of those undirected associations.

## 5. Sealed documents: an additional source of participant evidence

Roundels combine writing with physical seal impressions. They therefore offer something the word-order exercise lacks: another observable channel associated with the transaction. Their use as records of outgoing transactions is an existing archaeological interpretation, not a new decipherment generated here. [S10]

An official museum catalogue describes a roundel with a bovine logogram and the numeral 5, alongside five impressions of the same seal. That is a useful physical/numerical agreement. It does not spell out a participant’s name or an action word. The museum’s interpretation of document function must remain distinct from those direct observations. [S10]

### The KA-KU-PA comparison

| Document | Written group on side a | Groups on side b | Seal impressions | Published seal identifier |
|---|---|---|---:|---|
| HT Wc 3015 | KA-KU-PA | *303 | 3 | CMS II.6 11 / AT125 |
| HT Wc 3016 | KA-KU-PA | *304+PA; *303+D | 2 | CMS II.6 21 / AT112 |

The written group repeats while the identified seal designs differ. These observations are transcribed from the published records; the seals were not reattributed from photographs in this pass. [S11, S12]

The strict hypothesis “the same written group identifies one particular seal design” therefore fails on this pair. However, **a different seal design is not proof of a different human**. A person might use more than one seal or act through agents. The comparison does not exclude a personal name.

Three broad explanations remain live: a personal designation with multiple seals or agents; a shared institution/account category; or a recurring transaction expression. These are not assigned equal probabilities, and they are not an exhaustive semantic inventory. None has yet won the comparison.

**What makes this direction worth pursuing:** a systematic comparison of written groups, seal identities, commodities, contexts and scribal hands could test those explanations against partially independent observations. For instance, many written groups accompanying one securely identified seal owner might behave differently from a common institution label accompanying many independently identified agents. Both the identity and direction assumptions would need their own evidence.

The operational description currently justified by the consulted transcription is only:

```text
HT Wc 3016:
KA-KU-PA-associated record;
side-b groups *304+PA and *303+D;
two impressions of seal AT112.
```

It is **not yet**:

```text
“Kakupa received two units of grain.”
```

That tempting English sentence would add an unproved personal-name interpretation, recipient role, commodity identification and quantity-to-unit mapping. Even a secure contextual identification of an outgoing transaction would not automatically decipher an unwritten or unidentified verb.

## 6. Which observations would be most decisive?

| Target | Competing explanations it addresses | What success would establish—and what it would not |
|---|---|---|
| A physical left boundary or joining fragment for IO Za 16 | Standalone sign versus longer group; TE versus TA-I | Group identity, not automatically its meaning |
| Independent identification of a seal owner or representative | Person name versus institutional/category label | A participant connection, not automatically source/recipient |
| A securely directed transaction tied to that same seal and written label | Inward versus outward transfer | Direction of a particular transaction, not a complete grammar |
| A further independently readable construction using the same expression | Isolated formula versus productive grammatical pattern | Generalization of the proposed interpretation |

The move toward sealed documents is a change in research priority, not an announcement that a seal gives us a bilingual text. The point is to look for evidence that breaks the remaining symmetries instead of accumulating more examples that fit both sides equally well.

## 7. Reproduction, access limits and novelty

Run from this directory with Python 3.10 or later:

```sh
python build_data.py
python analyse.py
python -m unittest -v
```

The analysis itself requires only the Python standard library. The optional HTML renderer uses `mistune`, but the rendered report is already supplied. The test suite contains 35 tests. It covers uncertain signs, boundaries, negative controls, exact permutation counts, preserved fractions, and deliberately limited semantic claims.

`evidence.json` contains the selected observations and source identifiers. `results.json` records all computed outputs. `claim_ledger.csv` separates prior scholarship, new calculations, interpretation and unresolved alternatives. `baseline_evidence.json` preserves the prior dataset so the expansion is visible. `SHA256SUMS.txt` identifies the delivered files.

Limitations are material: the full corpus was not parsed; no new object autopsy was performed; seal ownership was not independently established; the original IO Za 16 PDF could not be retrieved; some newer research was located only through metadata. A broad literature search is not proof that an analysis has never been published. No claim of publication priority is made.

**Bottom line:** this pass yields a genuine rival to the earlier restoration, an exact measure of which ordered-list comparisons can discriminate, and a small writing-plus-seal dataset that tests a participant-identification shortcut. These constrain the next attempt. They do not establish an English sentence whose action and participant roles are independently supported.

## Sources

Ancient-text groups and numerical records are reproduced here as research data. Modern interpretive claims are attributed separately.

**S1.** John G. Younger, IO Za 16, mirrored transcription and commentary; cites the 2002–2003 edition, pp. 443–444. [Consulted text](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/IOZa16.html). [Original publication landing page; full text not retrieved in this pass](https://revistas.usal.es/dos/index.php/0544-3733/article/view/16498/17135).

**S2.** Younger, HT 9; GORILA I, pp. 18–19. [Text, uncertainty marks and commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT9.html).

**S3.** Younger, HT 39; GORILA I, pp. 74–75. [Text and commentary](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT39.html).

**S4.** Younger, ZA 20; GORILA III, pp. 192–193. [TE-*123 on line .3](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA20.html). Younger, KH 53; GORILA III, pp. 76–77. [Partial group](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/KH53.html).

**S5.** Younger, HT 96; GORILA I, pp. 156–157. [A-*123-TE in the heading](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT96.html).

**S6.** Linear A Explorer, [machine-readable derived corpus](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/LinearAInscriptions.js). Browser search and selected records only. Its English `translatedWords` fields were not used as evidence.

**S7.** Brent Davis and Miguel Valério (2020), “Names and Designations of People in Linear A: A Contextual Study of Tablets HT 85 and 117,” Aegaeum 44, pp. 23–32, especially Tables 6–8. DOI 10.2307/j.ctv1q26kwq.9. [Author-posted text](https://www.researchgate.net/publication/352343395_Names_and_designations_of_people_in_Linear_A_A_contextual_study_of_tablets_HT_85_and_117). The HTML text extraction was read; this pass does not constitute a fresh collation of the underlying tablets.

**S8.** Younger, ZA 4; GORILA III, pp. 148–150. [Text and interpretation](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA4.html).

**S9.** Younger, ZA 15; GORILA III, pp. 182–185; commentary also cites Schoep (2002), p. 100. [Text and interpretation](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA15.html). Retrieved through Exa and the GitHub connector after direct browser failures.

**S10.** Heraklion Archaeological Museum, “Clay impressed roundel,” inventory Π-Ν83, Gournia. [Official catalogue](https://ca.heraklionmuseum.gr/ca/pawtucket/index.php/Detail/objects/347). The indexed catalogue text was accessible; direct page retrieval timed out. The catalogue cites Erik Hallager, *The Minoan Roundel and Other Sealed Documents in the Neopalatial Linear A Administration* (1996).

**S11.** Younger, HT Wc 3015; GORILA II, p. 76; *Roundel* II, p. 27. [Text, impression count and seal identifier](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HTWc3015.html).

**S12.** Younger, HT Wc 3016; GORILA II, p. 77; *Roundel* II, p. 28. [Text, impression count and seal identifier](https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HTWc3016.html).
