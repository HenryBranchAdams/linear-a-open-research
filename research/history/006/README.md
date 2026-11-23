# Linear A research, Round 6

Open `research/report.html` for the standalone report, or `research/REPORT.md` for plain text.

## Main result

The specified screen finds five apparent prefix–ending rectangles (three distinct four-form sets) in an inherited 946-label filtered index. None is fully supported by the selected occurrence-level source audit. A mask of three fragment/face-segment labels removes all five. This is not an emendation of the whole corpus or proof that Linear A lacks morphology.

The proposed KU-MI-NA incidence table requires at least two additional observed cells to close a 2×2 rectangle. The code enumerates the three minimum sets. This criterion is conditional and is not the only possible evidence for real morphology.

QE, ME and SE comparisons are checked against selected published readings. KA-PA / KA-PA-QE and RU-MA-TA / RU-MA-TA-SE survive at the level of complete edited strings; neither is translated.

**No new English sentence, verb meaning or participant role is established. Publication priority for the exact checks has not been established.**

## Reproduce offline

Requires Python 3.10+; the substantive analysis and tests use the standard library only.

```sh
python code/reproduce.py
```

This recreates the JSON/CSV results and runs 24 implementation tests. It does not download a corpus, perform OCR, infer sound values, or generate English translations. Tests validate code behavior, not a decipherment.

`code/build_data.py` records the manually curated observations. `code/build_report.py` can regenerate the report using the optional `mistune` package. It is not needed to reproduce the research calculations.

## Files

- `data/screening_index.csv`: inherited manually materialized 1,019-label discovery index; not a critical corpus or byte-exact upstream copy.
- `data/index_provenance.json`: original materialization and normalization notes.
- `data/observations.json`: 29 views/observations on 18 document identifiers. Joined and split views are not independent attestations.
- `data/reading_variants.json`: older versus modern analyses; identifier equivalence is explicitly unverified.
- `data/grid_boundary_audit.json`: three labels whose audited citations do not establish the complete forms used in the grids.
- `data/sources.json`: source titles, locators, URLs and access qualifications.
- `results/`: enumerated candidates, sensitivity tests, source-audit decisions, completion sets and claim ledger.
- `tests/`: software controls, including an artificial fragment-induced grid.
- `research/`: report and report template.

All word positions in JSON are zero-based. A quantity-reading doubt is not automatically a word-reading doubt. A preserved face continuation is not a restoration. Search coverage is bounded by the supplied index and parameters; source-audit coverage is narrower.

The ancient sign strings and quantities are research data with source attribution. The index derives from the `mwenge/lineara.xyz` Linear A Explorer resources, with transcriptions and commentary credited to John G. Younger and their cited editions. SigLA is credited to Ester Salgarella and Simon Castellan. No source photographs, facsimiles, PDF articles, or fonts are redistributed. No new license for upstream materials is asserted.
