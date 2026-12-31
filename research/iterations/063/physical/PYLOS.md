# What the hooked box predicts in Pylos

31 December 2026 UTC. The [precommitted rule](COMPARISON_PLAN.md) took the outline of PH Wa 32.1 from the drawing. In photographs of 30 different Pylos tablets, the **three strict calls all predict SU correctly**, including two spellings and three scribes. This is a low-coverage result on a selected sample. It is useful for preferring a *graphic* comparison of the initial sign to Linear B SU over A, conditional on that drawing. A sound in Linear A still requires a continuity assumption. The alternative SU/ZE on an actual tablet warns against reconstructing a closing stroke.

## Correction to the first mask record

The [key commitment](MASK.md) incorrectly says the supplementary C062 intersection was empty. My private overlap test compared final digits of a display string. It missed **P18 = PY An 192 + fragment**, whose display name has a suffix. C062 predictions had been frozen before I opened the sign key. I checked the full sample by the numeric base field, series and museum inventory. There is one such overlap among the 30, one alternate label on that same object, and two wrong-face inspections. I keep the original calls unchanged. The overlap is removed in one calculation below. It has no strict call.

## Direct evidence and scoring

The [sealed calls](calls.tsv) at `d2a4c9e` preceded opening the position key. O denotes a different shape, U an unreadable position. The reader knew conventional shapes and summary counts, sometimes the likely class of the row, without seeing the syllable positions. This test was made harder by using actual tablets with varying relief. It was made easier by supplying line number and prefix length. The 216 positions are clustered by inscription, hand and wording. No probability of correctness on an unseen inscription is inferred.

