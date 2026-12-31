# Which signs can be recovered when the chart is hidden?

The important distinction is between discovering a sequence of shapes, recovering conventional labels from selected comparisons, and independently establishing what people said. The tests below reach the first two levels conditionally. None supplies a dictionary entry.

## The three-form test

The starting comparisons are from [Petrakis, note 279 and following](https://gredos.usal.es/bitstream/handle/10366/133950/Writing_the_wanax_Spelling_peculiarities.pdf?isAllowed=y&sequence=1#page=61). All were selected in the literature for apparent overlap. In the solver every B sign denotes an initially unknown A sign. Different variables must denote different signs. Each word must match a complete indexed sign group in order. This is a one-to-one spelling hypothesis for a small vocabulary, with no assumption about the language family.

Without using the PA-I-TO candidate or either tablet carrying it, these three B strings force a single assignment among 443 indexed A types. The repeated letters in the middle column are placeholders, not guessed sounds.

| Candidate | Pattern | A signs recovered | Where |
|---|---|---|---|
| SE-TO-I-JA | a b c d | 09 05 28 57 | PR Za 1 |
| DA-I-PI-TA | e c f g | 01 28 39 59 | ZA 8 and ZA 10a |
| I-TA-JA | c g d | 28 59 57 | HT 28a |

PA-I-TO would therefore require a new sign followed by 28 and 05. Restoring the two objects gives just one compatible type, 03 28 05. Both objects have impaired signs, the last sign at HT 97a and the last two at HT 120. Prassa is worn. Requiring both complete physical attestations without restoration removes this test. The seven labels are recoveries of conventional values under the proposed correspondences. Their exact sounds are untested.

Adding the other two Cretan candidates to all four targets leaves two maps which agree on eight of twelve signs. Requiring only five of the six, without saying which five, leaves no universally forced sign. This is a disjunction of models, not the claim that every individual deletion loses everything. Z3 independently reproduced the three, four and six target counts from shapes.tsv, without opening the chart. See chart_*.smt2, ../names/model/README.md and check.py.

## Reversing the search

Now release the B words themselves. The exact a b c d / e c f g / c g d pattern occurs once in A, nine times in the Knossos sample and thirteen times at Pylos. Requiring an h c b extension leaves one A quartet, **two** Knossos quartets and six Pylos quartets. The complete competing Knossos fit is DE-U-KE-RO / A-KE-E-TO / KE-TO-RO / KA-KE-U. It forces a wholly different chart from the very same A strings. The historical first and fourth B words have respectively 12 and 36 distinct indexed Knossos record IDs. Each rival has just one in this filter. Frequency is additional information that can favor a reading, not an independent decipherment. The 46-item place comparison set has no such complete triad. See topology.py, topology.json and the per-record references in ../verify/index.json.

Then release the precise sign positions. Keep only four lengths 3, 3, 4, 4, no within-word repeats, eight distinct signs and occurrence counts 4, 2, 2, 2, 1, 1, 1, 1. Enumerate sets by their common sign and the other shared signs. Canonicalize over both word orders at each length, retain every possible mapping including symmetries, and match patterns between archives. Each count below is a paired set with a specific alignment. Many share signs, words, or even maps. None is an independent trial.

| Constraint | Knossos | Pylos |
|---|---:|---:|
| Any common pattern of these multiplicities | 151,374 | 236,817 |
| Also a corresponding triple attested on multiple records in both | 9,637 | 14,349 |
| Also some B quadruple on multiple records | 3,086 | 6,729 |
| Of the original set, all eight labels agree with the conventional chart | 1 | 0 |

The sole perfect chart fit is the historical quartet. Among the three other eligible A types made wholly from its eight signs there are no further exact Knossos predictions that succeed. Other arbitrary alignments sometimes get such hits. The chart was used in assembling the restricted B alphabet and the historical quartet inspired the test. The counts are neither a significance level nor evidence that an arbitrary shape recurrence proves a word. Files relax.py and loose.json contain histograms by chart agreement and number of additional hits. Examples include scores of seven or eight, and alignments passing both frequency checks with an extra hit. The full count was reproduced by a second run storing all pairings before summarizing.

## A way around the disputed nodule

Remove HT 97, HT 120, PR Za 1, PH Wa 32, PH Zb 4 and HT 117 entirely. This discards the problematic PA-I-TO examples, both obvious place-name comparisons and prospective checks. Derive a different pattern from DA-I-PI-TA and I-TA-JA and the proposed ending of the longer SU-KI-RI form on [a jar](https://mnamon.sns.it/index.php?id=19&lang=en&page=Esempi). The letter variables restart here.

- Find all four-sign a b c d and three-sign b d e words, with five distinct signs. Nine pairs remain among 428 types.
- Ask for any group at least five signs long with final b e. Allow any intervening signs between its first three and its last two. Only one triple of words survives. Requiring three fresh signs f g h at the start of the long group leaves it unchanged. Blocking the assignment in Z3 makes a second solution impossible.
- The result is ZA 8 and ZA 10a (01 28 39 59), HT 28a (28 59 57), and HT Zb 158b (58 67 53 04 28 57). The same solution recurs in the archived alternate mixed and SigLA-derived word layers, with 516 and 408 retained types respectively. Those are recodings of the same objects. Their segmentation and gap filters differ. No new observation is added.

The only structural link to the jar is its last two signs. The proposed B stem SU-KI-RI gives names to its first three positions by assumption. The solver did not deduce their sounds from the jar. At this point, the proposed short form f g h d predicts **58 67 53 59**. Reopening PH Wa 32 agrees under the RI reading and disagrees under the [SigLA RA reading](https://lineara.eu/documents/PH-Wa-32/). The [jar](https://lineara.eu/documents/HT-Zb-158b/) offers a spelling parallel for RI, but an actual difference of vowel is possible. The alternate inventories record RA and do not confirm this short spelling.

The previously selected KI-DA-RO query g a followed by a fresh sign retrieves only 67 01 02 in the main data, on HT 117a. Remove the fresh-sign condition and HT 40's 67 01 59 (KI-DA-TA) also works. The secondary index also lists KI-DA-RO at HT 47a, so the occurrence itself is not wholly held out there. The Prassa form follows if we request two fresh signs and b e. Reading the bridge sign 04 after b e retrieves PH Zb 4 in the main data. Inferring TE would require the disputed I-JA-TE equation or the existing chart. These are selected literature checks. Neither a derivational ending nor a place of origin has been established.

**Why one solution is still a weak result.** Of 20 ordered pairs of distinct suffix signs drawn from a through e, five each select a unique triple with the fixed b d e pattern. Releasing the two shared positions as well gives 240 templates. Of these 190 have no match, 39 have one, seven have two, three have three, and one has four. Demanding both the predicted short form and the KI-DA-? pattern in the full corpus leaves two fits, one using I-TA-JA and the other PI-TA-JA on HT 6a. They reuse the jar and the first four-sign group. This is an A-only flexibility check. It does not establish PI-TA-JA as an alternative B name.

The exact scripts are minimal.py and jar.py. In minimal.txt the numbers near 67,000 are Unicode scalar values. glyphs in solution gives the corresponding standard sign numbers. jar.py measures a related series of relaxations starting from four exact proposed correspondences. The archived alternate input and hash are specified in ../names/model/README.md and alternate.txt. The source and selection of all names predate the test. Repeating a printed comparison in different code cannot count as independent confirmation.
