# Testing two proposed oppositions at Haghia Triada

## Corpus and question

The four signs are AB77 (KA), AB81 (KU), AB41 (SI) and AB02 (RO). The syllables serve as labels. The experiment uses the seal categories printed in Louis Godart and Jean-Pierre Olivier, *Recueil des inscriptions en linéaire A*, Études crétoises XXI, [II](https://www.torrossa.com/es/resources/an/5672958) (1979), pp. xxix–xxxvi. See also [V](https://www.torrossa.com/en/resources/an/4795297) (1985), pp. 76–77 and 87–99. “Die” below means an attributed seal type and implies no personal identification.

The independent transcription in `four.py` expands the ranges Wa 1032–1121, 1175–1266, 1322–1470, 1471–1622. Its 483 records include 16 without a Levi attribution (coded 0). `inventories.py` adds modern museum groupings. In these outputs, Aegean sign numbers should be imported as text to preserve 02. The face codes α and γ describe placement relative to the impression. A dash on cones means that the edition does not assign the same face distinction. See II, pp. xxii–xxvii, on classification and ordering. Inventory sequences are affected by modern sorting, including sorting by sign. Within each analytical subset of the 467 attributed objects, every prefix occurs with a single seal type.

| Scope | AB77 | AB81 | AB41 | AB02 |
|---|---:|---:|---:|---:|
| All four runs | 149 | 152 | 92 | 90 |
| With Levi attribution | 145 | 148 | 87 | 87 |
| Also remove Wa 1450–1451 | 143 | 148 | 87 | 87 |

The last row reproduces the Group I totals in [Weingarten 1987](https://doi.org/10.1515/kadmos-1987-0102), pp. 15–20, Tables E–H, nn. 17–20 ([text](https://www.academia.edu/28061569/SEAL_USE_AT_LM_IB_AYIA_TRIADA_A_MINOAN_ELITE_IN_ACTION_Part_I_ADMINISTRATIVE_CONSIDERATIONS)). Her n. 17 treats the two HM 472 objects as exceptions from AT45. Compare II, pp. xxxiv, l, liii and lv, on the ambiguous 44/45 listing. Their exclusion here is a sensitivity analysis. [MUSINT II](https://www.aegean-museum.it/musint2/en/crete/documents.inc.php), Cat. A 11, attributes Wa 1266 and 1470 to AT125. `contrasts.py` runs that change separately. Neither change alters the seven discriminating rows below.

The multiple inscriptions provide only one distinct link among these four signs. Wa 1014–1018, AT125, contain 41–77 together on one face. Wa 1027 and 1028, AT105, have them on opposite faces with reversed placements (II, pp. xxviii–xxix, 6, 9). With α then γ in II, the two read 77,41 and 41,77. This ordering is geometric. Weingarten p. 20 uses different face labels. [Palaima 1994](https://sites.utexas.edu/scripts/wp-content/uploads/sites/3428/2020/05/1994-TGP-SealUserandScriptUsers.pdf), pp. 314–316, 323–325, 327 nn. 35–37, 42, discusses the status of these marks and the uncertainty of hands. If marks on one object must come from different pairs, only the 77/41 + 81/02 partition is excluded. Even the two opposite-face examples alone give that constraint. Applying it to syllables within arbitrary words would change the question. For example, a different medium, roundel HT Wc 3015, has 77–81–03 (II, p. 75).

## Which seal rows actually distinguish the partitions?

The most direct test of the presence argument counts how many seals have exactly two of the four marks and these two constitute a proposed pair. With one, three or four marks present, the number of intact and broken pairs is identical for all partitions. The following lists refer to the four core signs only.

| Partition | Seals with first pair only | Seals with second pair only | Total |
|---|---|---|---:|
| 77/81 + 41/02 | 8, 19, 116 | none | 3 |
| 77/02 + 41/81 | 34, 65 | 63 | 3 |
| 77/41 + 81/02 | none | 123 | 1 |

`occupancy.py` counts labeled binary incidence matrices uniformly, conditioning on the number of signs per seal and the number of seals per sign. This tests arrangement given the margins. It discards differences in token frequencies, cannot test the origin of the margins, and requires the configurations within those margins to be exchangeable under the null. In the 24-seal data the degrees are eleven 1s, seven 2s, one 3 and five 4s. The column totals are 15, 14, 8, 11. Of 2,759,772,015 matrices, 63.82% score at least 3 for the published partition. A 41/02 pair never appearing alone occurs in 69.77%, and that condition plus at least three 77/81-only rows in 36.17%.

The eight Group I rows from Table E are AT19, 32, 34, 79, 95, 105, 116 and 125. Four have every sign, AT32 has three, AT19 and 116 have 77/81, AT34 has 77/02. Counting a broken pair each time exactly one member occurs gives 3, 5 and 7 across the three partitions above. Counting rows with any broken pair gives 2, 3 and 4. The comparison with seven in Weingarten n. 18 should therefore be checked against the author's counting convention. Column totals 8, 7, 5, 5 plus the row degrees permit only seven matrices. All seven favor the published partition over its compatible rival by at least one row and make 41/02 alone impossible.

## A stricter hypothesis about two independent dimensions

Weingarten p. 16 allows ratios to vary. Stronger models impose restrictions. In a model where a seal can have its own bias toward each of two binary dimensions, but these dimensions are independent within seal, the expected counts in each seal's 2 by 2 array obey a cross-product equality. The two possible pairings each admit two alignments of the second pair. They give three distinct equations, since one is shared. Indices refer to expected counts for one die.

| Code | First row | Second row | Equality | Compatible partitions |
|---|---|---|---|---|
| 0 | 77, 81 | 41, 02 | 77 × 02 = 81 × 41 | published |
| 1 | 77, 81 | 02, 41 | 77 × 41 = 81 × 02 | both |
| 2 | 77, 02 | 41, 81 | 77 × 81 = 02 × 41 | alternative |

`stress.py` computes a conditional deviance tail for each alignment, fixing both margins within each seal and summing independent hypergeometric log-likelihood-ratio deviances. `contrasts.joint` enumerates the support with a two-part convolution and includes ties. The statistical assumptions require independent observational units within and across seals. The figures below are exploratory diagnostics conditional on those assumptions. They are neither probabilities that particular readings are correct nor bounds valid for all dependence structures.

| Units | n | Code 0 | Code 1 | Code 2 |
|---|---:|---:|---:|---:|
| Attributed objects | 467 | .000599 | .01441 | .000000603 |
| AT79, 95, 105, 125 | 363 | .001326 | .02912 | .01554 |
| AT79, 95, 125 | 311 | .80184 | .01253 | .06668 |
| AT105 | 52 | .0000681 | .73504 | .03726 |
| Each prefix, die and sign, ceil(count/2) | 269 | .07340 | .24295 | .000640 |
| One per prefix, die and sign | 89 | .90161 | .80753 | .10913 |

AT105 has [27,8] and [3,14] under code 0. Its code 0 tail rises to .0161 with groups of two per prefix and sign, .0805 with groups of three. For a different stress test, select one existing object uniformly and independently per museum prefix. The 70 prefixes yield 32,256 distinct aggregate tables. Their probability-weighted median tails are .76490, .30272 and .03878. `prefix_choice.csv` records the extreme values as well. None of these recodings identifies ancient batches. Collapsing by sign can itself force agreement toward equal counts. These perturbations measure dependence on multiplicity.

Two further restrictions in `contrasts.py` are deliberately stronger than the published proposal. If each member of a dyad must have a recovered one-for-one partner under the same seal, at least 163 of 467 objects cannot match under the published partition. AT19 alone contributes 1 against 37. If each pair's internal proportions must be identical across seals, a conditional simulation with 100,000 draws challenges every partition. Exploratory leave-one-object-out log scores with symmetric smoothing are also printed. Prediction on the known seal inventory does not test transfer to a new site, period or archive.

## Can short-lived stamp residue reveal a mixed run?

[Finlayson, Bogacz, Mara and Panagiotopoulos 2021](https://doi.org/10.1016/j.jas.2021.105490), *Journal of Archaeological Science* 136, 105490, [available text](https://www.academia.edu/55549068/Searching_for_ancient_Aegean_administrators_Computational_experiments_on_identical_seal_impressions) and [second text rendering](https://www.academia.edu/82830622/Searching_for_ancient_Aegean_administrators_Computational_experiments_on_identical_seal_impressions). See Table 1 p. 4, §§3.2–3.5 pp. 7–9, Figs. 10–13 and §4 pp. 11–12. The source reports examination of casts and CMS photographs. The present comparison checks the published descriptions against corpus identifiers. It does not remeasure the three-dimensional surfaces.

Table 1 enumerates 22 objects across four seals (5, 6, 6, 5), although the methods text on p. 2 mentions 18. Six AT118 objects lack inscriptions. The separate sealing rings in Table 2 concern other media and do not supply the same test. `finlayson_objects.csv` lists the Table 1 objects plus one alternative identity for Fig. 13. Page numbers in columns g2_page and g5_page point to the printed corpus editions. Blank hand entries are unassigned. The open-end flag records only what the article flags, with Table 1 n. a noting a classification issue.

The [published table image](https://figures.academia-assets.com/88404647/table_001.jpg), linked from [Table 1](https://www.academia.edu/figures/50396016/table-1-montecchi-suggests-these-should-actually-be), confirms the discrepancy in the text renderings. All six of the items read as AB41 by GORILA II are labeled AB81. These are Wa 1189, 1226, 1228, 1241, 1243 and 1248. The two renderings are the same article, and should not count as independent editions. GORILA V corroborates the inventory concordances. MUSINT II Cat. A 11, 101, 70 groups these objects under AB41. Both sets of labels are retained. The table credits Godart and Olivier (1979), so its divergence requires checking against the originals and cast labels. No argument for changing readings was identified in the article text.

| Proposed physical link | Corpus check | What it can support |
|---|---|---|
| HMs 452/5 and 452/30, §3.3 p. 8 | AT95 cones Wa 1517 and 1226, II pp. 44, 24. AB81 and AB41. V pp. 97, 91 assigns hand 87 to the first, none to the second. | A pit in approximately the same position suggests short-lived debris. The /5 impression aligns poorly. Fig. 11 caption has 425.5 where text and table give 452/5. The top of the mark on Wa 1517 is poorly preserved. |
| HMs 441/6 and 441/18, §3.5 p. 8 | AT125 Wa 1037 and 1049, II pp. 10–11. Both AB02. | Another potential temporary residue link. Only /6 has the article's open-end flag. |
| HMs 434/1, §3.4 p. 8 | AT118 uninscribed group. | The pit lacks a matching partner. |

Of the four unambiguous, explicitly ranked, inscribed alignment pairs, the AT79 pair 455/10 and 455/15 crosses signs in II (41 and 81, hands 69 and 84 in V). The AT95 pairs 452/30 with 452/32 and 452/25 with RMP 71967 agree internally (41 and 41, 81 and 81). The latter pair has different hand assignments, 85 and 86. The AT125 pair 441/5 and 441/20 agrees (02 and 02). These are similarities of impression, weaker evidence of shared time than a transient defect. Similar movements can come from different people and the same person may produce different impressions. Hand numbers are provisional and can depend on the sign being classified.

The [Fig. 11 plot](https://figures.academia-assets.com/88404647/figure_010.jpg) explicitly labels 452/5 and 452/30, resolving the [caption](https://www.academia.edu/figures/50395955/figure-11-accumulated-matches-for-each-sealing-the-top-row) discrepancy in favor of the inventory numbers used in the text. It shows five of the six AT95 items in Table 1, omitting 454/11. The displayed superpositions are not photographs of the alleged residue. Table 3 gives aggregate thread counts without an object-level join.

The additional comparison in [Fig. 13](https://www.academia.edu/figures/50395974/figure-13-pairwise-matching-of-sealings-hms-and-these-two) is quarantined. Its second specimen is 441/13 in the caption and §3.5, but 443/13 in Table 1. The first would give Wa 1044, AB02, the other Wa 1189, AB41. Both are real inventory entries. `finlayson_links.csv` treats these as alternative readings of a single comparison. Its same-sign counts are descriptive baselines for all unordered pairs among the four single signs on the given die and GORILA form. Pair selection was purposive, observations overlap, and these counts provide no significance test.

**Conditional conclusion.** With the corpus readings, the 452/5 and 452/30 link challenges a constant sign throughout one debris-bearing stamping interval. The inference depends on common residue rather than recurrent damage, correct inventory identities, and distinct signs. Even a proven interval can span transactions, and stamping need not divide into the same groups as inscription. A deterministic rule within a transaction therefore remains possible. Reinspect both faces of these originals, compare the position, depth and shape of the pit across the entire AT95 series while blinded to inscription, and seek independent same-cord or clay joins. Fix the physical grouping criteria before exposing the signs. The AT125 pair and isolated AT118 pit provide useful comparison cases.

## Reproduction

Run the following in this directory using Python with NumPy, SciPy and pandas. The runs require no online services. Generated CSVs include the full inventory and finite distributions. The logs preserve additional exploratory comparisons.

```sh
export OPENBLAS_NUM_THREADS=1
python four.py > four.log
python inventories.py > inventories.log
python occupancy.py > occupancy.log
python contrasts.py > contrasts.log
python stress.py > stress.log
python links.py > links.log
```

No one of these tests fixes the meanings of the four marks. The same observed frequency distribution can result from a clerk choosing a mark for an operation associated with a seal, or from categories of business addressed to different sealing authorities. Reversing the ordering of the two levels, or exchanging the roles of rows and columns in a factorization, changes no fit. An independently recognized participant, action or temporal stage is needed to give those distinctions names.
