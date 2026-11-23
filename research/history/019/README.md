# Linear A research — Iteration 19

**Read `REPORT.md` for findings, then `RETURN_TO_CHATGPT.md` to continue.**

This pass continues iteration 18's recovered checkpoint. The original iteration-18 archive was unavailable. It adds exact HT9 permutation calculations, a returned-result AB56 census, selected layout/segmentation audits, and a source-state-sensitive offline implementation.

## Main result

Only 12/720 remappings of the six reverse-side HT9 quantities preserve all six nonincrease relations. That supports a structured list relationship under the frozen matches, not a translation of PA₃. HT34's 100 = 70 + 30 remains compatible with multiple meanings. The focused source audit supplies no new independent confirmation of “PA₃ = fulfilled.”

## Run locally

Python 3.10 or newer; no third-party packages, network access or installation needed.

```bash
python3 analysis/run_analysis.py
python3 -m unittest discover -s tests -v
```

The analysis overwrites only `results/results.json`. To avoid that, supply `--output /path/to/new-results.json`.

## Contents

- `REPORT.md`: full research report; `SOURCES.md`: source links and access states.
- `inputs/`: manually normalized observations, census, alternative readings, source and access records.
- `analysis/run_analysis.py` and `tests/test_analysis.py`: exact computations and 43 tests.
- `results/`: computed JSON, readable tables, executed test logs and portability check.
- `notes/CLAIM_LEDGER.md`: retained, narrowed and unresolved claims.
- `RETURN_TO_CHATGPT.md`: explicit continuation prompt and warnings.

No original source HTML, source images or legacy code are bundled. Normalized records are not primary-source byte snapshots. The full 41-occurrence function audit is unfinished. Read `LICENSES.md` before reusing data. No public publication has been performed.
