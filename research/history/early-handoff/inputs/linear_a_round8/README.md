# Linear A, iteration 8 — identity before inflection

Start with `research/report.html` or `research/REPORT.md`.

**Outcome:** a person-related designation is a useful working hypothesis for TA-NA-TI. No action or source/recipient case has been independently identified. This is not a decipherment announcement.

## Reproduce the calculations

Python 3.10 or newer; the analysis and its tests use only the standard library.

```sh
python code/build_data.py
python code/analyze.py
python -m unittest discover -s tests -v
```

To rebuild the HTML as well, install `mistune`, then run:

```sh
python code/build_report.py
```

The data builder makes the small curated dataset explicit and inspectable. It does not download sources, perform OCR, infer missing signs, or translate words. The matching rules are assumptions tested for specificity, not discovered Minoan sound laws.

The inherited 1,019-row screening index has 946 eligible distinct strings under the preserved filter. It includes fragmentary and editorially segmented expressions; a match is only a search lead. Its SHA-256 is recorded in `results/summary.json`, and its inherited provenance is in `data/inherited_index_provenance.json`.

## Contents

- `data/observations.json`: eleven records with access and inference limits. Literature summaries are not independent ancient tokens.
- `data/sources.json`: source authority, URLs and actual access level.
- `results/anchor_specificity.json`: exact, final-vowel-tolerant, and additional-prefix-tolerant comparisons.
- `results/site_confound.json`: observed site/end-sign confounding.
- `results/prediction_ledger.json`: what prospective results would and would not establish.
- `results/claim_ledger.csv`: conclusions and explicit limitations.
- `sources/access_notes.md`: failed access and excluded sources.

No original source photographs, scholarly PDFs, or font files are included. Existing scholarship is credited; publication priority is not claimed for this iteration's checks.
