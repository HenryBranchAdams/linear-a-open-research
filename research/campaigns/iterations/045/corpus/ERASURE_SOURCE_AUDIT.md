# Erasure hypothesis: original-page audit and conditional recomputation

Date: 11 November 2026. Research stage: retrospective source/structural audit.

## Decision

The June 2026 preprint *Erasures, not errors* supplied a genuinely different
research lead: use physical corrections to discriminate document maintenance
from ordinary arithmetic mistakes. Its central 5/6 versus 0/8 contingency cannot
be retained under its stated broad rule, which counts correction in a
numeral-bearing line. GORILA I places erasure in numeral-bearing lines on two
of the eight supposedly negative exact faces, HT104 and HT117a. Applying that
rule consistently produces 5/6 versus 2/8. The nominal two-sided Fisher value
changes from 0.002997 to 0.102564.

The descriptive contrast remains positive: five of six versus two of eight.
This is not evidence that no association exists. The source correction removes
the reported clean separation and its nominal p = 0.003 under the stated rule.

This does not prove that numerical revision was absent, nor that the scribes
were careless. It rejects the reported sharp contrast as evidence for a
selected causal interpretation. A narrower rule requiring alteration of an
actual numeral leaves general palimpsests unclassified as numerical changes.
Neither rule independently establishes that a total and an altered entry
belong to successive versions of the same account.

## Sources actually inspected

- Godart and Olivier, GORILA I (1976), original page images at printed
  19, 27, 151, 169, 171, 197, 201, and 211. The complete scan was acquired
  from https://lineara.xyz/papers/GORILA-Vol1.pdf; this is a mirror of the
  original publication, not an independent edition. SHA-256:
  `89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4`.
  Printed page p maps to zero-based PDF index p+35 in this copy.
- Dmitry Felix Gurdzhi, *Erasures, not errors*, draft v0.2 dated 11 June 2026,
  https://github.com/deemkeen/linear-a-arithmetic/blob/main/MANUSKRIPT_DRAFT_EN.md.
  Author's apparatus coding and analysis code were read. This is an unreviewed
  research proposal, not an authority for the ancient readings.

The audit inspected publication images, not the ancient tablets in person.
No newly performed autopsy or inferred stroke chronology is claimed.

## Exact discrepancy between rule and coding

| Face | Original publication observation | Author coding | Consequence |
| --- | --- | --- | --- |
| HT104 | GORILA I p171 records an erasure at the end of line4; line4 contains the quantity29. | Any rework=true, numeric-line rework=false. | Positive under the author's stated numeral-bearing-line rule. Whether an actual numeral was erased is unknown. |
| HT117a | GORILA I p197 states line2, and possibly line1, is written over erasure; line2 contains unit counts as well as names. | Any rework=true, numeric-line rework=false; author says numbers untouched. | Positive under the broad line rule. The apparatus does not isolate an exclusively name-only erasure or independently establish untouched numeral zones. |
| HT13 | GORILA I p27 states lines4–7 are over erasure, encompassing entries and total. | Numeric rework=true. | Broad positive; underlying text and continuity of this account are not recovered. |
| HT118 | GORILA I p201 states lines1–5 are over erasure, and a separate unit-stroke deletion is only a possible reading in line4. | Numeric rework=true. | Broad positive. Narrow numeral alteration remains conditional; wholesale reuse is distinct from a stale total. |
| HT9a | GORILA I p19 reports an added unit in the total line. | Numeric rework=true. | Actual number-specific alteration is reported. This does not alone recover the associated prior entries or a closed before-state. |
| HT94a | GORILA I p151 drawing shows erased unit strokes in line1. | Numeric rework=true. | Number-specific alteration is supported; its exact administrative cause is not given. |
| HT102 | GORILA I p169 reports two tens written over erased marks; entry and total readings have uncertainty. | Numeric rework=true. | Number-specific rework is supported. The report's simple discrepancy10 excludes uncertain fractional continuation. |

## Executed sensitivity, not confirmatory p-values

`python3 audit_erasures.py` calculates exact hypergeometric two-sided values
without external dependencies. It preserves the author's table and separates
two reasonable coding scopes rather than silently substituting a preferred
result. Results are in `erasure_sensitivity_results.json`.

| Coding scope | Deviating faces | Exact faces | Nominal Fisher p |
| --- | --- | --- | --- |
| Author's published classification | 5/6 | 0/8 | 0.002997 |
| Consistent numeral-bearing-line classification | 5/6 | 2/8 | 0.102564 |
| Same, excluding damaged HT94b total from the exact group | 5/6 | 2/7 | 0.102564 |
| Specific numeral modification only; general palimpsests do not qualify | 3/6 | 0/8 | 0.054945 |
| Same with possible HT118 unit deletion admitted | 4/6 | 0/8 | 0.014985 |

The final row is a sensitivity branch, not an adjudicated certain reading.
The original selection is also not a random sample, its numeric-line criterion
was chosen after looking at most outcomes, and the 14 face records represent
12 objects. HT9 and HT94 each contribute an exact face and a deviating face.
Those two within-object contrasts are descriptively interesting; two successes
in two selected discordant pairs give a nominal two-sided sign-test value0.5.
None of these values is a probability that an ancient interpretation is true.

## What would actually discriminate revision from error

A useful next object must preserve a legible earlier numeral, a replacement,
and enough of the associated total/list to reconstruct two states. If the total
matches the earlier state but not the later state, with independently supported
scope and chronology, a stale-total model gains specific support. A general
palimpsest merely demonstrates reuse. Numeral correction can also repair a
copying mistake, change an amount for another reason, or coexist with a separate
arithmetic error. The inspected packet does not eliminate those alternatives.

This audit therefore adds a source-controlled test of an external explanation,
with a failed proposed strong discriminator. It establishes no action word,
participant role, or new translation of KI-RO.

## Additional caution concerning HT123

The preprint's exact olive-column closure is a useful control for that column.
It does not prove that every other column has the same preserved scope or an
error-free total. The *308 equation and its fraction bound are conditional on
the separately disputed readings and common accounting scope. GORILA I p211
documents a palimpsest, later erasures, broken continuation, and alternative
readings; these are not removed by the olive sum. Fraction analysis is being
conducted separately by the lead investigator to avoid duplicate work.
