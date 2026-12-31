# Linear A research 055 · 31 December 2026

Start with Linear_A_055.html. It works offline and the main findings remain readable with scripts disabled. To vary the assumptions in the model, use a browser with JavaScript enabled. For a non-mutating reproduction, run `python3 -B check.py` in this directory.

## Decision record

- Retain KU-RO as a local aggregate cue. Retain explicit exceptions. The results do not identify the direction of transfer. Do not equate bare KI with KI-RO by default.
- Reject a literal row-by-row 4 to 1 adjustment of olives by KI-RO on HT 123a. Reject the exact pooled version given shared J, additive EJ, the 25 + H closing and exhaustive KI-RO amounts. Allow the exceptions in formal/REPORT.md. No new fixed fraction values. Do not restore the disputed texts.
- Three historically selected Knossos candidates give one seven-sign map. Their four-word pattern alone permits an entirely different Knossos solution. Keep alternative RI and RA on PH Wa 32 and compare both to the jar. Treat the eight-sign quartet as retrospective recovery.
- Prioritize the disputed J on HT 123a and the putative RI on PH Wa 32 for assessment independent of these calculations. For HT 117a prefer JA as a working variant but retain AB56. Treat I–*301 as a candidate written unit. No new language identification or verb translation.
- Next campaign 056. Preserve the failed predictions. Do not count additional digital editions of the same tablets as new objects. A useful new test would freeze an unseen inscription or a newly published reading before fitting any model.

## Where to look

| Folder | Contents |
|---|---|
| formal/REPORT.md | Method comparison, algebra, exact assumptions, counterexamples and solver status |
| formal/SIGNS.md | Sign identifiability, competing shapes, jar cross-checks, wider searches |
| formal/queries | 425 SMT-LIB instances from run.py and two jar checks from minimal.py |
| formal/matrix.csv | All 384 direction and reading tests. Each ID is also a query filename stem. |
| formal/results.json | Core outcomes, all satisfying assignments and selected irreducible conflicts with deletion witnesses |
| names/ and names/model/ | Physical readings, comparison list, exact mappings and omission tests |
| roles/ | Independent signed-subset tests on totals and comparisons of KI |
| material/ | HT 24 archaeological context, competing allocations, HT 12 check |
| ritual/ and ritual/model/ | Iouktas formula, variants, negative results and segmentation models |
| verify/ | Final-sign tests, hand measurements, TI alternatives, pinned input indexes and earlier 049 comparison methods |
| prior/ | 050 and 051–054 reports and parser for the C049 token projection. Earlier reports refer to code in their original archives. |

**Research lineage.** See [C049](../049/REPORT.md), [C050](../050-054/PRIOR_050.md) and [C051–054](../050-054/REPORT.md). The [repository guide](../README.md) identifies projected inputs and optional source dependencies.

## Reproduction

Run on an extracted working copy. The programs overwrite derived outputs. Reference environment was Python 3.12 with NumPy and the Z3 4.13.3 shared library. The public manifest in the parent directory covers all three campaign folders. Run the checks before regenerating outputs. Different Z3 builds can produce different valid witnesses. If using the core outside this environment install z3-solver with its native library or set Z3_LIB to the full shared-library path. Each individual .smt2 also works as a separate solver input. Python enumeration in names, ritual, roles and material needs only the standard library.

```sh
python3 -B check.py
python3 -B ../build_reader.py
python3 -B formal/run.py
python3 -B formal/minimal.py
python3 -B formal/jar.py
python3 -B formal/topology.py
python3 -B formal/relax.py
python3 -B names/model/check.py
python3 -B names/model/solve.py
python3 -B roles/roles.py
python3 -B material/ht24.py
python3 -B material/ht12.py prior
python3 -B ritual/check.py prior/annotated.jsonl
python3 -B ritual/b_control.py verify/index.json
python3 -B ritual/model/finite.py prior/annotated.jsonl
python3 -B verify/ending.py
python3 -B verify/extras.py
python3 -B verify/hold.py
python3 -B verify/ti.py
python3 -B verify/graphic.py
python3 -B verify/extend.py
```

Run the additional name comparisons and optional source rebuilds as described in their local reports. The mixed and SigLA-only parts of minimal.txt need the same archived corpus.json as names/model/alternate.py. The public four-file Knossos re-extraction and raw PDF measurements need the respective optional inputs described in verify/REPORT.md. The reports include links and the derivative data. No original plate scans are redistributed.

## Data and limitations

The 1,721 entries include sides, overlapping reports, non-tablets and fragments. They are not 1,721 independent complete texts. Digital aliases and gaps can be misleading. Use the readings and alternatives documented in each report. GORILA is Godart and Olivier, Recueil des inscriptions en linéaire A. A sign numbers follow conventional catalogues. The Latin syllables are functional labels. Script, language and individual names are separate issues.

The A inventory derives from the inherited lineara.xyz index (https://github.com/mwenge/lineara.xyz) with editorial checks. Additional comparisons draw on SigLA, E. Salgarella and S. Castellan (https://sigla.phis.me/), and the Navarre-AI/linear-a snapshot listed in verify/previous049.md. The B subsets come from DĀMOS, F. Aurora, University of Oslo (https://damos.hf.uio.no/). Full attribution is in verify/index.json. Changes include type extraction, alignment, filtering, controls and aggregation. Retain CC BY-NC-SA 4.0 for those derived datasets (https://creativecommons.org/licenses/by-nc-sa/4.0/). Separate secondary sources retain their own terms.
