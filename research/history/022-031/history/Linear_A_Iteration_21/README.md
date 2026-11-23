# Linear A — Iteration 21 research packet

Start with `REPORT.md`; continuing agents should then read `context/CURRENT_STATE.md` and `NEXT.md`.

## Reproduce offline

Requires Python 3.10+ standard library. From the packet directory:

```bash
python3 code/run_analysis.py
python3 code/review_checks.py
```

The bundled `data/discovery_snapshot.json` is a frozen factual token/support subset of the public lineara.xyz export. English translations and commentary are excluded. `run_analysis.py` writes exact-rational matches and reading-sensitivity results; `review_checks.py` audits the results and 17 observed incomplete fraction/damage tails. All 20 checks passed at creation.

`code/extract_corpus.js` documents the extraction step. It requires Node.js and the original source file at `sources/LinearAInscriptions.js`, which is not needed for offline analysis. The download URL and source SHA-256 are in `sources/corpus_download.json`; the snapshot's hash is also in `results/results.json`. A changed upstream master file must not silently replace this snapshot.

## Evidence and access

`notes/` contains the independent HT 103, HT 104, KI-RA/KI-RO, HT 34 and computational audits. `sources/` contains provenance and selected image excerpts supporting the primary-edition checks. The excerpts retain their source's rights and are reproduced for this research audit; no new license is granted for third-party material.

Full third-party papers, complete corpus-export code, and temporary download caches are not included. Audit notes refer to the original working caches; use their cited URLs and printed-page locators to reacquire full sources. The packet's selected crops are enough to inspect the key ]8 corrigendum, HT 103/104 normalized account text and HT 34 apparatus. Published-scan inspection is not an autopsy of the tablet.

`results/results.json` separates complete editorial matches from partial-quantity coincidences. `data/claims.json` records the source adjudication that numerical code cannot perform. `MANIFEST.json` records the packaged files' checksums. `context/INPUT_HISTORY.md` identifies the recovered iteration 20 input.

The findings are original research notes and tests. No decipherment, novel translation or independent external peer review is claimed. The independent review was performed by a separate agent within this research run.
