# Linear A — iteration 7

Start with `research/report.html` (self-contained, browser-readable) or
`research/REPORT.md`. This is an exploratory, dated research record, not a
verified decipherment. No sentence with independently supported action and
participant roles has yet been translated in this iteration.

## Reproduce

From this directory, with Python 3.10 or later:

```sh
python code/reproduce.py
```

This rebuilds the curated JSON, runs the bounded screens and writes result JSON,
then runs the software tests. It does not require network access or third-party
packages. Optional presentation regeneration:

```sh
python code/reproduce.py --render
```

The optional rendering step needs `mistune`; the complete HTML and Markdown
reports are already included. Report prose is the dated research snapshot and
must be reviewed if input evidence or parameters are changed.

## Contents and limits

`data/screening_index.csv` is the inherited manually materialized 1,019-row index.
See `data/index_provenance.json`; its 946 eligible distinct sign strings are not
946 proven, fully preserved words. `data/observations.json` contains 35 selected
observation rows across 22 document identifiers, with word-boundary, sign and
quantity uncertainty represented separately. `data/sources.json` preserves source
URLs and access qualifications.

`results/final_cv_pairs.json` and `three_corner_candidates.json` expose all
candidates under the principal rules. `sensitivity.json` varies those rules.
`tana_family.json` records the conditional missing string, the site confound, and
the externally reported third ending. Conceptual role countermodels are explicitly
qualitative, not probabilities. `claim_ledger.csv` separates claims, limitations
and discriminating evidence. `sources/access_notes.md` records failures and
source dependence.

No source image, full-text modern PDF, or font is bundled. Ancient inscription
excerpts are attributed to the consulted scholarship. Copied commentary and
repository derivatives are not counted as independent ancient witnesses.
