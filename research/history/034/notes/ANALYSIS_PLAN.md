# Iteration 34 — analysis decision record

Written after selecting DA-ME / HT120 and inspecting the critical editions, but before running the new corpus audit. This is retrospective hypothesis development, not a preregistration or an independent held-out prediction.

## New discriminator

The exact repeated sequence conventionally transcribed DA-ME is directly adjacent to GRA+B on HT86a and GRA+K+L on HT120. GORILA I pp135 and205 support these observations. Both objects have a published Hand6 attribution; HT95 is unassigned. The ancient signs, their conventional aliases, proposed commodities, referent identity and historical roles are separate evidential levels.

**M1, restricted graphic model:** every eligible occurrence of one exact multi-sign label has one invariant adjacent commodity-sign category. A pair of source-supported occurrences with different exact compound signs falsifies this model for that label. This does not falsify a broad commodity word, context-sensitive qualifier, homonym, place, account, office or person model. It does not establish that the grain compounds denote different biological species or processing states.

## Bounded corpus extension

- Input: the unchanged 1,721-record snapshot. Scope: keys beginning HT, support exactly Tablet. Store each occurrence before any aggregation; never join faces or collapse damage into a word.
- Label syntax: at least two hyphen-separated components, containing letters, numbers, stars and subscript digits; no plus, bracket, question mark or whitespace. Accept lower-case letters. This intentionally omits single signs and composite labels with plus signs. It is a discovery rule, not a word-boundary claim.
- Exact commodity bases: GRA, VIN, OLE, OLIV, CYP, VIR, OVIS, CAP, BOS, SUS, TELA, LANA, FAR, FIC. Retain the full token including its compound suffix. These are indexing conventions, not translations established by this analysis. Mixed prefixed chunks such as I-GRA+PA are not split.
- Primary tier: literal consecutive indexed tokens L,C,N. N must be an integer, decimal, conventional printed fraction, or string made only of Linear A fraction signs. No separators are skipped. Only quantity presence is required; quantity values are never compared.
- Secondary tier: skip newline tokens only between L,C,N. Never skip a divider, damage, or section line. Report separately; the direct seed needs no relaxed tier.
- Retain amount continuations through the next newline, divider, section line, label or commodity. Flag every unrecognized amount tail; a recognized integer prefix is not the complete amount. Preserve raw indices, original tokens and original sign strings.
- Preserve mismatched raw/transliteration array lengths and local uncertainty flags. A clean index span is not source certainty. Report both all candidates and an index-unflagged sensitivity. Quantity uncertainty is distinct from uncertainty in the label/commodity contrast.
- Keep conventional operators KU-RO, KI-RO and PO-TO-KU-RO as annotated controls; report results also without them. SA-RA2 is not automatically excluded as a decoded operator.
- Produce every observed collision under the rule, not only the selected DA-ME pair. Other collisions remain index-level leads until checked against their editions. The scan has no inferential probability or discovery-priority claim.

## Auxiliary source-scope test

**M2, restricted layout model:** the inherited five-label cohort always occupies one header/commodity block. Human-coded, source-checked blocks on HT86a give three retained labels above the horizontal rule and two below. HT95a places all five in one visible list. Commodity inheritance within a block is a stated assumption, not direct adjacency. HT95b has an intervening damaged span and no secure explicit commodity; do not impute GRA or a complete A-DU scope there. Do not merge QA-RA2-WA with QE-RA2-U. No quantity ratios enter this test.

## Action and role gate

Neither audit distinguishes contribution from allocation or source from recipient. Keep that invariance explicit. Evaluate the newly recovered archival discussion and PHWa32 material-contact evidence for an actual discriminator; record a bounded negative if none is available. Do not reuse room, hand, same seal, or possible papyrus contact as an independently decoded action.

## Verification

An independent agent will reconstruct the critical witnesses and extraction decisions, inspect all result-changing mismatches, and review the final claims. Portable output must reproduce from the frozen snapshot plus explicit human-coded observations. Software reproduction does not authenticate a source reading or decipherment.

## Implementation corrections during independent review

The first implementation incorrectly searched Unicode character names for a phrase that those names do not contain. The declared fraction-sign recognition is now implemented by the explicit U+10740–U+10755 set, grouped under fractions and compound fractions on p8 of the official Unicode Linear A chart (https://www.unicode.org/charts/PDF/U10600.pdf, accessed 16 October 2026). No numerical values from that chart are adopted. HT129's trailing fraction-sign string is recognized as such; all census and collision counts are unchanged.

The first implementation also emitted the auxiliary model disposition as fixed text. It now derives the disposition from the validated source-mapped block indices, cohort coverage, disjointness and number of nonempty groups. Header, label, commodity and divider positions are checked against the immutable input. This correction did not change the observed 3+2 versus 5 partition.

## Census-triggered source follow-up

The census identified KI-RE-TA-NA as another colliding label, but its HT108 VIR+[?] alias is flagged. After the census, GORILA I pp174–175 and205 were checked for HT108 and HT120. The same sequence is followed by an anthropomorphic A100/102-family sign on HT108 and an AB120 compound-family sign on HT120. The original does not localize the database question mark to a particular adjunct or sex. The raw alias and automatic flags are therefore retained.

A separate component-level audit records the source-supported possible graphic families for these two witnesses. Their sets do not overlap, so an invariant graphic-family association is rejected for the exact KI-RE-TA-NA sequence under these readings. This does not identify the sequence as the counted person, distinguish a name from a place/account/title, or resolve any source/recipient role. It is retrospective source verification of a screen result, not a held-out prediction. The main exact-alias, index-flagged census is unchanged.
