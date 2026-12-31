# What can the masked strings predict?

The analyst saw only anonymous rows and recoded signs. Each row serves as one object. Separate objects need not be independent compositions. The family definitions and test design arose from inspecting these data. Holding rows out of frequency estimation cannot turn the original observations into a fresh validation corpus. All tests concern visible strings. They assign no sounds, meanings or readings to uncertain signs.

## Fixed patterns

Positions marked 0 and 1 below denote two attested alternatives. The labels have no meaning beyond this table. Every occurrence requires exact contiguity after removing line breaks. A divider, damage mark or space interrupts a match. A failure to match leaves the family unclassified.

| Family | 0 | 1 |
|---|---|---|
| P | 57 01 44 54 10 31 | 57 01 44 54 10 02 |
| Y | 31 22 25 | 57 22 25 |
| Z | 31 29 29 39 | 57 29 29 39 |
| A | 43 40 28 | 43 40 58 28 |
| B | 44 19 40 16 | 44 19 40 07 40 |

The proposed order allows any subset of P, Y, Z, A and B in that order, with unexamined material between them. On the first input, holding out each object and learning pair order from the others reproduces eight of eight sequences given their motif inventory. A single nearest donor, chosen by maximum inventory overlap, also scores eight of eight. Two objects supply 20 of 30 pair comparisons. The two remaining trigrams occurring outside these motifs on at least three objects are C = 60 58 33 and D = 43 32 08. D precedes Z on M007 and follows it on M050. The larger order model recovers eight of ten sequences. A fixed full-text order cannot accommodate both examples without allowing a repeated or movable element.

## Testing variation at two positions

On the first input, Y and A agree in M043 and M050 (0,0) and in M015 and M036 (1,1). Leaving each row out predicts the other member in either direction, but a two-sided Fisher test gives 1/3 before accounting for the search. Z does not substitute reliably for Y. M012 has Z0 with A1. The internal 26/64 exchange in M043 and M049 occurs once per alternative. Neither hidden value can be recovered from the other row alone.

To test broader prediction, withhold a whole object, supply its motif inventory and conceal each possible pair of alternatives in turn. For each concealed alternative, a donor contributes one vote per matching visible cue. With no matches use the training marginal. Multiply the two predicted distributions. Contrast that model with independent marginal frequencies and with copying both alternatives from one complete donor, maximizing cue matches minus mismatches. Unknown cues cast no vote. Tied donors pool their counts. Each binary or four-way distribution receives one total pseudocount spread evenly. Exact hits split ties. Loss in bits is the negative base-two logarithm of probability assigned to the correct pair. Average masks within each object before averaging objects.

## Testing local composition without the named families

Generate five-sign paths by joining two observed triples at a common middle sign. Invert this construction for every intact five-sign window by hiding the second and fourth signs. If the visible sequence is a, c, e, learn the most frequent middles of a–c and c–e separately, after excluding every window of that object. Both contexts require training support. A novel frame has no donor matching all three visible positions. Eligibility and novelty are determined without the two answers. A nearest-copy baseline takes the modal pair among complete windows of minimal Hamming distance on the visible signs. A second baseline maximizes the two one-step transition probabilities multiplied together for each gap. Tied maxima divide credit equally. The local procedure is itself equivalent to copying two short pieces. It can demonstrate reuse, but cannot distinguish meaningful composition from stitching familiar strings together.

Two adversarial controls shuffle prefixes or suffixes of equal length between uninterrupted runs at a matching sign or sign pair. Every individual run keeps its length. Global counts through bigrams or trigrams respectively are preserved. Each shuffle reruns extraction and withholding. A comparison uses the summed within-object advantage over a baseline divided by all 53 rows, with zero contribution from rows lacking eligible novel windows. Reported tail fractions use 1,999 shuffles and a plus-one correction. These are descriptive sensitivity checks. No shuffle corrects for the original choice of hypotheses.

## Effect of the source audit

The original input has 514 recoded numeric tokens. The second version masks selected questionable or supplied material in nine of the same 53 objects and retains 491 tokens. It cannot ensure that every remaining token is secure. The second pass keeps the hypotheses fixed.

