# Linear A research continuation: pass 3

Start with **report.html** or **REPORT.md**. No new sentence decipherment is claimed.

This is a selected-data study, not a complete corpus. The main expansion finds `TE-*123` as a rival to the previous `TA-I-*123` restoration. Other tests assess circular-order information, paired quantities, and written-label/seal associations.

## Reproduce

Python 3.10+; standard library only for the analysis:

```sh
python build_data.py
python analyse.py
python -m unittest -v
```

`build_data.py` reads the supplied previous-pass `baseline_evidence.json` and adds source-linked observations. `results.json` and `test_results.txt` are supplied. There are 35 software tests, not 35 confirmed linguistic discoveries.

`render_report.py` is optional and requires `mistune`. It is not needed to read the supplied HTML.

The code does not fetch remote data, execute an AI-generated translation, assign confidence percentages to a decipherment, or silently repair damaged signs or arithmetic discrepancies. Modern English labels in the Explorer are not treated as the ancient words' meanings.

Files labelled as baseline preserve inherited data and source-access notes from the previous pass. See current-pass access notes and the report for what was actually inspected here. No full corpus or font files are included.
