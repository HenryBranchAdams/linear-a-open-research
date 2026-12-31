# What links a flock to its wool account?

31 December 2026. The independent custodian used revealed Greek keys after
preparing the blind sample. These are retrospective checks, distinct from
the [analyst's test](../METHOD.md). The one subsequent register test has its
own [design](TRANSFER.md) and [score](BREEDING.md). Offline replay from the
repository root uses `python3 -B research/iterations/062/flocks/review.py`.
Append a path to the [pinned DĀMOS v2 JSON](PROTOCOL.md) for a second replay
from raw records, including the unreleased text offsets. No answer file is
needed from outside Git. See [findings.json](findings.json) for the full
candidate and exclusion ledger, [wool.py](wool.py) for assumptions and
[wool/results.json](wool/results.json) for Z3 projections and deletion witnesses.
The data transformations follow [the attribution and licence](PROTOCOL.md).

## The harder test of a status

The lexical key has **o** conventionally abbreviating o-pe-ro, shortfall
([Dv 5075](https://www.paitoproject.it/en/dv-5075-3/)), **pa** marking old
animals ([Dd 1429](https://www.paitoproject.it/en/dd-1429-3/)) and **pe**
marking yearlings ([Halstead, p. 68](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B804727D2346B8E86DBEC65FB4447BF5/S0068673500001620a.pdf/mycenaean_palatial_economy_making_the_most_of_the_gaps_in_the_evidence1.pdf#page=12)).
Distinct Greek functions occupy similar places. On
[De 1084](https://www.paitoproject.it/en/de-1084-2/), ko-ti at pa-i-to,
associated with a-ka-i-jo, has 34 males, 4 females and o 2. The 40 includes a
shortfall of two. Dd 1429 reaches 100 from 54 males, 43 females and pa 3.
The three old animals belong to the count too. Counting toward a target
does not say whether an actual animal is there.

The [custodian challenge](CHALLENGE.md) was hashed before aggregate scoring,
with individual outcomes already exposed. [challenge.py](challenge.py) tests
all terms qualifying before a counted item. Of ten word-item candidates
in development only o crosses from 34 census objects with OVIS:m to paired
LANA on two Dk objects. Admitting edge damage and uncertain readings raises
the counts to 15 candidates, 41 objects and five counterparts. Allowing a
word immediately before the first wool registration makes no difference.
No candidate transfers to Ak. **The agreed replication fails.** There is
no qualifying paired Dk registration in test, even with the broader screen.
The strict contiguous three-amount equation works on Dk 920 (60, 8, 7) and
fails on Dk 945 (110, 8, 19). Neither difference, single share nor either
cross-object pair of wool amounts matches. Swapping just the first wool
amount preserves the one hit because both are 8. The wider branch adds
Dk 671 (120, 28, 1), also inexact.

[Halstead 1999, nn. 27, 31](https://doi.org/10.1017/S0068245400000551)
points out both the tendency of *unmarked* Db totals to be round and the
different frequencies of round labelled amounts. His edition and judgment
of completeness differ. He gives 23/61, 4/54 and 11/49 multiples of ten
in the three classes below. Our secondary screen counts clear contiguous
word, animal and integer triples. Each contributing document has one
qualifying count per reported type. The wider branch includes flagged
edge damage and doubt, excluding erasures, insertions and restorations.

| Multiples of ten | o | pa | pe |
|---|---:|---:|---:|
| Development | 10/35 | 1/31 | 5/23 |
| Test | 6/15 | 1/16 | 5/14 |
| Wider development | 14/42 | 2/38 | 5/29 |
| Wider test | 10/20 | 1/18 | 5/18 |

Maximizing that proportion picks o each time. Reclassifying a single
round test o amount as nonround would let pe win the narrow comparison.
A majority of clear o counts on both splits are not divisible by ten.
This feature alone is a weak classifier.

## The second word and the correction

[linkage.py](linkage.py) applies the [exposed linkage rule](LINKS.md) to
all 401 census and 91 Dk documents. Of 11 pre-slash word matches, six are
unflagged and five of those also have a second shared word. Three have
all required livestock numbers clear in DĀMOS. The census forecasts count
every category, exclude o, or use only unmodified males. The last column
counts other Dk records with that same gross forecast, among 24 others
with clear counts. This is a descriptive control with recurrent sizes.

| Census → wool | Shared words | All | Exclude o | Plain males | Dk | Others |
|---|---|---:|---:|---:|---:|---:|
| [Dc 5228](https://liber.cnr.it/tablet/view/3161) → [Dk 1071](https://liber.cnr.it/tablet/view/3322) | wo-wo, ku-ta-to | 50 | 50 | 46 | 50 | 1 |
| [De 1112](https://liber.cnr.it/tablet/view/3219) → [Dk 1067](https://liber.cnr.it/tablet/view/3318) | a-ko-mo-ni-jo, ku-ta-to | 100 | 80 | 57 | 100 | 13 |
| [Df 1121](https://liber.cnr.it/tablet/view/3259) → [Dk 1076](https://liber.cnr.it/tablet/view/3327) | ti-mi-za, da-mi-ni-jo | 200 | 200 | 143 | 200 | 1 |

* **Dc 5228** records 46 plus pa 4. LiBER .B gives pa over an uncertain
  erased o. Above the tens in .A a further ten might have been obliterated.
  On Dk 1071 .A, 50 appears over possible 100. Its .B o is doubtful.
  [Killen 1964, n. 53](https://doi.org/10.1017/S0068245400006031)
  discusses a deficit of four under an older reading. The final pa
  prevents using that scenario as a clean transfer of o. The two tablets
  do not independently date one another's revisions.
* **De 1112** supplies 57 males, 23 females and o 20. This alone separates
  gross from excluding o, on the commonest target and a nonunique linkage.
  [De 1472](https://liber.cnr.it/tablet/view/3246) has the same two words
  and o 20, with broken principal quantities. Dk 1067 includes ki ne, with
  ki inserted, and may have erased o LANA with no secure second quantity.
  The equality cannot establish identical animals or a uniform wool rate.
* **Df 1121** records 143 males, 36 females and pe 21. LiBER .B has pe over a
  probable erased o. The second shared term changes position. It is on the
  upper line of the census while the slash leads to ku-ta-to. On the wool
  record the slash leads instead to da-mi-ni-jo. Requiring identical words
  after both slashes would lose this successful comparison.

The fifth two-word link,
[Dd 1468](https://liber.cnr.it/tablet/view/3202) → Dk 1064, lacks secure
last amounts. Allowing damaged anchors adds
[Dc 1122](https://liber.cnr.it/tablet/view/3140) →
[Dk 8209](https://liber.cnr.it/tablet/view/3372). The latter's 30[ cannot
score the 30 versus 50 choice. With the second word requirement removed,
ka-mi-ni-to gives [300](https://liber.cnr.it/tablet/view/3230) against
[50](https://liber.cnr.it/tablet/view/3324) at different localities.
The damaged za-ra-ro case gives 100 in both places despite conflicting
locations, as discussed on [Dd 1429](https://www.paitoproject.it/en/dd-1429-3/).
These alternatives argue against promoting the pre-slash word alone to a
unique personal identifier.

## A wider arithmetic comparison, chosen after exposure

[bridge.py](bridge.py) removes the adjacency requirement and follows the
three recorded commodities across the front. Require one clean OVIS:m N,
one LANA A and one o LANA B, clean M subunits when present and no other
item sign. This permits intervening breaks and headers. Dk 1071 passes
DĀMOS but has a qualified o in LiBER. All nine qualifying records occur
in development. Let A and B include M at one third of a LANA, following
[Palaima, p. 328 n. 85](https://sites.utexas.edu/scripts/wp-content/uploads/sites/3428/2020/08/TGP-1988-TheDevelopmentOfTheMycenaeanWritingSystem-03.pdf#page=61).
The test takes four heads per LANA from earlier scholarship and checks
whether the unweighted amounts also recover it.

| KN Dk | N | A | B | N/4 − A − B |
|---|---:|---:|---:|---:|
| [920](https://liber.cnr.it/tablet/view/3306) | 60 | 8 | 7 | 0 |
| [945](https://liber.cnr.it/tablet/view/3310) | 110 | 8 | 19 | 1/2 |
| [1065](https://liber.cnr.it/tablet/view/3316) | 100 | 11 M1 | 13 M2 | 0 |
| [1068](https://liber.cnr.it/tablet/view/3319) | 114 | 26 | 2 | 1/2 |
| [1070](https://liber.cnr.it/tablet/view/3321) | 100 | 7 | 18 | 0 |
| [1071](https://liber.cnr.it/tablet/view/3322) | 50 | 6 | 6 M1 | 1/6 |
| [1072](https://liber.cnr.it/tablet/view/3323) | 100 | 13 M1 | 11 M2 | 0 |
| [1074](https://liber.cnr.it/tablet/view/3325) | 100 | 19 | 6 | 0 |
| [1076](https://liber.cnr.it/tablet/view/3327) | 200 | 33 | 17 | 0 |

For N = p A + q B, every pair of the six M-free rows is noncollinear in
A and B. Enumerating all 15 intersections gives the unique best coefficients
p = q = 4 on four of six. Independently, 920 and 1070 alone force this
projection in Z3. With M restored, six of nine are exact. Either single
share and either difference give zero exact. Replacing B by another
object's B gives 0/72 exact ordered pairs. Replacing both A and B by
another object's two values gives 12/72. These figures have no random
sampling interpretation. A and B are arithmetically interchangeable.

For four heads per whole, write h for a positive proper M in wholes.
Dk 1065 and 1072 each give 3h = 1 exactly while Dk 1071 gives h = 1/2.
Allowing a half-M discrepancy widens the first condition to
2/7 ≤ h ≤ 2/5 and the latter to h ≥ 1/3. The resulting interval
[1/3, 2/5] includes a single reciprocal integer 1/3. Removing 1071 leaves
[2/7, 2/5]. A half-M margin still cannot cover 945 or 1068 at any proper h.
A half of the smallest **written** denomination per account, with exact
ties downwards, covers all nine at h = 1/3. This extra rule was chosen
after observing the exceptions. The apparatus on 945 describes the ten
after 100 as a possible afterthought. For 1068 use 114, avoiding an older
112 that would remove a residual. See [Killen 1964, nn. 18–22 and 49](https://doi.org/10.1017/S0068245400006031).
[Dk 931](https://liber.cnr.it/tablet/view/3308) with 100 and a single 28
also resists a universal exact yield reading.

**A missing cue.** The only otherwise matching pair with the second o absent,
[Dk 1064](https://liber.cnr.it/tablet/view/3315), records 100 and two
LANA quantities, 7 M1 and 17 M2. Given the four-rate and the other
figures the second whole amount is forced to 17. The photograph shows
an interval before the second LANA, where comparable 1065 and 1072 have o.
This is a retrospective numerical control. It cannot tell whether a
status was omitted, a sum was understood or the shares represented two
different dispositions.

**Connected reading.** For ti-mi-za, the recorder associated da-mi-ni-jo
with a flock of 200 and accounted for 50 wool units. The recorded shares
were 33 and o 17. On the conventional interpretation the palace expected
50, had 33 accounted for and still lacked 17. The aligned register
predicts the size including 21 yearlings. The lexical identification of o
supports the outstanding share. Exchanging the claimed 33 received and
17 missing remains a full numerical solution. Even with that lexical key
we do not observe a particular person making a delivery.

The links point to public [LiBER](https://liber.cnr.it/) records. The
inspected photographs for the three scored pairings, De 1472, and Dk 945,
1064, 1065, 1072 and 1074 are halftone reproductions. Surface disturbance
is visible on Dc 5228 and the lower Df 1121 line, but no original erased
sign is claimed independently of the apparatus. Records and scans index
the same objects. Image rights remain with the credited collections and
the Hellenic Ministry of Culture. No image is redistributed.
