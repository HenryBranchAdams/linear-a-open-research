# Reproducing the C063 incidence tests

From the repository root under Python 3.12 with assertions enabled, the same native Z3 or Python package as [C055](../../SMT.md), run

```
python3 -B research/iterations/063/incidence/verify.py
```

Optionally append a local path to the pinned DĀMOS v2 input described in [C062](../../062/flocks/PROTOCOL.md) to repeat the two evidence extractions. This optional check compares their full parsed content. No remote calls, network services or private files are required for ordinary replay. The verifier regenerates the two A scans, embedding and spelling comparisons, the reference matrix, summary projections and exact deletion controls. It then rebuilds 71 SMT-LIB cases in a disposable directory, compares each query byte for byte, replays each archived status, verifies rational witnesses and rechecks 16 reduced conflicts with 41 single-deletion witnesses. Z3 4.13.3 gave 38 sat and 33 unsat. A count of satisfying assignments is never a probability.

* [evidence.py](evidence.py) and [remaining.py](remaining.py) extract the 1,258 and 93 registration heads respectively. The scripts reuse the C062 tokenizer, expanding its item vocabulary before selection. The first array is line ordinal, slash position, optional left word position, optional right word position, any earlier upper word. Word arrays contain line ordinal, printed label, token ordinal, identity, flags, first lexical slot, side of a local slash, VIR next and distance to a later clean number. Animal arrays contain line ordinal, label, class, preceding modifier, count and uncertainty codes. A missing count stays null. Extra records include animal positions for evaluating subsequent counts. Positions are zero based, never spatial measurements.
* [incidence.py](incidence.py), [totals.py](totals.py), [morph.py](morph.py) and [remaining.py](remaining.py) generate the Knossos and Pylos comparisons. All linked names and projected numbers are conditional on these tokenizations. The analysis uses the front only for the first size change and amount sums. Word inventories include any side with an unflagged token. Ordinary damaged forms are retained in the underlying evidence. `broken` detects opening evidence, not a certificate of completeness if false. Objects sharing a registered join are checked programmatically. Later unregistered joins require a new audit.
* [aline.py](aline.py), [ritual.py](ritual.py) and [titiku.py](titiku.py) rebuild the 1,721 indexed records via C061 and use exact Unicode sign sequences. Reader newlines are cell divisions in a modern representation. Their use in baseline counts is separate from the physical line references in PASSAGES. An immediate amount means the next token contains an integer or fraction mark in the NI comparison even where that quantity is censored. The tally transfer test separately excludes incomplete amounts from clean direct matches.
* [formal.py](formal.py) generates the three solver archives. Results for the two orientations and exact optima are recomputed on every run. The survey of A spellings and the conditional subset distribution use exhaustive finite calculations. The source observations in the prose require the linked editions and are not automated by a replay.

## Provenance

Derived B fields and comparisons retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), [DĀMOS](https://damos.hf.uio.no), F. Aurora, University of Oslo, pyaegean v2 snapshot 2026-06-11. Credit [SigLA](https://sigla.phis.me/about.html), Ester Salgarella and Simon Castellan, same license for derivatives. The [C049 reader](../../049/reader/README.md) retains the original terms, including [lineara.xyz](https://github.com/mwenge/lineara.xyz), Robert Hogan and the attributed commentary by John Younger. See the [project licenses](../../../../LICENSES.md). Changes are filtered positions, cross-document joins, uncertainty flags, alternation and control counts. No scans or complete third-party edition are included. LiBER images and notes were consulted at their individual record URLs. The public GORILA files I, III and V match [C061](../../061/administration/SOURCES.md). Additional consulted file SHA-256 values follow.

| Source | SHA-256 |
|---|---|
| GORILA IV | `28f5e2fb42492e2b4fc043cb891470bf24e468c6c6df64bbe8e66115108b9ece` |
| Mykenaïka | `e94b2812c5568aafd34863a03fdadd9ae8a7e1499dccc7268910fcbfd2395db0` |
| Valério 2015 | `4c19c09f2ddba6b68f2b94c5ea922393a18a0bd3d6c5a635526672e9c3d0c279` |
| Thomas manuscript | `dd3f7ac1af0fb7cb015ce7bd0d5405a44e85cc7383320635b7e5ccc437e34040` |
