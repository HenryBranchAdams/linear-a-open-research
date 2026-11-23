# Linear A — runnable research campaign22–31

Read REPORT.md, context/CURRENT_STATE.md and NEXT.md. completion.json lists all ten cycles, dependencies, methods and outputs. registry/ retains cumulative claims and experiments; history/ retains the full21 packet and the pre-campaign canonical context. This is complete for the new run, not a copy of every older project archive.

## Reproduce offline

Requires Python3.10 or newer and its standard library. From this directory:

```sh
python3 code/run_all.py
python3 code/validate_campaign.py --rerun
```

Each script writes its numerical JSON outputs; independent checks and clean-directory reproduction are recorded in results/validation.json and notes/INDEPENDENT_REVIEW.md. The entity null simulations may take longer than the deterministic arithmetic. No online service is required. `code/update_context.py` regenerates the cumulative machine registers from the preserved pre-campaign files; it does not write externally.

The raw discovery corpus never changes. Source corrections live in data/source_corrections.json and per-cycle overlays. Not every exploratory result globally applies every overlay; each report names its exact branch. Original source photographs/drawings retain their rights and attribution. SigLA drawings retain CC BY-NC-SA4.0; no blanket new license is asserted for third-party material. Full scholarly articles have not been repackaged.

No successful computational check establishes a translation. No action-and-participant sentence is claimed. For precise source access and remaining uncertainty, consult the individual cycle reports.
