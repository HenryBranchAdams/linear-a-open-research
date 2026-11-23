# Linear A research note 05

**Result:** a candidate KU-MI-NA family across three complete edited expressions; a broader screen of the earlier NA contrast; and a source-sensitive demonstration of TI segmentation ambiguity. No new English sentence or securely deciphered morpheme is claimed.

Open `research/report.html` in a browser. It is self-contained except for external source links.

## Reproduce offline

Python 3.10+; standard library only for the research calculations.

```sh
python code/reproduce.py
python -m unittest discover -s tests -v
python code/build_report.py
```

The build runs on the supplied, manually materialized and curated data. It does not download current corpus files or certify the source transcriptions. The first command rebuilds all scientific output JSON/CSV files. The report builder regenerates the HTML and claim ledger. Existing test/reproduction logs document the actual session; rerun tests to obtain a fresh log.

## Files

- `data/screening_index.csv`: all 1,019 materialized entries of a derivative network-label index. NOT a critical corpus. Some entries are damaged fragments represented without brackets in the original index.
- `data/index_provenance.json`: source blob, manual-transcription method and exclusions.
- `data/critical_records.json`: 25 selected records or portions of records, including independent fields for uncertainty, restoration, boundaries, quantities and segmentation.
- `data/sources.json`: source and access ledger.
- `results/distinct_pairs.csv`: 289 one-sign-difference candidate pairs.
- `results/screened_pairs.csv`: 297 alignments; repeated signs can yield more than one alignment for a pair.
- `results/na_candidate_ledger.csv`: 12 NA pairs; nine remain index-only.
- `results/mixed_edge_cores.json`: post-hoc exploratory core search, not a statistical significance test.
- `results/threshold_sensitivity.json`: sensitivity to core-length and number-of-form thresholds.
- `results/kumina_family_audit.json`: three complete edited expressions and a separate fragmentary occurrence; explicit nulls for unsupported meanings and roles.
- `results/ht104_segmentation_models.json`: identical sign streams/arithmetic under two published segmentation alternatives.
- `results/claim_ledger.csv`: observation versus inference versus rejected claim.

## Essential limitations

No original facsimile was successfully inspected in this pass. Roman-letter values are conventional readings, not certified pronunciations. A complete edited expression means its consulted transcription lacks the relevant damage flags; it is not an independent epigraphic certification. CAP is a conventional goat-logogram identification. Seal-impression counts are not automatically counts of animals. Software test success is not linguistic validation.

The KU-MI-NA comparison has earlier semantic proposals, including Nagy's “cumin”; these are acknowledged and not adopted as established readings. No claim of publication priority is made. Prediction strings are not attested in this index and are not reconstructed text.

Prepared 2026-09-06 in this conversation.
