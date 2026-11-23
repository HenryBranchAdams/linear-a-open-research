# Linear A research workspace

**Latest completed work: Iteration 33, 16 October 2026.** No construction yet has independently established action and participant roles.

Read the [Iteration 33 report](iterations/033/Linear_A_Iteration_33_Report.md), [current state](context/CURRENT_STATE.md), [rejected shortcuts](context/DO_NOT_REUSE.md) and [next evidence gates](NEXT.md). The runnable checkpoint is `iterations/033/Linear_A_Iteration_33.zip`.

## What changed in 33

Original GORILA plates and the Muhly–Olivier Syme edition now support a divider at SY Za 2's raw index numeral position. The overlay preserves that correction without altering the index. The original SI–A302 overlap and its removal from a straightened drawing are explicit. On KO Za 1, I-DA-A and I-PI-NA-MA cross physical faces, so physical edges cannot automatically provide linguistic boundaries.

Newly recovered archaeological metadata puts HT 86/95 in the same source-defined Room 7 recovery group. The original hand table assigns HT 86 to Hand 6 HT and leaves HT 95 blank. A new comparison conditioned on room membership and object/label incidence margins retains the known cohort as a distinctive lead. Removing MI-NU-TE produces a four-label tie with HT 85/HT 122 in the two-room pools. No event, direction, historical-person identity or participant role follows.

Independent review reconstructed the data and results with 193 checks. It caught and corrected an investigator's mistaken source-number discrepancy before release. The checkpoint adds preservation and release validation; no sampler-mixing or semantic certainty is claimed.

## Workspace

| Location | Purpose |
|---|---|
| `context/CURRENT_STATE.md` | Current conclusions, qualifications and open gates |
| `context/DO_NOT_REUSE.md` | Rejected shortcuts and reopening conditions |
| `context/RESEARCH_PROTOCOL.md` | Independent reading, identity, role and replication standards |
| `registry/claims.json` | 67 cumulative claims: 62 earlier records unchanged and five additions |
| `registry/experiments.json` | 18 cumulative experiment records, including two in 33 |
| `registry/sources.json` | Source provenance/access; new evidence paths resolve within checkpoint 33 |
| `iterations/033/` | Current report, full checkpoint and fresh-extraction release check |
| `iterations/032/`, `iterations/022-031/` | Previous checkpoints, preserved |
| `iterations/021/`, `iterations/010/`, `corpus/`, `archive/` | Earlier checkpoints and historical originals |

## Resume

Extract the latest archive and read REPORT.md, NEXT.md and the cumulative ledgers. Prioritize a source-checked stock/event or participant-role link. The full 2019 context/hand discussion and original finds documentation are the most concrete remaining account-source gate. Repeating the same cohort, 20:10 arithmetic, alignment grid or physical-boundary count without new evidence is not another discriminating iteration.

```sh
python3 code/manifest.py --check
python3 code/validate.py
```

Python 3.10+ standard library; no network for retained computations. README.md distinguishes offline human-coded observations from original-source reinspection. Newly acquired complete external publications and scans are not redistributed in the current package. Older paths keep their historical checkpoint scope; the root-level historical verifier/manifest are not the current checkpoint verifier.
