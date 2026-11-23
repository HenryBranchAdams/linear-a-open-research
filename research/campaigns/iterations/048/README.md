# Reproducing Campaign 048

Read REPORT.md first. This standalone evidence package adds Campaign 048 to the Campaign 047 scientific baseline. It includes research notes, code and outputs. It does not repackage the source plates or museum scan.

## Run

With Python 3, run the following from this directory. A successful comparison prints nothing.

```bash
python3 analysis/check.py | diff - analysis/results.json
python3 analysis/check_overlay.py | diff - analysis/overlays.json
```

To verify the 1,721-record census and input lineage, pass the path of Campaign 047’s `analysis/inputs/discovery_snapshot.json` after `analysis/check_overlay.py`. The script checks the frozen SHA-256, the selected tokens and both exact ME-ZA attestations. The checked-in excerpts support the local edition overlay without changing the baseline.

The main check enumerates HT 89 subsets, ZA 15 wine allocations and the 18 possible positions of ME-ZA with the other ranks held fixed. It also evaluates the HT 94, HT 100, KH 6 and roundel numerical controls. results.json includes every exact ZA 15 allocation and the first error tolerance that permits each HT 89 exclusion. Source reading, common-unit hypotheses and same-event assumptions require separate evaluation.

The optional KH 6 graphic audit takes a separately obtained rendering of GORILA III printed p. 26. The command, scale and dependencies are in analysis/kh6_strokes.py. Compare its output with analysis/kh6_strokes.csv. notes/ki describes independent examination of the HT 118 mesh and how to repeat it using the source institution’s material.

## Independent checks and disagreements

- HT 89 was assessed using the photograph, facsimile, normalized copy, final editorial table and corrigenda. A second reader separately checked the six-stroke interpretation and the sensitivity calculation. The dot placement alone does not establish six individually secure strokes. The lower bound depends on accepting the upper two rows in the facsimile.
- HT 94a supplied the observed one-unit discrepancy. Transferring it to HT 89 is a sensitivity test. The independent review distinguished a single one-unit allowance from combining a unit-reading error and a separate balancing error.
- ZA 15 was checked against the original plates and independent enumeration. The known KA-DI sign conflict and two-block proposal are attributed in the report. ZA 5a breaks after the visible SA-MI-DA-E sequence. Treating the complete word as certain would overstate the roster argument.
- The roundel, livestock and KI comparisons were investigated separately. Read the qualifications in the notes. Rotating a digital object supplies different observations of the same artifact and does not add an independent event.
- No new multi-object proof of status, translation, participant role or economic direction is assigned. Past claims not dependent on these new readings retain their previous scope.
