# Reproduce Campaign 047

## Complete check

Requirements: Python3.10 or newer, plus `lxml==6.1.1` for the frozen HTML table screen. The corpus analysis, exact arithmetic, roundel models and Linear B ablation use only the Python standard library. The release was executed with Python3.12. No network access or credentials are required for reproduction.

From this directory, or by supplying the script's absolute path:

```bash
python reproduce_all.py
```

The script copies the needed package into a temporary directory, regenerates outputs, compares them with the released JSON/CSV, validates source-image locators and source IDs, and prints a deterministic JSON receipt. The source package is not written. [REPRODUCTION_CHECK.json](REPRODUCTION_CHECK.json) is the released receipt. All source and code hashes are additionally covered by the package manifest and the full-current root manifest.

The complete check includes:

* Broad raw and source-corrected corpus screens, all numerical-link corrections, roundel grouping, four A-initial reading branches, and restricted livestock discovery.
* All 32 HT89 subsets, the units-only sensitivity, HT118 scope/summary alternatives and prior HT30 residual-search relaxation.
* A rerun of the unchanged C046 account script and a comparison of its scientific JSON excluding input-provenance metadata.
* Archived Younger table screens and reconstruction of the source opportunity ledger from explicit human judgments.
* Roundel fraction alternatives and two different histories with identical surviving HT3024 observations.
* Retrospective PY Ma123 ablation and independently authored challenger calculations.
* A merged 90-row,36-object ledger, its CSV, and all source-access references.

The 21 internal checks in [analysis/REPRODUCTION_CHECK.json](analysis/REPRODUCTION_CHECK.json) are retained separately. The outer receipt counts output comparisons and integration checks; neither count is a number of independent ancient tests.

## Inspect and rerun individual components

```bash
python analysis/run_analysis.py --output /path/to/new-results
python roundels/roundel_model_test.py
```

The analysis runner leaves its source inputs untouched and writes under the requested output directory. The roundel model prints JSON without modifying files. The source, comparator, source-index and ledger builders regenerate their adjacent outputs when run directly; use `reproduce_all.py` for a read-only comparison.

Component documentation:

* [analysis/README.md](analysis/README.md)
* [analysis/PIPELINE_AND_CONSTRAINT_REPORT.md](analysis/PIPELINE_AND_CONSTRAINT_REPORT.md)
* [source/SOURCE_INSPECTION.md](source/SOURCE_INSPECTION.md)
* [roundels/ROUNDEL_DOSSIER.md](roundels/ROUNDEL_DOSSIER.md)
* [comparanda/COMPARANDA_AND_METHOD.md](comparanda/COMPARANDA_AND_METHOD.md)

## Frozen inputs, source authority and portability

The included discovery corpus has SHA256 `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`. The derived working corpus has SHA256 `85c4486ee9410617504c2c1411cdc6bddd8c2e676ce491b82fe2f84453762ed0`. The latter is an overlay product and never replaces the former.

GORILA I and III inputs were recovered from existing project source captures and copied byte for byte. Newly consulted full publications are located through [SOURCE_INDEX.json](SOURCE_INDEX.json); selected published plates, figures and page images needed to inspect the decisive observations are included. Failed download responses are not represented as valid publications. [SOURCE_CAPTURE_REFERENCES.json](SOURCE_CAPTURE_REFERENCES.json) distinguishes retained files from external full sources.

The scripts use package-relative paths. Their source judgements—including the edition's units7, erased HT86b, the HT3024 numeral6 and the rim/face distinctions—are explicit fixtures. Reproducing those fixtures proves computational consistency, not that an original reading is correct. No computation selects an administrative meaning from the surviving rival models.

## Full-project preservation check

In the complete current checkpoint, run:

```bash
python verify.py
```

This additionally checks the historical archive anchors, exact scientific record-object bytes, every C046 evidence file, registry references, current navigation, declared reproduction outputs and full manifest. The C047-only archive is independently reproducible but does not duplicate the entire earlier project history.