**Both Y0+A0 observations disappear under stricter masking.** M043 loses a fully observed Y, and M050 loses A. M015 and M036 still show Y1+A1, leaving no contrast to predict. The 26/64 contrast also loses its M043 witness. For order, five of six objects have an unambiguous predicted order. M036 admits two orders because the remaining rows never jointly supply A and B. Dividing credit equally gives 5.5 of 6 for the order model and 5.2 for a nearest donor. D still reverses position relative to Z.

| Input | Objects / masks | Conditional hit | Marginal hit | Copy hit | Conditional bits | Marginal bits | Copy bits |
|---|---:|---:|---:|---:|---:|---:|---:|
| First pass | 4 / 26 | 45% | 45% | 32.5% | 2.145 | 2.455 | 2.260 |
| Stricter masking | 4 / 22 | 25% | 37.5% | 27.5% | 2.383 | 2.370 | 2.288 |

The first-pass advantage of 0.115 bits over copying is equaled or exceeded in 49.6% of shuffles that preserve each row’s visible motif set and variant margins within each distinct set. The 0.310-bit advantage over independence turns into a 0.144-bit disadvantage when M036 is removed. Under stricter masking both baselines outperform conditional composition. The strongest stratification then leaves the score invariant, so it cannot test the effect.

### Two hidden signs in new frames

Each denominator below counts windows having both local contexts represented in training but no complete three-anchor match there. The first-pass default has 95 intact windows, 49 with both contexts supported. Stricter masking leaves 78 intact and 39 supported. Cells report total credit, counting both signs jointly. Multiple overlapping windows on one object do not constitute independent tests.

| Input and segmentation | New frames / objects | Triple composition | Adjacent chain | Nearest copy |
|---|---:|---:|---:|---:|
| First pass, join lines | 12 / 7 | 7 | 6 | 1.33 |
| First pass, split lines | 6 / 4 | 4 | 3 | 1.33 |
| First pass, join lines and dividers | 23 / 14 | 7.5 | 5 | 7.5 |
| Stricter, join lines | 10 / 6 | 8 | 7 | 2.33 |
| Stricter, split lines | 7 / 5 | 5 | 4 | 2.33 |
| Stricter, join lines and dividers | 25 / 16 | 9.5 | 8 | 9.28 |

With stricter masking and equal object weights the default hit rates are 66.7%, 58.3% and 27.8% in the same model order. Joining through dividers changes them to 37.5%, 34.4% and 44.1%. In both default inputs the only additional success over the adjacent chain is M036, where 44 _ 31 _ 65 is reconstructed using 44 40 31 from M031 and 31 17 65 from M015. No genuinely damaged position was filled.

| Input | Trigram-preserving shuffle | Fraction matching gain over nearest copy | Fraction matching gain over adjacent chain |
|---|---|---:|---:|
| First pass | Prefix | 0.939 | 0.9435 |
| First pass | Suffix | 0.9555 | 0.977 |
| Stricter | Prefix | 0.876 | 0.881 |
| Stricter | Suffix | 0.9415 | 0.6185 |

The raw count of eight successes looks unusual under one weaker control preserving only bigrams (prefix tail fraction 0.015) but loses that property in the opposite direction (suffix 0.3555). Trigram-preserving controls readily reproduce the apparent advantage over both baselines. Together the results support repeated ordered strings and local reuse. They provide no robust evidence here that a shared variable controls separate choices or that the ordered fragments encode a productive linguistic rule.

## Reproduction

From this directory run the following with Python 3.9 or later and its standard library.

```bash
python -B masked_study.py
python -B masked_order.py
python -B rerun_strict.py
```

The first input is `blind.json`. The audit input is `strict.json`. The wrapper refreshes group membership using the original strings as patterns, writes the second pass under `strict/`, and leaves all original results untouched. The default seed is 17041. The row-level TSV files document all scored masks and windows. The result JSON files include the additional nulls and sensitivity tests. The groups in `masked_contrasts.json` were nominated before fitting the predictors. They reflect full-corpus inspection and should be treated as hypotheses for an independent sample.
