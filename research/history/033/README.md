# Linear A — Iteration 33 checkpoint

Completed 16 October 2026. Start with [REPORT.md](REPORT.md), then [NEXT.md](NEXT.md), [current state](context/CURRENT_STATE.md) and [do-not-reuse constraints](context/DO_NOT_REUSE.md).

The original ritual editions resolve the SY Za 2 numeral conflict and supply a physical-boundary control. The known HT 86/95 cohort remains distinctive in a new source-defined room comparison. No action and participant roles are independently established.

## Contents

| Location | Purpose |
|---|---|
| `data/discovery_snapshot.json` | Exact inherited 1,721-record discovery index |
| `data/critical_overlays_33.json` | Explicit source correction and unresolved sign/function fields |
| `data/source_observations.json` | Human-coded original-source observations, including KO sign/face map |
| `data/findspot_metadata.json`, `data/scribe_metadata.json` | Source-versioned room and hand metadata |
| `code/` | New boundary/context analyses, append-only registry builder, verification and manifest utility |
| `results/` | Complete pair tables, coverage, diagnostic chains and boundary result |
| `agents/` | Final source/account audits, discriminator frame and independent review/verifier |
| `sources/` | Exact publication locators, access limits, acquisition digests and bounded search log |
| `registry/` | 67 cumulative claims, 18 experiments, 35 source records; all prior records preserved |
| `context/` | Current conclusions plus cumulative history and constraints |
| `history/Linear_A_Iteration_32.zip` | Exact previous checkpoint, including its historical campaign archive |

## Verify the retained result

From this directory, with Python 3.10 or later:

```sh
python3 code/manifest.py --check
python3 code/validate.py
```

All computational dependencies are in Python's standard library. Validation independently reconstructs the extracted rows, twelve pool/sensitivity branches, every pair comparison, ranks and diagnostic histogram arithmetic. It reruns the small boundary calculation and checks preservation of prior register entries. It does not rerun the expensive Markov chains or claim to prove their mixing.

To regenerate production outputs with the retained seeds and default sample counts:

```sh
python3 code/boundary_audit.py
python3 code/cohort_context.py
python3 code/validate.py
```

`cohort_context.py --samples N` deliberately changes the diagnostic output; use the default 2,000 to reproduce the released design. A manifest difference after intentional edits or different settings is expected. Do not regenerate the release manifest to conceal an unexplained difference.

## Source access and portable scope

Newly acquired full journal files, publisher page images, derived page renders and complete web pages are not redistributed here. The source ledgers retain URLs, printed-page mappings, digests and access limits. `local`, `raw`, `rendered` and acquisition filenames in those historical ledgers refer to the investigators' execution workspace, not a promise that the source copies are inside this package. They are identified through `sources/PACKAGING_SCOPE.md`.

Offline computation consumes explicitly human-coded source observations and the frozen index. Source-level reinspection requires the cited publications. It does not require accepting any proposed translation. The independent review describes which images were inspected and which checks reconstruct data or arithmetic.

The previous user checkpoint is preserved as an unchanged historical archive, with its original contents. Older claim and source paths keep the scope of the archives named in those records. Full earlier environments are reached through that archive chain; they are not silently promoted to newly reviewed evidence. Files directly under `history/` are convenience copies for the present checks.

The frozen index hash is `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`. A hash establishes byte continuity, not reading accuracy. The source and semantic limitations are part of the result.
