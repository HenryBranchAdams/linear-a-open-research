# Linear A — missing-word hypothesis and evidence audit

Start with `report.html` in any browser, or `REPORT.md`.

**Outcome:** a concrete, unconfirmed reading target for IO Za 16; no new English sentence deciphered. Publication priority is not established.

## Contents

- `evidence.json`: 19 selected administrative occurrences, two ritual fragments, source notes, conjectural readings, and explicitly hypothetical semantic models.
- `build_data.py`: recreate that manually curated data. No online corpus download.
- `analyse.py` / `results.json`: exact matching with boundaries and sign uncertainty; conditional model checks.
- `test_analysis.py` / `test_results.txt`: software behavior checks, not linguistic proof.
- `claim_ledger.csv`: findings, counterevidence, novelty status, and falsifiers.
- `source_manifest.json`: accessed sources and access limitations.
- `SHA256SUMS.txt`: integrity hashes.

Python 3.10 or later; standard library only:

```sh
python build_data.py
python analyse.py
python -m unittest -v test_analysis.py
```

The reports are snapshots. Rebuilding the data and results does not regenerate the HTML automatically. Source articles and images are linked, not redistributed. This is a targeted sample, not a full-corpus research package. Do not interpret missing information as a recovered sign or an established meaning.

Optional presentation rebuild: `python render_report.py` requires the `mistune` package. It is not required for the standard-library analysis.
