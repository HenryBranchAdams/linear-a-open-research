# Exact test of six proposed shared spellings

**The constraint with the most leverage is whether an entire candidate spelling occurs in both scripts.** If six published Knossos candidates all have exact counterparts in this particular Linear A index, just two sign maps fit. They agree on eight conventional correspondences. If even one unspecified candidate is optional, no sign assignment holds across every fit. That is the limit of this calculation.

## Inputs and assumptions

The six Cretan candidates are the Knossos entries in [V. Petrakis, “Writing the wanax”, pp. 121–122, n. 279–286](https://gredos.usal.es/bitstream/handle/10366/133950/Writing_the_wanax_Spelling_peculiarities.pdf?isAllowed=y&sequence=1#page=61). I use the 09–05–28–57 reading specified in note 281. The seventh comparison, I-JA-TE at Pylos, is a mainland case Petrakis doubts. I reserve it for a stress test. The 46 Knossos place spellings used for controls come from [O. Mouthuy, Table 24](https://pul.uclouvain.be/html/WYSIWYGfiles/files/109736-PUL-Deprez-AEGIS31-C1-INT-C4.pdf#page=197). See the parent dossier for extraction and limitations.

Treat each of the 12 B sign labels as a variable whose value is a Linear A glyph. Distinct variables take distinct values. Within each B word, its assigned sequence must equal one whole indexed A type of the same length, preserving order. All six words must match simultaneously. The broad inventory contains 446 types, of which 254 triples and 119 quadruples can enter this search. No location, object class, frequency, sign value, or proposed A pairing selects a solution. We compare against conventional sign labels afterward.

**Selection matters.** Petrakis chose the examples because they already look alike under the conventional chart. The smaller subsets below emerged while analyzing those examples. The test answers a conditional question about the structure of known correspondences. It cannot demonstrate eight new sounds, infer exact pronunciations, or validate a translation.

## The smallest useful reconstruction

Remove HT 97 and HT 120 entirely, including reverse faces. Search for just three spellings among the 443 remaining index types. These demands have one solution.

| Linear B form | A sign numbers forced by the three demands | A record(s) recovered |
|---|---|---|
| SE-TO-I-JA | 09 05 28 57 | PR Za 1 |
| DA-I-PI-TA | 01 28 39 59 | ZA 8.5, ZA 10a.4–5 |
| I-TA-JA | 28 59 57 | HT 28a.6 |

Consequently, a fourth candidate PA-I-TO must end in **28 05**. Reopening the full index yields only one three-sign type with that ending, **03 28 05**, on two separate objects. The first sign was free until the fourth target and the evidence were brought together. The suffix prediction is retrospective. It is unusually vulnerable to reading quality on both the query and the answer.

A different order of joining constraints gives 239 possible assignments for PA-I-TO alone, 21 after SE-TO-I-JA, 48 after DA-I-PI-TA, then one after I-TA-JA. New variables account for the increase. The sole four-word map forces DA, PI and TA in addition to the first pair's PA, I, TO, SE and JA. Supplying the first five conventional mappings explicitly leaves the same two final solutions as supplying nothing. Independent brute-force check.py never opens the sign-value chart.

## What the remaining two names cannot settle

| B word | Chart-consistent assignment | Competing assignment, shown with conventional labels |
|---|---|---|
| SU-KI-RI-TA | SU-KI-RI-TA on PH Wa 32 | A-RI-NI-TA on HT 25a and ZA 8 |
| KI-DA-RO | KI-DA-RO on HT 117a | RI-DA-U on LACH Za 1 |

The competitor changes SU, KI, RI and RO. It uses the same A sign at the two required KI positions. Requiring tablet attestations for all three putative personal names removes that competitor because LACH Za 1 is a stone vessel in the index. That extra assumption would amount to using object class to choose a preferred result. Keeping PH Wa 32 as RA in position three leaves the same eight fixed signs but no solution agreeing fully with the chart.

## Stress tests

- **Editorial evidence.** In the project scans I checked [HT 28a.6](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=89), [HT 117a.9](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=233), [ZA 8.5](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=190) and [ZA 10a.4–5](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=194). The target groups are printed without the underdots that appear in the HT 97 and 120 triples. The two ZA online index links are off by a page relative to the scans. See the parent dossier for the [Prassa surface](https://www.andrewklong.com/ArianaLinearAProject/img/pr-za-1-photograph.jpg) and [PH disagreement](https://lineara.eu/documents/PH-Wa-32/).
- **Damaged HT positions.** Allowing any of the 100 indexed glyphs at the impaired positions on HT 97a (last) and HT 120 (last two) leaves two maps, whether either group or both are available. This asks only that a compatible completion exist. It does not require both tablets to bear the same group. Dropping both, or dropping PR Za 1, leaves zero fits to all six demands.
- **Unlocated error.** Permit one arbitrary position anywhere among the 21 B sign occurrences to impose no constraint on that token. The surviving assignments across cases have no common mapping. Merely ignoring the final TA of DA-I-PI-TA already gives three projected solutions with no forced assignment. The code counts projected assignments, omitting a variable if its only occurrence was masked. Distinct words may coincide at the wildcard stage.
- **Relax distinctness.** Allow one pair of B signs to share an A glyph. Only the RO/TA merger among 66 possible pairs admits a further fit. The two original maps and this third map still agree on the same eight signs.
- **Unknown bad target.** Fit any five of the six. No assignment survives across every fit. In particular dropping DA-I-PI-TA alone leaves 57 maps and none of the eight correspondences forced.
- **External spellings as controls.** Replacing one target at a time with any other same-length candidate from the B place list outside that target set gives the following counts on the full A index. These are dependent perturbations, not significance tests. Some replacements may themselves be genuine names.

| Retrospective set | Substitutions | At least one map | Exactly one | One or two |
|---|---:|---:|---:|---:|
| Three | 57 | 56 | 1 | 1 |
| Four | 86 | 82 | 4 | 6 |
| Six | 126 | 106 | 2 | 6 |

Replacing SE-TO-I-JA by KU-TA-I-TO in the three-word set also gives a unique solution, with two conventional chart disagreements. The doubtful mainland I-JA-TE would appear to “force” TE if added as a seventh target. This illustrates the danger of deriving a mapping from an unverified match.

## Reproduction

Run these standard-library commands from this directory. core.py reads the accompanying parent-folder inputs. solve.py regenerates all TSVs here and holdouts.json.

```sh
python3 -B check.py
python3 -B solve.py
```

check.txt and run.txt contain the expected console output. The check joins every tuple by explicit equality and uniqueness. The main solver indexes partial words, next branching on the one with fewest matching strings. Each branch is retained exactly when all previously bound symbols agree, the equality pattern within the word matches, and every new sign is distinct from old ones. Induction over assigned words gives exhaustive coverage.

In holdouts.json, fitting removes each target and all objects carrying its conventional form from the broad index. The stored outputs are possible full words once the whole inventory is reopened. A sole output after reopening can follow from imposing all six demands. Only positions identical across the five-target fits count as predictions before reopening.

An optional segmentation check uses the project's 045 snapshot of [Navarre-AI/linear-a](https://github.com/Navarre-AI/linear-a), at iterations/045/vessel/navarre-corpus/linear_a/data/corpus.json. Run `python3 -B alternate.py /path/to/corpus.json`. The file hash and output are in alternate.txt. Its merged layer has 457 simple three- and four-token strings after filtering punctuation, again producing two maps with the same eight forced signs. The SigLA-only portion produces none and lacks PR Za 1. The merged sources overlap the original index.
