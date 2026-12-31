# Can the mark on HT Wc 3001 replace a whole unit?

**Verdict.** Replacement is the economical interpretation *if* a numeral written on a stamp specifies its value, and the same convention is extended to a face fraction at Phaistos. A coherent alternative supports addition at Haghia Triada. The newly tested physical and archaeological checks fail to choose. The two Haghia Triada objects are separated by excavation group. Treating them as two parts of a single closed account has no independent support here.

## A meaningful conditional test

Let an ordinary impression count one and a marked impression count either m (replacement) or 1 + m (addition). At HT Wc 3001 and 3002 the seal, face group and count of three recur. Only the first has J on a stamp. AB 09 versus AB 28 makes the conventional reading PA-SE-JA uncertain. For 0 < J < 1, 3001 gives 2 + J or 3 + J. At J = ½ this is 2½ or 3½ against 3 on 3002. No observed total accompanies either.

An additional published hypothesis makes PH Wc 41 informative. [Montecchi 2019](https://iris.cnr.it/handle/20.500.14243/362416), pp. 228–230, reads the two HT examples 3001 and 3019 as involving one incomplete unit each. At Phaistos she suggests a scribe omitted the duplicate J on one impression. The actual PH inscription gives wine 1 J, with **two impressions and no observed rim J**. [Perna, Zakro study](https://www.academia.edu/2077118/The_Roundel_in_Linear_A_from_Zakro_Wc_2_HM_84_), pp. 36–37, corrects the earlier single-impression report. The table uses his count. The GO row uses [Younger in Watrous et al. 2015](https://www.researchgate.net/publication/281443284_Excavations_at_Gournia_2010-2012), pp. 446–448, fig. 33 and n. 117. The face also carries horizontal strokes read as possible 20.

|If the face is the same-unit total|Face|Replacement|Addition|Ignore marks|
|---|---:|---:|---:|---:|
|PH Wc 41, face J adjusts one stamp without a second written J|1 + J|1 + J|2 + J|2|
|GO Wc 3, two vertical face strokes mean 2 and each countermark means 1|2|2|4|2|

With one face adjustment and a proper fraction, replacement predicts a stamp count of the ceiling of the face quantity. Addition predicts its floor. The correction from one stamp to two reverses the outcome at Phaistos. This is independent of J's precise value. Even allowing an unknown common positive scale factor between model quantities and face totals cannot reconcile uniform addition in both rows. It requires (1 + J)/(2 + J) at PH, strictly greater than ½, and ½ at GO. Replacement needs 1 at each.

**Why that does not settle 3001.** The 1 on each GO stamp might be a check, and the 2 could count packages separately from a possible 20. Different units or contexts need not share scale or convention. PH is earlier, and the adjustment on a particular stamp is inferred. A concrete rival takes PH to record two rations each of 1 + J (Perna's reading, 3 units in total if J = ½), GO to confirm two packages by ticks, and *actual fractional* rim marks to add at HT. It fits those observations without a missing inscription. The tests reject a particular uniform operator under strong assumptions. The fraction operation at HT remains unidentified. A total 3½ paired with three impressions and an actual rim J in the same identified units would reverse the preference. No such witness is claimed here.

## Can the size of the clay independently recover which was larger?

[Perna, Haghia Triada 1994](https://www.academia.edu/2115721/The_Roundels_of_Haghia_Triada_Kadmos_33_1994), pp. 113–128 and 140, supplies dimensions and counts for the 13 objects assigned to Levi 31 (CMS II,6.142, cf. Montecchi p. 228). Among the pair, 3001 measures 2.00 × 2.20 × 0.80 cm and 3002 measures 1.90 × 1.80 × 1.00 cm. Does a larger clay blank imply a larger transaction? Calibrate on the other unmarked, inscribed examples with comparatively stable counts, suffixes 3, 5, 7, 8, 9, 10, 11. Exclude 4 for its possible A713, 6 and 12 for damage and 23 because it lacks a face inscription. Products of dimensions are proxies. No actual clay volume was measured.

|Proxy|3001 / 3002|Ordered correctly / 16 unequal-count comparisons|Ties|As good or better among 210 count reassignments|
|---|---:|---:|---:|---:|
|Face dimensions multiplied|1.287|12|0|24|
|All three multiplied|1.029|8|0|118|
|Thickness|0.800|3|6|176|

The strongest direct failure is 3007 against 3008. Both have WA-DI-NI, Perna's hand 109, and the same seal. Four impressions occupy a **smaller** blank in every dimension (2.30 × 2.30 × 0.70) than three (3.00 × 3.20 × 0.90). The latter carries extra reverse text, a plausible confound. Adding 6 and 12 at two stamps each drops the face score to 14/26. The script varies the two counts independently through 2 or 3 and includes/excludes 23. Its permutation score is agreements minus disagreements, preserving the seven observed counts including repeats. Pair comparisons reuse objects, group exchangeability is uncertain and three proxies were explored. Even a size dependence on the number of stamps needed would not imply sensitivity to the value of a mark on one of three. Geometry offers no secure verdict.

## Check the excavation group before adding quantities

Montecchi pp. 35–36, 71–73 identifies 3002, 3005, 3007, 3009 and 3010 with the Villa rooms 4–49–12 finds, alongside HT 1–5. Another tablet cannot be assigned securely. She groups 3001, 3004 and 3008 among twelve from Portico 11 or the area of 57a. Their individual assignments are conjectural. The year of excavation does not date a transaction. HT 93a, with the damaged possible PA-SE-JA and 20 examined in campaign 048, comes from Casa del Lebete room 7.

Three face groups cross the two Villa sets, pairing 3002/3001, 3005/3004 and 3007/3008. This pattern is compatible with recurring labels across deposits. No exact conventional obverse label of those five room-group roundels appears in the digital HT 1–5. A tempting numerical coincidence fails a closed-account check. The five stamp counts 3, 2, 4, 4, 4 sum to 17. HT 2 opens with oil entries of 20, 17 and 3 under different signs. Of the 31 nonempty subsets, just one gives 17 (all five) and one gives 3 (3002). They overlap and none gives 20. One cannot cover separate 17 and 3 entries from those five alone at one unit per stamp. No commodity equation, functional relation among the three oil entries, or completeness of the assemblage has been established.

## Reproduction and exposure

Run `python3 check.py /path/to/discovery_snapshot.json > new.json` with Python 3.9 or later. The inherited project locates that file at `Linear_A_Research_Current/corpus/discovery_snapshot.json`. Without the snapshot, omit the argument for all tests except token verification and exact matching. Counts and dimensions are in the script. JSON uses suffixes, so 2 means HT Wc 3002. The matching step uses the snapshot's exact transliterations and checks its SHA-256. Editorial values for the fractions in the digital corpus do not enter the geometry or co-find tests.

This exploratory extension follows reading the 047 roundel dossier and 048 notes. PH and GO were known to the project. The extra contribution is testing Montecchi's specific omission hypothesis with a common-scale sensitivity, an empirical size calibration and restrictions from the reconstructed find groups. These cases are exposed, and the omissions and scales are model choices. Montecchi PDF SHA-256 was 9377d0dcca5742aa078aed6a0f5a3345d369eaecdd922a6f8858e2fc14ca5762. [GORILA II](https://lineara.xyz/papers/GORILA-Vol2.pdf) supplies the HT edition, with [GORILA I](https://lineara.xyz/papers/GORILA-Vol1.pdf) for the tablet texts.
