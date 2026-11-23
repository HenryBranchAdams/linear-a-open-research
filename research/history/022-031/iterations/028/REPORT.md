# Iteration 28 — Numeric coverage before arithmetic inference

Executed 15 October 2026. Inputs: frozen iteration 21 discovery snapshot and its original parser. This is a separate computational branch of the 22–31 campaign.

## Question and test

Do apparent accounting discrepancies survive an extraction method that records numerical events even when a preceding label is not accepted by the old regular expression? Extract every contiguous quantity run, retain unknown fractions and metrological tokens, compare its coverage with the inherited label–quantity parser, and rerun three explicitly mechanical KU-RO scope policies.

The new extractor does not assign missing values, join quantities across newlines, or translate any word. A quantity containing an unknown fractional component is incomplete. `double mina` stays unknown; it is not silently removed from a preceding integer. A stranded marker cannot govern a later amount across a section rule or explicit lacuna. The unchanged original extractor is bundled for comparison.

## Executed results

Across 435 tablet records, the new method records 1,485 quantity events: 1,406 with a known numeric component and 79 composed entirely of unresolved fraction/metrology tokens. The previous scanner yielded 1,280 label–quantity rows. Of the 126 additional events with a known numeric component, 113 lack an immediate recognizable label and 13 follow labels containing lowercase sign variants. The former are a coverage extension outside the earlier parser's intended grammar; the latter expose a concrete label-regex omission.

Examples of the omitted labels include `VIR+*313a`, `VIR+*313b`, `VIR+*313c`, `GRA+QIf`, and `CAPm+KU`. Their lowercase letters belong to editorial sign identifiers and must not cause the quantities to disappear.

| Account | Sum from previous accepted label rows before final KU-RO | Sum after restoring omitted numeric events | KU-RO amount | Result |
|---|---:|---:|---:|---|
| HT89 | 74 | 87 | 87 | The 13 attached to VIR+*313a restores normalized closure |
| HT94a | 93 | 111 | 110 | Restoring 18 reveals a one-unit excess, not closure |
| HT100 | 77 | 93 | 97 | Restoring 16 leaves a four-unit gap; damaged material remains |
| HT127b | 267 | 291 | 292 | Restoring 24 leaves a one-unit gap; erasure and scope remain separate issues |

These are sums of the discovery transcription, not fresh restorations of the tablets. HT89's published photograph/facsimile and normalized edition were checked separately. The other examples remain source-conditional diagnostics here; the new extractor cannot resolve their readings.

There are 35 numerical events associated mechanically with KU-RO, including intervening commodity signs. Summing every prior numerical event produces seven exact closures, 25 unequal sums and three incomplete cases. Starting after the latest previous total, KI-RO marker, or explicit section rule produces nine closures, 24 unequal sums and two incomplete cases. Some records begin with a total or preserve only fragments; these denominators are **not** a measured accuracy rate for KU-RO or a representative language sample. Mixed units, repeated subtotals, and unknown scope make the mechanical policies deliberately limited.

## Decision

Retain KU-RO's useful summation evidence, but reject an automated inference that every machine mismatch is ancient arithmetic error. HT89 demonstrates why coverage must precede interpretation; HT94a demonstrates why a parser repair must not be forced into a balance. The repaired coverage does not create a second unambiguous same-label remainder construction (tested in iteration 30).

No action, participant direction, or sentence translation follows. Subsequent numerical searches should use event coverage and label-aware scope together, preserving uncertainty rather than treating either representation as complete.

## Reproduction and source basis

Run `python3 code/quantitative_events.py` from the package. Results: `results/iteration28.json` and `results/quantity_events.json`. The frozen corpus SHA-256 is recorded there. The previous code remains in `history/Linear_A_Iteration_21/code/`.

- Frozen source: iteration 21 `data/discovery_snapshot.json`, derived from [mwenge/lineara.xyz](https://github.com/mwenge/lineara.xyz), not an independent edition.
- Godart & Olivier, GORILA I (1976), HT89, printed pp.140–141, [publisher scan 176](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=176&volume_number=21) and [scan 177](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=177&volume_number=21). Images retained under `sources/HT89_GORILA_I_scan*.jpg`.
- [SigLA HT89](https://sigla.phis.me/document/HT%2089/) supplies the corpus/drawing link; its webpage text alone does not verify numerical values.

Both HT89 scans completed retrieval and were visually inspected on 15 October 2026. The normalized edition explicitly gives 23, 22, 24, 13, 5 and 87; the following commodity block is separate. Inspection is of published scans, not the object itself.
