# The complement test · HT 34 and KI-RO

**Result.** Only one indexed record has *521, PA₃, KI-RO in order with
those three sign groups contiguous after suppressing numbers and marks.
Only HT 34 also matches the looser three alternating sign and integer pairs
ending in KI-RO. Its final reading allows an exact local partition. There
is no unambiguous revision conserving that partition at both stages, and
extending it to mere numerical adjacency fails elsewhere.

## One line whose interpretation changes with the erasures

I inspected [GORILA I, pp. 64–65](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=100),
photograph, drawing, running copy, apparatus and table, and
[V, p. 72](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=125).
In line 6 all three groups occur together. The table places KI-RO left of
the quantity column while the running text puts it after PA₃'s number.
That arrangement alone cannot identify a gross. The old PA₃ reading in
the apparatus shows six tens and five erased units arranged three over
two. The new reading has seven tens. After KI-RO the three tens are
accompanied by a group of seven units in tiers of four and three. The
copy brackets the seven as erased. The apparatus also allows 37 with the
units cut into somewhat drier clay. The reproduction cannot establish a
sequence of actions across these two edited groups. No V correction to
line 6 was found. See [C021 review](../../../history/022-031/history/Linear_A_Iteration_21/notes/HT34_PRIMARY_SUPPLEMENT.md)
for the earlier Facchetti comparison, and
[Montecchi 2019, pp. 186–187](https://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=197).
The earlier C021 material came to notice after the supplementary design.
This is one object, already interpreted in print.

| *521 | PA₃ | KI-RO | First less second and third |
|---:|---:|---:|---:|
| 100 | 65 | 30 | +5 |
| 100 | 65 | 37 | −2 |
| 100 | 70 | 30 | 0 |
| 100 | 70 | 37 | −7 |

**Conditional reading.** *521 100, PA₃ 70, KI-RO 30. Of 100 recorded
under *521, 70 were entered under PA₃, leaving 30 in the KI-RO category.
The person recording it could have been counting how much of a levy had
come in or how much of an allowance had gone out. An unrelated third
registration is compatible with either reading of the seven. A surviving
37 would break the simple balance under the 70 reading.

If PA₃ changed 65 → 70 while KI-RO changed 37 → 30, no constant gross
with common units can describe both stages. A fixed old gross of 100 and
65 would need 35, a count absent from those two published alternatives.
An unequal conversion fits exactly with weights 35/32 on PA₃ and 25/32
on KI-RO. The two equations solve for two new rates. There is no external
calibration. If the changes instead ran 65 → 70 and 30 → 37, both amounts
increase and even positive unequal weights cannot preserve any fixed gross.
Neither simultaneous change is an observed chronology. A second intact
instance or inspection establishing which marks remain active has higher
value than further fitting this equality.

## Projection to the remaining tokens

The reader has 16 exact KI-RO token shapes after removing attached gap
markers. Three contain such a marker (HT 55a, HT 93b, HT 123a.5). The
screen checks direct amounts and keeps the two preceding indexed amount
positions regardless of their interpretation. [GORILA I](https://lineara.xyz/papers/GORILA-Vol1.pdf)
printed page numbers are supplied for the comparisons. See also
[the HT 123b review](../../049/analysis/REVERSE.md).

| Record | What precedes or follows KI-RO | Complement result |
|---|---|---|
| HT 1 p. 3 | QE-RA₂-U · KI-RO 197 | No earlier amount |
| HT 15 p. 31 | 684, 570, then *188 · KI-RO 400 | 684 − 570 = 114. Adjacency alone fails. The extra sign and changed labels preclude strict transfer. |
| HT 30 p. 57, 37 p. 71, 55a p. 107 | Further signs before the next number | List or field boundary, unscored |
| HT 88 p. 139, 94b p. 153, 117a p. 197 | KI-RO before a list, then KU-RO | A sum of listed amounts addresses a different construction. HT 94b and 117a share the hand-9 attribution. |
| HT 93b p. 149 | Broken terminal group | No indexed following amount |
| HT 123a pp. 210–211, four rows | OLIV then *308 then KI-RO | 31 − (8 + E) > 22, 31 + J − (8 + V) > 22, 16 − (4 + t) > 11 for t < 1, 15 − (4 + E) > 10. All KI-RO rows are below four on the tested readings. |
| HT 123a closing | 93 J and [2]5 H before 6[ | Difference exceeds 67, incompatible through 7. The restored tens, common unit and upper bound at the break are assumptions. |
| HT 123b pp. 212–213 | EF then KU-RO 20 KI-RO 5[ | EF − 20 is negative with proper E and F. The same positive residual rule cannot apply. |

The four row tests assume the unconverted values share one unit. Varying
weights leads to [the rates audit](AUDIT.md). Supplying a different gross
for every row always works and predicts no unknown amount.

## Accidental matches

The [screen](screen.py) splits at represented rules and gaps, keeps
divider-separated tokens and uses the discovery sign strings. The results
are index diagnostics. It did not inspect every nonmatch in the edition.
Each vector in [results.jsonl](results.jsonl) counts windows, distinct
provisional carrier IDs and three possible positions of the sum respectively.

| Terminal class or filter | Windows | IDs | First | Middle | Last |
|---|---:|---:|---:|---:|---:|
| KI-RO | 1 | 1 | 1 | 0 | 0 |
| All others | 196 | 55 | 8 | 3 | 5 |
| Bare KI | 4 | 3 | 1 | 0 | 0 |
| KU-RO | 13 | 12 | 0 | 0 | 1 |
| PO-TO-KU-RO | 1 | 1 | 0 | 0 | 0 |
| Control, distinct labels | 191 | 54 | 7 | 3 | 4 |
| Control, strictly decreasing | 34 | 26 | 4 | 0 | 0 |
| Control, multiples of ten | 14 | 8 | 1 | 1 | 1 |
| All three filters | 0 | 0 | 0 | 0 | 0 |
| Control, last two identical 1 or 2 | 54 | 17 | 1 | 0 | 0 |

Removing erased tokens instead of splitting at them adds one control
window with no new match. The eight first-position hits are HT 28a
(5,2,3), 38 (3,2,1), 95a (20,10,10), 96a (5,4,1), 99b (2,1,1),
118 (10,6,4), 119 (10,2,8) and ZA 10b (3,2,1). Plate check in I pp. 53,
73, 155, 157, 163, 201, 203 and [III p. 171](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=196)
shows additional qualifications. HT 99b ends in 1[ and ZA 10b has an
interrupted first label. These two are excluded as secure controls. The
other six show numerical equality only. HT 28a crosses different goods,
HT 95a's round-number series matches in several overlapping windows, and
HT 118 joins KI 10 to QA-QA-RU 6 KI 4 across two registrations. The next
KI 4, A-RI-SU 4 or 5, KI 1 fails that same rule. Counts on the unreviewed
denominator cannot estimate a probability of semantic identification.
