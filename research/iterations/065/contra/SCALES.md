# Joint check of the two alleged closures

See READING.md for the signed groups, losses, primary links and
posting numbers. The presupposition that the reverse of HT 93 closes
the front is deliberately strong. Sharing the rate of I A574 there
with A574 on HT 102 is a second risk. All numbers here are
conditional on line .4 of 93a retaining 26 and no silent extra
quantity after 10 F, between PA₃-NI-NA and PA-SE-JA or elsewhere.

## Same unit

HT 93a adds to 159 + 4J + E + F + H, as already observed by
Montecchi 2019 pp. 116–117. The difference from 165 + H is
6 − 4J − E − F. With positive parts, J + H and J + E both proper
and F < 1, this difference is strictly greater than 1. Indeed
4J + E = 3J + (J + E) < 4. Thus every selected subset also fails
and an extra proper fraction by itself cannot rescue it. With
J = 1/2, E = 1/4 and F = 1/8 the shortfall is 29/8. Removing the
displaced ten increases it to 109/8. Dropping the two entries of
2 instead gives 61/8. A reading excluding just the two I A574
postings leaves 129⅝ + H and a shortfall of 35⅜. Treating 165 + H
as a gross amount less a KI-RO difference predicts these alternative
magnitudes if a balance exists, without fixing its economic sign.
A literal view that 6 next to VIR-I is the number of the explicitly
marked I postings scores zero. There are two. Extending the scope
through DE-JU-KU and O-TI-[.] brings the span starting with A-SE
through that last entry to six only by counting VIR-I itself and
including labels without I. It would require the count to interrupt
its own group.

If no hundred, 65 + H is achievable by 10 of 16,384 subsets for
each H = 1/6 and H = 1/3. None is contiguous. The shortest solution
uses the first three postings and ]-KA 4. Replacing that 4 by the
two medial twos works too. The resulting subset choices are
unmotivated without a separate inclusion key. All subsets include
KI-DI-NI and exclude both A-SE and the last VIR. A choice made by
solving the sum is not evidence for their membership.

On HT 102, the two 33 rows plus 976 make 1042. With 3 and 5, the
result is 1050. One ten gives 1060. Two give 1070. A proper positive
tail on the first 33 prevents either exact integer closure if all
other amounts are integers and share a unit. If the total is only
a lower bound 1060[, no corresponding exclusion of a tail follows.
Keeping the two 33s together without the leading lot would be far
too little. Counting either 33 just once as a duplicate would leave
at most 1037 plus a proper fraction.

## Can a larger rate repair HT 93a and HT 102 at once?

Let q > 0 be the value of one A574 posting unit measured in the
plain unit. Use it also for I A574, including attached fractions.
Other postings remain in the plain unit or can optionally inherit
the marked unit. Each shown posting counts once, with a possible
fraction t after the first 33, 0 ≤ t < 1. A dot is ten or contributes
nothing. At the first chart, HT 93a is short by 29/8. The two
marked entries alone give 31¾ units. Therefore

    q > 1
    q ≤ 1 + (29/8)/(127/4) = 283/254.

These bounds survive any further nonnegative quantity of the visible
postings assigned to the marked unit. On HT 102, already including
one ten requires q ≤ 1 if the closing is exactly 1060. With neither
ten, even placing all of 3 and 5 in marked units gives

    1060 ≤ 976 + (74 + t) q < 976 + 75 q.
    q > 28/25.

The bounds are disjoint by 37/6350. An uncounted status category
for one or both tens alone does not fix the coupled accounts.
This proof does not require the fraction H's value because the
occurrences of H use the same unit on the ordinary reading.
Reassigning KI-DI-NI to the marked class enlarges the marked weight
by its entire amount and still respects the upper bound.

### Assumptions to attack

`scales.tsv` enumerates every successful joint fit within a local
inheritance model. It varies both charts, the inclusion of the two
medial twos on 93a (a single skipped two is collapsed), any subset
of the four bare 93a postings between the first A574 and the vessel
change, 1060 or 1070, both dots and every inheritance subset among
the four possible final postings of HT 102. Thus `carry93` indices
1–4 are SA-RA₂, VIR-I, DE-JU-KU, O-TI-[.]. `keep_D_W` is the
two-digit indicator for counting the DI-RI-NA and WI tens.
`carry102` indices 1–4 are the DI-RI-NA ten, 3, WI ten and 5.
A dash means no carry. `contig` tests immediate carry from each
fixed A574, with optional restart at the next fixed one. No
carry jumps a vessel change. These are histories, not probabilities.

* JE means the chart above. EJ means Montecchi's alternative
  J = 1/4, E = 1/2 and F = 3/8. EJ changes the shortfall to 33/8,
  preserving 31¾ explicitly marked units. With q = 287/254, no
  carry on 93a, neither ten on 102, both 3 and 5 marked and
  t = 14/41, both exact totals work.
* JE with 1070 as final amount also works if either ten alone
  counts, the three final amounts all carry A574, q = 283/254
  and t = 104/283. This would require both a lost ten in the sum
  and an uncounted apparent ten in the body.
* JE with 1060 can be rescued by excluding both medial twos from
  HT 93a and giving SA-RA₂ 20 the marked unit but ending carry
  immediately after each of the other three A574 postings.
  The required multiplier is 1 + (61/8)/(207/4) = 475/414.
  Both apparent tens must be out on HT 102, t = 6/25.
  The visible clay does not establish any of these tails.

Across 210 surviving rows, **no solution counts both tens and no
solution accepts a zero tail**. The first is clear independently
since either chart, with or without the twos, requires q > 1.
The second depends on these inheritance choices. A three-dimensional
reading of HT 102.2 as an actual sign I without further quantity
would defeat the latter repair throughout this search. A reconstructed
scope or a new valuation must be independently diagnosed to carry
the test further.

## Replay

From the repository root, with the pinned Z3 library,

    python3 -B research/iterations/065/contra/compare.py

The 18 stored SMT-LIB checks have six reduced conflicts and 26
deletion witnesses. `results.json` records their valuations.
`HT93` and `HT102` are linear relaxations. In the script e = q − 1,
x and y are additional adjustments from carried rows beyond the
explicit pairs, z = q t, n counts tens included. x has the sign of
e or zero, a deliberately weak bound. At positive e, y is at most
28e and at most 8e when neither ten counts. z ranges from zero to
strictly less than q, equivalently t = z/q in [0,1). Relaxation
unsatisfiability excludes the original case. Actual fits are checked
with original quantities and exact rationals in `history()`, not
accepted merely from relaxed feasibility. In separate query families,
h, j, a, f, k are H, J, E, F, shortfall in `gross`. h and j are binary
counts for the DI-RI-NA and WI marks in `ten`. The stock comparison
reuses x, y, k as closing balance, direction and opening balance.

`compare.py` checks the tables from the frozen reader and arithmetic,
the locators in the two graphic ledgers and the photographic reversal.
Optional remeasurement of each ledger requires the public GORILA I
PDF, SHA-256 in dots.py, and the same Poppler rasterization. Small
renderer differences can change dark-pixel counts.

    python3 -B research/iterations/065/contra/dots.py /path/to/GORILA-Vol1.pdf
    python3 -B research/iterations/065/contra/photo.py /path/to/GORILA-Vol1.pdf

The crops use pdftoppm gray, page long edge 4200 pixels and upper-left
offsets in the scripts. Facsimile sizes are areas of 4-connected ink
near each manual center at levels 96, 128 and 160. At the lowest
threshold some broken marks fragment, especially on HT 104. Interpret
the centered photographic windows only as a check on the drawing.