|Prediction at a position counted from left|What the photograph shows|Check after opening|
|---|---|---|
|[PY Ed 411.1](https://liber.cnr.it/tablet/view/4928), P14, 2, R|Two short high bars, right join and separate low foot, clearer in the colour image|KU-**SU**-TO-RO-QA. The apparatus attributes line 1 to hand 41. It assigns the revised line 2 to hand 1.|
|[PY An 657.4](https://liber.cnr.it/tablet/view/4726), P16, 1, R|Left edge x≈63. Small high rectangular enclosure and an independent foot just above the rule|**SU**-WE-RO-WI-JO. Hand 1.|
|[PY Er 880.8](https://liber.cnr.it/tablet/view/4960), P30, 2, R|Under a vacant line. Upper box and distinct, upturned short foot|KU-**SU**-TO-RO-QA. Hand 24. The reported erasure concerns numerals.|
|[PY Ea 59.3](https://liber.cnr.it/tablet/view/4791), P10, 4, P|Apparent enclosure crossed by a fracture|U. SU at position 17 was unreadable.|
|PY An 657.4, P16, 10, P|Possible repeat with gap above|JO, in the second group, which the apparatus reports over erasure.|
|[PY An 192.6](https://liber.cnr.it/tablet/view/4705), P18, 3, P|Small upper return, base at a break|SU in DĀMOS. ZE in LiBER, see below.|
|[PY Ep 212.10](https://liber.cnr.it/tablet/view/4948), P20, 2 and 5, P|Two uncertain enclosures on bottom line, feet near edge|SU then O, respectively.|
|[PY Ea 481.2](https://liber.cnr.it/tablet/view/4809), P27, 9, P|Right mark near x400 separate from two high bars in this reproduction|SU.|

|Source or rule|Strict R positions matching SU|R plus possible P matching SU|Matched SU spellings, strict then broad|
|---|---:|---:|---:|
|Frozen DĀMOS key|3/3|6/9|2, 5|
|Exclude PY An 192|3/3|5/8|2, 4|
|Use the LiBER reading ZE on PY An 192|3/3|5/9|2, 4|

The exact alternate prediction **A** hits none of the nine. Among 10 DĀMOS SU positions, 3 were R, 3 P, 1 O and 3 U. Of 10 A positions, 7 were O and 3 U. Among the remaining 196 positions, 3 were P, 124 O and 69 U. Thus 3/10 SU positions were identified strictly, or 3/7 with unreadable positions excluded. With ZE and the wrong faces removed from scorable positions, 3/9 SU positions were identified, or 3/6 among readable positions. There are 6 readable A positions after the face correction.

* **Object dependence.** R or P occurs on seven tablets. On two of them a broad hit coexists with a broad false call. On one a false call coexists with an unreadable SU. Scoring any SU anywhere on the same tablet would give 7/7 despite position errors. The strict three hits come from different tablets. All are confirmed by both editions.
* **Copying and hand.** DĀMOS gives six SU spellings and ten A spellings at the tested positions. Among SU spellings, two strict hits involve the same five-sign sequence. Removing that sequence leaves the one initial SU on An 657.4. Removing uncertain document-level hand assignments leaves two strict matches from two hands in two spellings. Removing hand 1 and the potentially overlapping 1/41 leaves the match by hand 24. LiBER's line attribution on Ed 411 brings the strict evidence to three identified hands. Distinct hands do not turn a repeated formula into two different words. Of the first three signs of PH Wa 32 only the initial one was tested here.
* **Misses.** At [PY Jn 881.2](https://liber.cnr.it/tablet/view/5075), O-PI-SU-KO, sign three was counted as other. On review a crack through the staff and foot makes the small high strokes easy to detach from it. A reclassification after reading the key earns no credit. Three U positions are PY En 659.3, Ea 59.3 and Eo 444.2. Two contain RA-SU-RO and are directly related. The LiBER apparatus for [Eo 444](https://liber.cnr.it/tablet/view/4946) compares [En 659.1–6](https://liber.cnr.it/tablet/view/4934). A known parallel cannot repair invisible strokes in a masked observation.

## Full registration review

[identification.tsv](identification.tsv) maps each P ID to an object, face, line, museum inventory, DĀMOS number, LiBER number, isolated test labels and photograph digests in viewing order. The canonical tablet suffixes are reduced to base numbers after reconciling joins. All 30 agree by site, series, tablet number and at least one inventory number. I compared the selected prefixes to LiBER after scoring. One reading differs. The LiBER apparatus to PY An 192.6 reports microscopy. The apparent little vertical stroke at the right end of the two upper horizontals is a sliver displaced by a pebble. This directly tests **whether the upper bars join**, a feature hidden in weak lighting. For comparison the [Diccionario micénico index](https://www.cervantesvirtual.com/bib/portal/diccionariomicenico/contenido/ko.html) lists both qualified readings. Prefer the microscopic report on that position, subject to a new material examination.

The original mask provided line number without side. P07 [PY An 261](https://liber.cnr.it/tablet/view/4710) and P12 [PY An 39](https://liber.cnr.it/tablet/view/4700) have matched reverse prefixes, but my windows were recto. Treat those twelve positions as unreadable. Eight U were already recorded on P07. P12 loses four O. P22 also repeats a line number on the reverse, but the reverse trace fails the selection and the recto is correctly registered. The remaining identified rows show no change to the three strict matches. Counts on broken portions remain open to disagreement. A reader can check every window against the first image on the linked object page.

## Reproduction and credit

Run `python3 -B pylos.py` here. Give the [DĀMOS file](MASK.md) as the sole additional argument to validate selection, key hash, face, spelling, hand, source inventory and position labels. The offline score uses the compact attribution and evaluation columns. It checks 32 distinct photograph digests. It cannot reobserve the material or validate an artist's reconstruction automatically.

[LiBER](https://liber.cnr.it/) is M. Del Freo, F. Di Filippo and F. Rougemont, *Linear B Electronic Resources*, CNR Edizioni, 2024. Accessed 31 December 2026. Resolve any LiBER ID via `https://liber.cnr.it/tablet/view/ID`. The standard Pylos images, photographs by Emile Seraphis, are credited to the Hellenic Ministry of Culture (HOCRED) and The Palace of Nestor Excavations, Department of Classics, University of Cincinnati. The second photographs on P14 and P25 are also credited to the Pylos Digital Tablets Project. DĀMOS text and metadata derivatives retain attribution to F. Aurora, University of Oslo, and [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Use `https://damos.hf.uio.no/ID` for the catalogue links. The editions can share underlying observations. No photographic material is included.
