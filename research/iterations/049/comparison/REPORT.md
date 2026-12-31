# What carries over from Linear B?

Four complete long spellings align with Knossos. Every one was known to the analyst before scoring. Outside the exact overlaps, using Linear B to predict further Linear A spellings fails a test that works on two known Greek controls. The result is compatible with local names crossing a language boundary and partial continuity in spelling. This test cannot assign an unseen sign, identify a language relative, or supply a participant or predicate in an A text.

## Separate the spelling evidence from what the spellings mean

Of 186 A types with at least three signs, four appear among 556 Knossos types and none among 702 Pylos types. These are subsets of tablet evidence in a 50-sign comparison alphabet. Direct checks used the published A transcriptions and apparatus in Godart and Olivier, *GORILA* [I](https://lineara.xyz/papers/GORILA-Vol1.pdf) and [III](https://lineara.xyz/papers/GORILA-Vol3.pdf), with relevant corrigenda in [V](https://lineara.xyz/papers/GORILA-Vol5.pdf), pp. 71–74, 79. For B, both DĀMOS and LiBER were consulted. The indices draw on related editions. Repetition across databases adds no archaeological witness.

| Conventional form | A edition checked | B record and what it warrants |
|---|---|---|
| DA-I-PI-TA | ZA 8.5 and ZA 10a.4–5, III pp. 165, 169 | [Bk 799+8306.1](https://liber.cnr.it/tablet/view/2707) heads a list with KE-DO-SI-JA. Men below do not determine whether the heading names a person or place. Compare [Uchitel 2016, p. 18](https://revistas.usal.es/dos/index.php/0544-3733/it/article/download/16605/17238/57298) for a place interpretation. |
| I-TA-JA | HT 28a.6, I p. 53. The Navarre page pointer leads to another text. | [Ap 769.2](https://liber.cnr.it/tablet/view/2656) associates I-TA-JA with MUL 1. This is a particularly good B personal comparator. The A entry has a commodity and quantity, insufficient to import that class, gender or role. |
| KI-DA-RO | HT 117a.9, I p. 197 | [E 842.3](https://liber.cnr.it/tablet/view/3872) places it before GRA. DĀMOS and LiBER differ on the uncertain following amount. No personal identity follows. |
| PA-RA-NE | HT 115a.4 and b.1, I pp. 189, 191, two faces of one palimpsest | [Vc(5) 7616+7839](https://liber.cnr.it/tablet/view/872) has a one-unit entry. A number alone cannot establish the category. |

[Uf(1) ‹311›.2](https://liber.cnr.it/tablet/view/619) reads **]ta-na-ti**. LiBER flags the missing original. This is a broken comparator, as previously recognized by the project. PA-I-TO was removed in advance because C046 found both A readings qualified. Short matches including MA-DI were ineligible in the long-form count. No completion, vowel substitution, homophone merger or relaxed final sign was allowed.

The four hits exceed the mean under global recoding (0.324), frequency-block recoding fixing bare vowels and glides (0.542), and independently shuffling each sign column within lengths (0.841). The corresponding one-sided reference fractions are .0006, .0006 and .0076. Paying for 12 overlap comparisons gives .0072, .0072 and .0912. Paying for the broader 36 scored contrasts would give .0216, .0216 and .2736. Even those charges omit historical selection. The first two shuffles break other real spelling regularities. The third destroys within-word dependencies. None is a model of two historically unrelated languages.

Conditionally allocating four site-exclusive matches between sites by length gives .0565 for all four at Knossos, including three out of the 244 Knossos-only vs 229 Pylos-only three-sign types and one out of 191 vs 270 four-sign types. This diagnostic assumes equal chances within length. Geography was already suspected. Removing the pre-exposed list leaves **0/181** for either site. This operation removes real evidence too, so its force is that the apparent success supplied no additional lexical prediction.

## Test transfer without reusing exact words

The no-known-relative baseline learns from target types alone. Each type occurs once. Five folds reserve whole types. At a given length the model knows whether a position is initial, internal or final. It estimates the next sign from that class and the preceding sign, with 10 pseudo-observations from a position distribution smoothed by 0.5 per sign. The transfer model mixes 75% of this probability with 25% from a separate source trained on Pylos. Smaller held-out log loss is better. A positive gain can arise just from smoothing, so the key comparison uses the identical model with false sign mappings.

Each row pair has the same type count and length histogram. In the second pair, every type shared with Pylos is removed from both targets. The third further excludes words with a bare vowel or J/W-series sign from all three inventories of words. The full 50-way probability support stays fixed. The shuffle reference holds those easy classes fixed and permutes the other observed signs within descending frequency blocks of five, the last possibly smaller.

| Target | Types / signs | Target-only bits/sign | Blend | Gain | Mean shuffled gain | One-sided fraction |
|---|---:|---:|---:|---:|---:|---:|
| A, all | 261 / 792 | 5.3782 | 5.3103 | .0679 | .0544 | .1332 |
| Knossos, all | 261 / 792 | 5.3249 | 5.1077 | .2172 | .0947 | .0002 |
| A, no exact Pylos forms | 258 / 786 | 5.4102 | 5.3642 | .0460 | .0497 | .6102 |
| Knossos, no exact Pylos forms | 258 / 786 | 5.4147 | 5.2433 | .1714 | .0858 | .0002 |
| A, restricted further | 157 / 446 | 5.3000 | 5.1791 | .1209 | .0894 | .0436 |
| Knossos, restricted further | 157 / 446 | 5.2076 | 5.0281 | .1795 | .1137 | .0004 |

The most favorable A transfer row gives .5232 after charging the 12 transfer comparisons including unrestricted shuffles. All three Knossos comparisons pass even the broader 36-way charge. On 40 further seeded fold assignments and Knossos draws without exact Pylos words, the median gain above matched shuffles is **+.0008 bits/sign for A** (5th–95th percentiles −.0051 to +.0092) and **+.0844 for Knossos** (+.0648 to +.1020). These are reproducibility ranges on largely reused data. They are not confidence intervals.

## What could be recovered with the labels erased?

Each target is recoded by a secret permutation, and the order of its types is randomized. For signs occurring at least five times the assignment algorithm receives only initial, interior and final distributions, then minimizes summed squared Hellinger distance to Pylos profiles under a one-to-one mapping to 50 possibilities. The key is supplied only for assessment. The threshold uses all target occurrences for this separate unsupervised exercise. Here the no-overlap screen does use the conventional labels to form the sample. The all-types row avoids that exclusion.

| Target | Profiles agreeing with conventional key, all | Without Pylos exact types | Further restricted |
|---|---:|---:|---:|
| A | 3/40 | 3/39 | 1/32 |
| Knossos | 7/45 | 2/47 | 3/32 |

Uniform random injection expects one fiftieth of eligible labels. This method recovers too little even with Greek to validate individual A values. In the much easier task of choosing the better of two permutations given every other sign, Pylos prefers the conventional key over 546/741 swaps for A and 1,034/1,081 for Knossos without exact Pylos forms. These comparisons share signs and words. Repeating the *entire* score under matched key permutations gives reference means of 62.6% and 77.5% respectively, against observed 73.7% and 95.7%. A's reference fraction .011 becomes .396 under the 36-way charge. This diagnostic uses an unblended foreign model over the whole target, asks a local question and grants virtually the entire key. It cannot recover a reading by itself.

## Follow the most promising failure

A separate Greek control from the remaining mainland tablets left 102 matched types per target (352 signs) after removing all words shared with either training site and matching lengths. Training on Pylos and Knossos separately put the true mapping above all 999 matched shuffles in each of four Greek tests (prediction gain and pair preference per source). For A the corresponding raw fractions were .115 and .044 with Pylos, .008 and .004 with Knossos. Of those A results only Knossos pair preference survived an eight-test charge, and none survived a charge of 34.

The apparent Knossos advantage generated a specific prediction for the **148 remaining A types** (413 signs). Their labels had entered the earlier Pylos analysis, but their spellings had not been scored here by a Knossos model. The baseline was trained solely on the preceding 102 A types. The prediction failed twice.

- Knossos improved the target-only model by .13884 bits/sign. Matched shuffles improved it by .13715 on average. Of 9,999 shuffles, 4,645 did at least as well, giving .4646 with the observed trial included.
- Knossos beat Pylos by .01539 bits/sign. Matched shuffles produced a larger mean difference of .02823. The paired one-sided fraction was .731.

The complement has more short words and no five-sign type, so this challenge chiefly tests shorter spellings. It supplies no reason to extrapolate from the four matching sequences to general Knossos spelling transfer. The Greek controls show sensitivity to strong continuity at this size. More distant kinship, contact, dialect variation and changed spelling conventions remain open. No inference about another language family can be made from these two Linear B sources.

## Provenance, exposure and reproducibility

The project already discussed PA-I-TO, MA-DI, KI-DA-RO and the broken TA-NA-TI. The analyst also saw [a public claim about exact matches](https://ciphers.jic.io/en/cipher/lineara) and Uchitel before scoring. The prior list in DESIGN.md marks this exposure. DESIGN.md, RECHECK_DESIGN.md and KN_DESIGN.md record the order of decisions. These are internal records without external preregistration. All A evidence was previously available. The family multipliers account for the enumerated tests only.

- A uses the inherited discovery snapshot (lineara.xyz, [project source](https://github.com/mwenge/lineara.xyz)) and the [Navarre-AI snapshot](https://github.com/Navarre-AI/linear-a/tree/e4cb48bce98ba9f0979511774b5fa4338e64be35) with [SigLA](https://sigla.phis.me/) word divisions, E. Salgarella and S. Castellan. Of 367 eligible SigLA tablet records, 323 joined the other tablet index. Among 604 plain candidate tokens, 527 were also listed on that face. Requiring the same number of clean AB glyphs and excluding the two PA-I-TO records left 381 tokens of 261 types. The agreement check asks only whether both sources list a type on the same face. It does not align individual tokens. The matching layers can both omit uncertainty. Only the four positive long matches were checked individually in the A edition. KN Zg 57/58, KH 105 and stone vessels are outside scope.
- B uses F. Aurora, University of Oslo, [DĀMOS](https://damos.hf.uio.no/about/database/), pinned [pyaegean v2 extraction](https://github.com/ryanpavlicek/pyaegean/releases/download/damos-corpus-v2/damos-corpus.json), dated 11 June 2026. Input includes 4,158 Knossos and 961 Pylos tablet records. Plain whitespace-delimited tokens, with no editorial punctuation stripping, yield 1,464 and 2,475 tokens (702 and 789 types). Other retained B tokens come from Thebes, Mycenae, Tiryns, Hagios Vasileios and Iklaina. No implication that a token without attached brackets is epigraphically secure. A [public index](https://github.com/Zolden/DecipherLinearA/blob/e4d7a256f2ee6c646ebe8090f1bc00fe99b6bff6/liber_tablets_index.json) helped locate LiBER records. All diagnostic record links were checked directly.
- The bundle includes transformed type lists, counts and provenance only. A entries identify the face and 1-based discovery token. B entries give DĀMOS ID, short heading and 1-based physical text row, then site where present. Append the ID to https://damos.hf.uio.no/ for each record. See index.json for full source attribution. The derived data are for noncommercial use under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), subject to the underlying source terms. No plate is redistributed.
- The 50-sign alphabet in extract.py is conditional on conventional labels. Of its signs 47 occur in the A screen. No JU, `*56`, RA₂, PU₂ or other subscripted reading is silently collapsed. The design is deliberately conservative and incomplete. Neither the benchmark nor the randomized assignments simulate the independent discovery of word boundaries or of a shared sign inventory.

Run the following from this directory. The bundled indices suffice. The reference run used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Unrounded values and samples are in the JSON results. Each reference fraction is (1 + number at least as high) divided by (1 + number simulated). The main tests use 4,999 permutations, the swap and third-collection diagnostics 999, the 40 repeats 99 per run, and the last challenge 9,999. Pseudorandom streams are deterministic. Small differences in floating point or tied assignments can occur across numerical libraries.

```sh
python test.py
python sensitivity.py
python recheck.py
python heldout.py
```

To regenerate the indices, run `python extract.py PROJECT_ROOT DAMOS_JSON` before the four commands and pass the same DĀMOS file as an argument to `python recheck.py`. PROJECT_ROOT must contain the original corpus and C046 data at the relative paths specified in extract.py. Input digests are checked. Other materials are for the source audit. GORILA I, III and V PDF SHA-256 hashes are respectively `89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4`, `b64919651686168e38e0f86bb2c0db9535a8aad093d20e7adc0190d262757bae` and `fbddb2d2edf7ac11f94c72b7b0031132b394b5e04d63b6cf00488ff36e1bcb90`.

A fresh replay from the three pinned source inputs regenerated both indices and all four numerical result files byte for byte.
