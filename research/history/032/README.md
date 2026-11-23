# Linear A iteration32 — reproducible checkpoint

Start with REPORT.md, not the raw output tables. This is a completed bounded comparison, not a decipherment or a fully completed primary-edition audit.

## Reproduce

Python3.10+ and its standard library suffice for the calculations and tests:

```sh
python3 code/analyze.py
python3 code/validate.py --rerun
python3 code/manifest.py --check
```

No network is required. The validator independently cross-checks edit-distance optima/counts, positive and negative context controls, source flags, raw preservation and append-only registers. The manifest checks retained bytes. Neither proves an ancient reading or language meaning.

`code/build_inputs.py` records the manually entered source observations and can regenerate their JSON. It does not automatically read inscriptions. `code/update_checkpoint.py` regenerates the cumulative registers and handoff from preserved prior inputs; it does not write to an external Library. The archived `history/acquire_sources_attempt.py` alone uses `requests`; it is not required by the offline analysis or tests. Its saved network failures do not imply that any PDF was downloaded.

## Contents

| Path | Purpose |
|---|---|
| `data/discovery_snapshot.json` | Immutable inherited discovery index, not a critical edition |
| `data/critical_witnesses.json` | Observed scholarly readings, alternatives, layout/access qualifications |
| `data/source_overlays.json` | Named adjustments; raw indices preserved |
| `code/` | Runnable analysis, source-input specification, validation, checkpoint and manifest scripts |
| `results/` | Exact-token census, two-flank test, exhaustive alignments, rival/sensitivity outputs and validation |
| `sources/SOURCE_LEDGER.json` | Access levels, URLs and page references, including unsuccessful original-source access |
| `notes/` | Analysis specification and review notes |
| `registry/` | Cumulative claims, experiments and sources |
| `history/` | Unchanged prior campaign archive, prior registers/context, selected earlier reports/results |
| `context/` | Updated current state, research protocol, history and rejected shortcuts |

The prior campaign archive includes its own earlier checkpoint and provenance. Some still older historical archives remain in the wider Library workspace; this is not a claim to have newly audited all prior iterations. Historical source paths are interpreted in the checkpoint where they originated.

The present source-informed tables were entered from scholarly PDF pages viewed through the web tool. Those remote PDF bytes are not embedded here. The original GORILA SYZa2 page image and full Syme2008 paper were not read successfully. Do not infer physical autopsy or a fresh source guarantee from an unflagged index token.
