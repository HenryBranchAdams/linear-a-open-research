# Linear A research, round 4

Open `research/report.html` for the report or `research/report.md` for editable text.

## Reproduce

Python 3.10+; analysis uses the standard library only.

```sh
python build_data.py
python analyse.py
python -m unittest -v test_analysis
```

`build_data.py` contains manually curated source-linked observations. It does not download data. `data/evidence.json` is the generated input; `data/record_index.csv` links each core object to its source. `results/results.json` contains the derived results. The HTML renderer uses the optional installed `markdown` package; the analysis does not require it.

## Scope

31 core individual objects, four auxiliary damaged/unassigned/join-sensitive records, and one explicitly aggregate nodule association. Eighteen of 22 attempted plain-number HT roundel paths were retrieved. Failed paths and unresolved alternative filenames are recorded. Not a whole-corpus analysis or new autopsy.

Readings and hand assignments come from published commentary; semantic proposals are not treated as facts. No new English sentence has been deciphered. Twelve software tests check implementation, not linguistic validity. No claim of publication priority is made.

The synthetic graph edge in one unit test is not included in archaeological input data.
