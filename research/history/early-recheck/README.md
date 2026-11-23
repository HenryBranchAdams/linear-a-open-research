# Linear A targeted recheck

Start with **REPORT.md**. The outcome is a source-linked set of tests and tentative grammatical hypotheses, not a validated decipherment.

Files:
- `evidence.json`: manually curated excerpts, source URLs, and preserved/doubtful/restored/gap annotations.
- `analyse.py`: standard-library Python analysis; no network needed.
- `results.json`: actual output from the analysis.
- `test_analysis.py`: nine implementation checks. These are not linguistic validation.
- `build_data.py`: reconstructs the curated JSON, not an automated corpus downloader.
- `REPORT.md`: findings, limits, and source references.
- `SHA256SUMS.txt`: hashes for the included files, excluding itself.

Run from this directory:

```sh
python analyse.py
python -m unittest -v test_analysis.py
```

Date: 2026-09-04. The corpus is a purposive sample; no whole-corpus word counts, blind held-out evaluation, or language-family identification are claimed.
