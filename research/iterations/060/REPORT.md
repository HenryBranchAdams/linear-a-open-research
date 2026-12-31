# C060 · Does the first sign help choose between the two Knossos spellings?

31 December 2026 · [Design](BRIEF.md) · [Code](positions.py) · [Counts and controls](profiles.json) · [Solver cases](results.json)

**There is a reproducible preference for the conventional pairing under a narrow ordering assumption.** AB008 occurs first in 59 of its 72 indexed appearances outside the example set. AB058 occurs first just once in 21. The same ordering holds for Linear B A relative to SU at Knossos and Pylos. This makes the rival spelling worth treating separately from the question of RI versus RA. It does not establish a sound or a place.

## The alternatives

[C058](../058/REPORT.md) left two Linear A extensions and two Knossos extensions of the same four-group pattern. The full enumeration admits all four pairings.

| Candidate for group 5 | First sign |
|---|---|
| PH Wa 32 under the RI reading | AB058 |
| Other A extension, 08-53-30-59 | AB008 |
| SU-KI-RI-TA | SU |
| A-KI-WA-TA | A |

The proposed rule pairs the sign more strongly concentrated in first position with its counterpart in the other inventory. This is an extra hypothesis that pairs **both** alternatives even when only one is being translated across the sets. The [free PH-to-A case](queries/A_KN_10_free.smt2) fits until the [ordering premise](queries/A_KN_10_ordered.smt2) is imposed. The rule leaves AB058 paired to SU and AB008 paired to A. It still allows either A extension if PH Wa 32 is not required. Removing this rule restores both Knossos spellings for the nodule. Z3 checks the consequences of the discrete pairing rule. It does not assess whether that linguistic rule is true.

## Exclude the starting examples

Use [the C055 shapes](../055/names/shapes.tsv) for A and the [50-sign filtered comparison inventory](../055/verify/index.json) for B. The script removes records carrying any of the strict six-group alternatives and removes HT Zb 158 on the A side. In A it collapses indexed side suffixes after a digit. In B the document key is the exported ID. These are operational exclusions and cannot guarantee the removal of every alias. The exclusions cover 11 A base IDs, 57 Knossos IDs and no Pylos ID. Count each remaining spelling of three or more signs once. Count every occurrence of the sign within that spelling, including repeats. The numerator counts only first positions.

| Inventory | Distinct spellings | AB008 or A | AB058 or SU |
|---|---:|---:|---:|
| Linear A | 403 | 59/72 | 1/21 |
| A tablets only | 275 | 33/36 | 1/14 |
| Haghia Triada | 194 | 12/13 | 1/14 |
| Outside Haghia Triada | 213 | 47/59 | 0/7 |
| Knossos | 509 | 68/80 | 3/8 |
| Pylos | 702 | 103/108 | 2/7 |

The ordering persists after removing each remaining relevant indexed object or document individually. Counts for SU in Greek are small. The geographic partitions overlap in spelling types. The Greek inventories share a language and the selection filters. A sign next to a divider in an index need not start a spoken word.

**The third-sign check is weaker.** In a conventional-chart comparison, AB054 versus AB053 has initial shares 5/18 and 7/39. WA exceeds RI at Knossos and Pylos. Outside Haghia Triada the A contrast reverses to 1/12 versus 3/20. This control compares the conventional WA and RI counterparts. It neither tests AB060 directly nor settles the physical reading of PH Wa 32.

## How often does ordering fail?

Among the 28 sign pairs from the eight fixed C058 assignments, only 16 agree in initial-position order with Knossos and 20 with Pylos. [C049](../049/comparison/REPORT.md) already found poor recovery of the entire sign chart using positional profiles. In a wider chart check restricted to signs occurring at least five times on each side, 283 of 946 comparisons reverse at Knossos and 369 of 990 reverse at Pylos. The rest include ties.

After inspecting the main contrast, I checked pairs whose A initial shares differ by at least half. I excluded the two target signs and required five occurrences in each inventory. Of 41 such comparisons, 30 agree in both Greek inventories. Three reverse in both, the pairs conventionally labelled U/NE, U/TE and WI/ME. None of the 41 reaches the focal separation of 389/504. These comparisons reuse signs and are retrospective. They cannot calibrate a probability of correctness.

An especially important negative control fixes only B's A and asks which other labels have lower initial shares on both Greek sites. **42 of 43 eligible alternatives**, including SU, pass. The contrast is useful because the six-group incidence test narrowed the alternatives first. On its own it supplies almost no information about which lower-ranked label to choose.

## Decision and reproduction

Keep SU-KI-RI-TA as the preferred comparison under the PH extension and the position-order prior. Retain A-KI-WA-TA in the unconstrained set and leave RI versus RA unresolved. Seek an independently typed comparison, ideally a securely localized or separately identifiable label outside this family. Adding more digital copies of the same object will not test the mapping.

Run `python3 -B research/iterations/check_056_060.py` or write a separate copy with `python3 -B research/iterations/060/positions.py /tmp/position-controls`. The 64 SMT cases are the four pairings under two premise sets, four A filters and two Greek inventories. They are overlapping diagnostic cases. The data derive from C055 and [DĀMOS](https://damos.hf.uio.no/), F. Aurora, University of Oslo. Filtered counts and derived comparisons retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
