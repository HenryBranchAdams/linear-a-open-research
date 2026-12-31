# Controls for HT 123 and the alternative to the restored 1 E

## P25 · Can the footprint of a point decide the reading?

No universal rule survived. We took specified dividers and pairs of tens on other tablets. We measured their connected dark areas under P22's 24 combinations of radius, blur and threshold. A zero area forces abstention. The comparison concerns the printed halftone, with no claim to recover pit depth. The same marked point under different settings is one observation.

| Face | Divider smaller than both tens | Overlap | Larger | Failed |
|---|---:|---:|---:|---:|
| HT 86a, opening | 22 | 0 | 0 | 2 |
| HT 120 | 18 | 0 | 0 | 6 |
| HT 13, first | 22 | 0 | 0 | 2 |
| HT 104, first | 21 | 0 | 0 | 3 |
| HT 86a, same opening against second pair | 7 | 11 | 0 | 6 |
| HT 13, second divider | 0 | 3 | 21 | 0 |

On HT 123b, comparing .3 with .4 gives 16 votes for divider and eight abstentions. Using .2 as control gives 18 and six. The weights are descriptive. The first HT 86a singleton appears more like a ten in 20 settings, a divider in one, unresolved in three. The HT 13 singleton gives 22 and two unresolved. Failures at other points retire any automatic reading.

**Selection and departures.** [GORILA I](https://lineara.xyz/papers/GORILA-Vol1.pdf), PDF sheets 170 and 240 are the two same-hand index controls. HT 86a has the divider after A-KA-RU, first and right pair on .2, isolated ten on .3 and second divider on .4. HT 120 has a divider after DA-QE-RA near shadow and a pair at .4. Sheets 62 and 206 supply other hands. HT 13 uses two dividers on .2 and the two tens in 27 on .4, single in 19 on .5 and first column of 56 on .3. HT 104 uses two .1 dividers, a pair in 29 at .4 and the first column of 45. The pair in 20 on .3 crosses the fracture and the lower mark was unsuitable. The faint ten of 11 on HT 123b.1 was also excluded. These substitutions limit the comparison. See profile_extract.py for native coordinates, extra_samples.json, profile.py and profile.json for every trial. P22 is documented in REVERSE.md.

## P26 · A different completion on both faces

Treat HT Zd 156 as two pairs, with common ratio inside the pairs. Use J = ½, 11 + u body units on HT 8 and a total of 15. For n effective terminal Js the constraints are E = (3 − n − 2u)/8 and F = E/2. On HT 123a, taking the tails E, EJ, A and E to close at 25 + H gives H = 3E + A − ½. Assume A and H positive and smaller than ½. In the direct-sum KI-RO account the proposed repeated X = 2A gives 4 + 2E + 4A ≥ 6. All of these assumptions are contestable.

- For u = 0 and n = 0, H exceeds ½. For n = 1, A ≥ ⅜ forces H ≥ ⅝.
- Only n = 2 survives. E = ⅛, F = 1/16, A ≥ 7/16. A bare six gives A = 7/16, X = ⅞ and H = 5/16.
- On the divider reading of HT 123b a positive sum of 20 and a gap of 1 + Z force Z = 1 − 2E − F − A − L₂. This lies strictly between ⅛ and ¼ when 0 < L₂ < K < F. At a bare six it exceeds 3/16. Of the 12 signs tested only D can occupy the interval, given B < E and a descending L series. Choosing L₂ = 1/48 gives D = 11/48.

The variant also survives the C045 order and collision tests for that alphabet with the L base free and H K included. X here denotes the group AA. Giving it the status of a separate sign forbidden to equal AA would disallow the proposal by definition. The full common progression on the plaster eliminates this solution. Allowing a further unit on HT 8 changes n to zero. Free X allows 11 single signs for n = 1 and four for n = 2. Taking away the J from EJ yields no one-sign exact solution in the tested double-A branch. Two fractional signs instead give 11 unordered fills at n = 2. These are available sums without a claim that all spellings occur. gap_pairs.py uses exact linear elimination. Its JSON records examples, not estimates of probabilities.

## P27 · Does another tablet set D or E?

The 435 indexed tablet records contain six D and 15 E tokens as exact sole tails immediately after an integer token. HT 125a.2 attests 1 D. PA-I-TO on HT 120.6 has 3 D in the same indexed hand as HT 123. One E follows 1 on HT 21, HT 33, HT 101 and KH 58. The spelling test licenses both types of fill. No independent balance in those examples decides between them. Four Ds on HT 115a.4 bound D below ¼ on a proper additive reading. HT 30 has 7 D without an independent closing total. HT 91 has an isolated X and separate As, with no secure additive X E carry to calibrate the sign.

Direct digital edition checks included GORILA I pp. 38–39, 57, 62–63, 144–145, 166–167, 188–189, 204–205, 214–215 and V pp. 316–321, 324. See attest.py and attest.json for the index, including gaps and multi-sign groups. The larger-A solution is a conditional alternative. Neither it nor the published 1 E restoration is a newly visible inscription.
