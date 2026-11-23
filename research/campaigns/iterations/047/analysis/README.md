# Campaign 047: omission analysis package

This package reproduces the broad discovery screen, source correction overlays, bounded historical pipeline audit, exact HT89/HT118 constraints, restricted livestock screen, roundel A-initial sensitivity analysis, and C046 dependency check. It uses Python 3.10 or newer and only the standard library; the release was executed with Python 3.12.

**Read `PIPELINE_AND_CONSTRAINT_REPORT.md` for the interpretation and `REPRODUCTION_CHECK.md` for the executed verification.** The broad token screen is a discovery inventory. It is not a count of eligible ancient omissions. The campaign's separately maintained source ledger supplies physical inspection, expected-slot judgments, written controls and exclusions.

## Reproduce everything

From this directory:

```bash
python run_analysis.py --output reproduced
```

The default corpus is the adjacent immutable `inputs/discovery_snapshot.json`. To use the same frozen corpus at another location:

```bash
python run_analysis.py --corpus /path/to/discovery_snapshot.json --output /path/to/new-results
```

The runner verifies the expected frozen SHA256 before analysis and checks that it is unchanged afterward. All generated files go under `--output`; source inputs remain untouched. A supplied corpus must match the recovered C046 corpus for this reproduction, because source-specific correction assertions and the released checks deliberately target that version.

The runner creates `REPRODUCTION_CHECK.json`, `REPRODUCTION_CHECK.md` and `reproduction_logs.json`. All 21 released checks passed. The numerical result in C046 is unchanged when its input-provenance metadata is excluded from the comparison.

## Reproduce individual analyses

Run these from the package directory; each script also accepts absolute paths and works from another current directory.

```bash
python apply_omission_overlays.py --corpus inputs/discovery_snapshot.json --output reproduced/overlays
python screen_omissions.py --corpus inputs/discovery_snapshot.json --output reproduced/screen
python screen_omissions.py --corpus reproduced/overlays/working_discovery_snapshot.json --output reproduced/corrected_screen
python constraint_tests.py --input constraint_inputs.json --output reproduced/constraints
python roundel_initial_test.py --corpus reproduced/overlays/working_discovery_snapshot.json --output reproduced/roundel_initial
python livestock_screen.py --corpus reproduced/overlays/working_discovery_snapshot.json --output reproduced/livestock
python audit_historical_transforms.py --corpus reproduced/overlays/working_discovery_snapshot.json --output reproduced/audit
```

The complete runner additionally invokes the unchanged C046 script bundled in `inputs/c046/`, using its unchanged source overlay, and compares its scientific result to the frozen baseline.

## Main inputs and outputs

| Path | Purpose |
|---|---|
| `inputs/discovery_snapshot.json` | Frozen C046 corpus, copied byte for byte. |
| `inputs/c046/` | Unchanged C046 account script, source overlay and result baseline. |
| `constraint_inputs.json` | Source-qualified HT89 and HT118 observations and explicit assumptions. |
| `inputs/historical_code_provenance.json` | Original archive chain and hashes for three retained historical scripts. |
| `historical_code/archive-10/` | Only `account_scope.py`, `quantitative_events.py`, and `sara_baskets.py`; no whole historical archives copied. |
| `overlays/omission_pipeline_corrections.json` | Five corrections/qualifications and three written-quantity controls against misleading upstream HTML blanks. |
| `overlays/working_discovery_snapshot.json` | Derived corpus with HTWc3024 corrected and explicit preservation/reading metadata. |
| `overlays/roundel_source_aware_inventory.json` | Every roundel index record, provisional object grouping, numerical coverage, and regional classifications where inspected. |
| `screen/` and `corrected_screen/` | Broad raw/corrected inventories, candidate lists, controls, array anomalies, mixed numeric/lexical tokens, and coverage summaries. |
| `constraints/` | All 32 HT89 subsets, units-only sensitivity, and conditional HT118 equations. |
| `roundel_initial/` | All 150 provisional roundel objects and four reading branches; absent designations kept separate from observed non-A initials. |
| `livestock/` | The restricted graphic screen, including its deliberately overinclusive animal-sign candidates and unresolved cases. |
| `audit/` | Bounded transformation audit and HT30 residual search with inferred zero made optional. |
| `c046_dependency_check/` | Recomputed C046 results and machine-readable comparison receipt. |

## Frozen identity and inference safeguards

Frozen corpus SHA256:

`9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`

The source overlay changes a working copy, never the frozen corpus. Unknown quantities remain null or explicit algebraic variables. A modern additive identity, a count of observations, an inferred conditional value and a written numeral are distinct. No blank is assigned zero or one. Fraction signs are retained rather than silently converted to the preferred values of a decipherment model. GO3's separated numeric groups are recognized as numeric information but are not summed to 22.

The broad screen retains 1,721 index records and excludes only the unaligned KNZg57b arrays from token joining. It finds 3,622 lexical token positions and 664 unnumbered labels on numerical records in the corrected working corpus. These positions include headings, context-dependent labels, damaged text, erased text and constructions without an allocated numeral slot. They are not 664 established ancient omissions.

The default object join removes only a final lowercase face letter after a numeral. The resulting 1,600 groups are provisional identifiers, not a complete deduplication of physical objects or administrative events. Roundel records are 151, grouped into 150 provisional objects; GO1's two faces count once in the A-initial test.

## Source authority

Human source judgments are explicit inputs. The code can reproduce their arithmetic and provenance; it cannot validate a reading, establish that a slot was expected, or supply a semantic bridge to an administrative state. Source URLs and printed page locators are in the report and correction ledger. Photographs/facsimiles and the authoritative opportunity ledger are maintained in the campaign's source dossier, alongside this analysis package.
