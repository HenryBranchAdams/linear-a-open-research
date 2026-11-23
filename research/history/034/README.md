# Linear A — Iteration 34 checkpoint

Completed 16 October 2026. Start with [REPORT.md](REPORT.md), [NEXT.md](NEXT.md), [current state](context/CURRENT_STATE.md) and [rejected shortcuts](context/DO_NOT_REUSE.md).

The new evidence constrains exact graphic association, broader sign-family association and physical-block grouping. Archival and sealing investigations supply no independently identified action and participant roles.

## Contents

| Location | Purpose |
|---|---|
| `data/discovery_snapshot.json` | Unchanged1,721-record inherited index |
| `data/critical_commodity_contexts.json` | Human-coded original-source witnesses, component uncertainty and block positions |
| `data/scribe_metadata.json`, `data/findspot_metadata.json` | Unchanged33 metadata; full2019 access is recorded separately in the new source branch |
| `code/commodity_context_audit.py` | Exact-adjacency census, family comparison and source-block partition |
| `code/coverage_audit.py` | Existing Anetaki entry/slot inventory |
| `code/update_checkpoint.py` | Append-only cumulative registry reconstruction |
| `code/validate.py`, `code/manifest.py` | Portable release/continuity and digest verification |
| `results/` | Every selected row and omission, all six branches, source-family and block results, coverage inventory |
| `agents/archive_context/` | Authored source/context/component observations and acquisition provenance |
| `agents/role_anchors/` | Authored Phaistos mechanism/reading audit and source ledgers |
| `agents/review/` | Independent reconstruction, scientific review and visual-inspection ledger |
| `sources/` | Additional access/coverage observations and packaging scope |
| `registry/` | 73 claims,22 experiments,55 source/access records; all prior entries unchanged |
| `context/` | Current state plus cumulative history, changes and constraints |
| `history/Linear_A_Iteration_33.zip` | Exact prior checkpoint, preserving its historical chain |

## Verify

Use Python3.10+ and its standard library. From this directory:

```sh
python3 code/manifest.py --check
python3 code/validate.py
```

Validation checks the raw digest and67/18/35 unchanged inherited registry entries, reproduces both small production analyses in temporary output directories, and runs the independent111-check reconstruction. It also checks the embedded prior archive and source-reference consistency. These checks verify preservation and computation; they do not authenticate a source reading, establish a historical identity or certify a decipherment.

To intentionally regenerate the analysis outputs:

```sh
python3 code/commodity_context_audit.py
python3 code/coverage_audit.py
python3 agents/review/verify_results.py
```

To reproduce the cumulative registry from the inherited files and new ledgers, run `python3 code/update_checkpoint.py`. No network or new sampling is required. The declared analysis decision record is `notes/ANALYSIS_PLAN.md`; it distinguishes retrospective selection from the later census-triggered source follow-up.

The root manifest excludes itself and Python bytecode/cache files. Do not regenerate it to hide unexplained differences. It records the exact retained payload, including the prior archive. The33 sampler and earlier computations remain in their original archive;34 does not rerun or extend them.

## Source access and portable limits

New full external publications, complete web pages, downloaded original images, full-text extractions and derived page renders are not redistributed. The retained source ledgers give URLs, printed/PDF-page mappings, hashes, observations and access limits. Any `raw/`, `rendered/`, `text/` or absolute acquisition path in those ledgers names the investigator's research workspace, not a file promised inside this package. See `sources/PACKAGING_SCOPE.md`.

Offline reconstruction consumes the frozen index and explicit human-coded source observations. Reinspection requires the cited editions. GORILA, SigLA and a later discussion can reproduce the same ancient object; their multiple source records are not independent-attestation counts. Previously supplied user checkpoints remain unchanged even when their historical packaging scope differs.

The raw snapshot digest remains `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`. No semantic translation or participant role is written into the data as a fact.
