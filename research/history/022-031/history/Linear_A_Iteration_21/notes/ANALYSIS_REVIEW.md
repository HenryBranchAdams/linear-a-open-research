# Independent review of the iteration 21 computational scan

Date: 2026-10-13. The review inspected `code/run_analysis.py`, the retained discovery corpus, the regenerated results, and the collaborating primary-source audits. It did not choose new readings from the physical object or change the main scanner.

## Result

**The scan is useful for discovery and now preserves the important incomplete-quantity exclusions. It supplies no unconditional lexical difference construction.** In the supplied 1,721-record index, 435 records classified as tablets produce 1,280 parsed label–quantity rows after permitting editorial word-divider/newline separators between a label and its amount. There are 11 same-record pairs of identical multi-sign lexical labels and one resulting difference candidate: HT 103. That candidate carries source damage and, in the primary editions, an alternative digit count and possible leading numeral. There are **zero source-clean lexical difference candidates**.

The 11 pairs are not 11 independent demonstrations: six arise from repeated KI-RO on the single HT 123+124a record, and the three source-clean pairs (HT 24a, HT 122a, HT 25b) yield no difference candidate. “Source-clean” means no detected flags in the derivative token stream; it is not an independent edition audit.

Six complete-editorial-quantity all-label arithmetic candidates remain. They include commodity/sign labels as well as HT 103. One additional `*308` coincidence on HT 123+124a uses a truncated amount and is separately retained under `partial_quantity_coincidences`. None of these counts supplies a statistical significance estimate or establishes a participant role.

## A concrete false-pass path found and repaired

The initial parser recognized exact normalized integer/fraction tokens but stopped before a retained untranslated Aegean fraction glyph. It could therefore classify the numerical prefix as a complete amount. Observed examples included:

| Record | Parsed prefix | Unparsed immediate tail | Why prefix alone cannot be exact |
|---|---:|---|---|
| HT 27a | CYP 9 | `𐝕𐝁` | Additional fraction signs retained in the source tokens |
| HT 120 | GRA+PA 62 | `𐝆𐝀` | Additional fraction signs |
| HT 129 | GRA 33 | `𐝆𐝁` | Additional fraction signs |
| KH 7a | CYP+D 1 | `𐝕𐝉𐝫` | Additional fraction signs plus damage |
| KH 61 | GRA 1 | `𐝍` | Unparsed fraction sign |
| HT 113 | O 2½ | `𐝫` | Immediate damage was previously outside the audited raw span |

The main scanner now flags these tails, incorporates them in its raw uncertainty span, and marks the amount incomplete. The independent audit checks all 17 observed immediate fraction/damage tails. No missing fraction value is guessed. The numerical `*308` coincidence already flagged for `≈ ¹⁄₆` remains excluded from complete candidates.

## The strongest rival to HT 103's difference interpretation

The rival is an **additive account with independent recipient/category entries**, potentially with an accounting correction, rather than a required earlier amount minus later amount. Repeating a sign string can identify the same designation, but it does not force the two amounts into one transaction or establish a unique person.

This is now a concrete published alternative, not merely an abstract possibility. Facchetti (2002, pp. 178–179) adopts the restored reading `[1]8 J`, treats KI-RA among the recipient labels, and discusses the second DA-KU-SE-NE entry as a possible accounting correction. His proposed entries add to 39 against a heading of 40; he acknowledges the one-unit discrepancy. Neither the restoration, recipient translation, nor correction explanation is established by the present review. The point is that the edition/layout permits a coherent competing account model whose semantics differ from “remainder.”

Under the derivative index's `6 J` reading and J = ½, the equation `6½ = 1 + 5½` is exact rational arithmetic. It requires additional assumptions: that no leading numeral is lost, that the alternative `]8` reading in GORILA V is rejected independently, that PA₃ is separated from the first label, and that the three amounts share one accounting scope and unit. The scanner establishes none of these assumptions. Selecting 6 because the desired equation balances would be circular.

