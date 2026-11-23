# Linear A research workspace

**Latest completed work: iterations 22–31, 15 October 2026.** No sentence has independently established action and participant roles.

Read [the campaign report](iterations/022-031/Linear_A_Iterations_22_31_Report.md), then [current state](context/CURRENT_STATE.md) and [rejected shortcuts](context/DO_NOT_REUSE.md). The runnable checkpoint is `iterations/022-031/Linear_A_Research_Iterations_22_31.zip`.

| Location | Purpose |
|---|---|
| `context/CURRENT_STATE.md` | Current findings, qualifications and open evidence gates |
| `context/DO_NOT_REUSE.md` | Earlier and new rejected shortcuts; reopening conditions |
| `context/RESEARCH_PROTOCOL.md` | Independent reading, identity, role and replication standards |
| `registry/claims.json` | 59 cumulative records: original44 preserved,15 later additions |
| `registry/experiments.json` | Historical five plus ten new executed cycles |
| `registry/sources.json` | Source access and current per-iteration provenance pointers |
| `iterations/022-031/` | Campaign report and complete runnable run archive |
| `iterations/021/` | Immediate predecessor checkpoint, preserved |
| `iterations/010/`, `corpus/`, `archive/` | Earlier structured workspace and original historical bundles |

## Resume

1. Read the current state, forbidden shortcuts and latest report; extract the current archive.
2. Inspect the existing claim and experiment records before choosing work. HT86/95 and its mixed differences are prior work.
3. Identify new evidence or a materially different test that could distinguish rival meanings. Similar English renderings do not count.
4. Retain raw data, use named source overlays, and keep person/place type, individual identity, numerical structure and transaction roles separate.
5. Update this entry point, current state, claim/experiment registers and dated history together.

## Reproduce the latest run

Inside `Linear_A_Iterations_22_31` after extracting the archive:

```sh
python3 code/run_all.py
python3 code/validate_campaign.py --rerun
```

Python3.10+ standard library only. No network access is needed for the retained calculations. Source acquisition is documented separately. Review checks validate computation and data handling, not language decipherment.

The root-level historical `verify.py` and `MANIFEST.json` describe the iteration10 workspace; they are not the new campaign verifier or manifest. Each later checkpoint has its own manifest. Older archives remain unchanged and are not all duplicated inside the new run package.
