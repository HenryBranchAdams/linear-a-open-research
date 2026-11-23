# Linear A — Iteration 17

**6 October 2026 · Local research continuation**

Start with **REPORT.md**. The main addition is an explicit scope constraint on the HT118 no-error interpretation, not a deciphered sentence. The packet also contains an uncertainty-aware replacement for the HT34 numerical verifier.

## Reproduce

Python 3.10 or later; no external packages, network, or credentials required.

```sh
python verify_manifest.py
python run_analysis.py
python -m unittest discover -s tests -v
```

The delivered snapshot passed **39 tests**. Tests establish the behavior of this software and its declared finite model searches; they do not certify ancient meanings or readings. `results/tests.log` records the executed suite.

## Contents

- `REPORT.md`: findings, countermodels, source limits, and the next discriminating tests.
- `CURRENT_STATE.md`, `claims_delta.json`, `predictions.json`: additive continuation state.
- `data/evidence.json`, `data/source_manifest.json`: curated source-linked inputs, including missing values and damage notation.
- `analysis/`: new numerical models and uncertainty-aware source-state interpreter.
- `historical/`: a text-transcribed copy of the old derivation function used only to reproduce its known defect.
- `tests/`, `results/`: executable controls and this run's outputs.
- `MANIFEST.json`: SHA256 values for this local snapshot; not a certification of original remote source bytes.

## Provenance and limits

Source text was obtained with retrieval tools. The original public release ZIP could not be downloaded into the execution environment. This is therefore **not** a byte-for-byte reproduction of the pinned historical release. The source manifest records exactly what was inspected. The historical function body is identified as a transcription of retrieved text, not an authenticated file. No claim is made to have rerun all earlier research.

No original inscription photograph or 3D surface was inspected. An accessible modern drawing of HT118 was viewed and is linked, not redistributed. Original historical files, the public site, and GitHub repositories were not modified. This packet is ready for review and later integration, not a claim that integration has occurred.