The other observed amounts, `*188 13` and `DA-KU-NA 1`, intervene. Their presence does not disprove a scoped residual account, but it makes that scope an additional proposition to establish. The `13 = 2 × 6½` relation likewise supplies no independent conversion factor, unit, or action.

The flat normalized row sum is 27, not the heading's 40. This prevents calling the original normalized sequence a closed additive account, but does not uniquely select the residual interpretation: damage, account segmentation, unit differences, and readings remain unsettled. Facchetti's 39-unit alternative is also not a clean closure.

## What HT 104 and the KI-RO unit lists actually add

HT 104's normalized values sum to 95: `45½ + 20½ + 29`. If its two fraction signs are both J, no additional lost fraction is present, and KU-RO supplies their additive total, its integer part is 94 and `2J = 1`, giving J = ½. This is a conditional numerical constraint independent of HT 103's proposed difference equation.

It does not decide whether TI is a suffix or an independent ideogram. The primary edition allows the ideographic parse. The same DA-KU-SE-NE sign string across accounts still does not identify a unique referent or mark that referent as a supplier, recipient, human, institution, place, or commodity.

HT 88, HT 94b, and HT 117a independently confirm that a KI-RO-delimited unit list can close with KU-RO. That constrains account organization. A status/category heading and a deficit-list heading remain observationally compatible here; closure alone does not establish an action verb or any participant direction.

## Scope and residual false-pass hazards

- Labels and quantities are editorial discovery tokens. Exact string identity is distinct from entity identity; numerical closure is distinct from translation.
- The scanner's “adjacent quantified row” means adjacent extracted rows. It need not mean adjacent physical lines, an uninterrupted clause, or a single transaction.
- All-label commodity matches can cross account sections and combine different units. TY 3a's `22 = 21 + 1` candidate, for example, crosses section dividers and compares OLE+U with OLE+TU. It must not support the lexical candidate's semantics.
- The multi-sign lexical filter excludes solitary signs and labels beginning with an unknown ordinal sign. A broader test permitting initial ordinal signs produced no additional repeated-label pairs or difference candidates in this dataset. It does not justify a claim covering every inscription or every alternative segmentation.
- Flags retain ambiguity but do not resolve it. `complete_editorial_quantity` means complete within the normalized editorial representation, not physically undamaged or semantically unit-compatible. HT 103 is complete in that limited sense and still source-conditional.
- Fractions other than integers and halves require a value model. Their exact rational representation records that model's assumed value; it does not independently prove the value of the ancient sign.
- The surviving arithmetic scan is a discovery scan conditioned on inherited candidates. No probability or claimed rarity should be derived from these post-selected counts.

## Independent executable checks

Run `python code/review_checks.py` after the main scanner. It consumes the same bundled `data/discovery_snapshot.json` (support, transliteratedWords and words only, with English translation fields excluded), writes `results/review_checks.json`, and exits unsuccessfully if the recorded corpus hash/counts or scan results disagree, an exact-rational identity fails, an unparsed fraction/damage tail is classified complete, or the known truncated `*308` coincidence enters the complete-candidate set. It also recomputes HT 104's normalized total, HT 103's flat sum, and the three KI-RO-delimited unit subtotals directly from the parsed corpus.

Successful checks validate the bookkeeping and stated exclusion rules. They do not approve a source reading or a decipherment. The consequential next evidence must discriminate account segmentation, referent identity, units, or TI's role independently of the desired equation.

## Source basis

The competing readings and edition cautions above are drawn from the retained primary-source audits `HT103_SOURCE_AUDIT.md` and `HT104_EXTERNAL_CONSTRAINT.md`, including GORILA I pp. 170–171, GORILA V p. 73, and Facchetti's original published article. Facchetti's original text is retained in `sources/Facchetti_Minoico_ki_ro.pdf` and `.txt`. The review does not upgrade a scholar's proposed translation into an independent observation.
