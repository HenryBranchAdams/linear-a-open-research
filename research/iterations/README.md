# Linear A research through C061

[1 January handoff](reviews/2027-01-01-wrap.md). C062–067 remain open.

**1 January 2027.** The project is seeking a construction whose action and participants can be identified from independent evidence. Linear A remains undeciphered. Begin with [the current assessment](../../CURRENT_STATE.md), [the Z3 workflow](SMT.md) and [the next research brief](../current/CURRENT_RESEARCH_BRIEF.md). The machine-readable handoff is [state.json](state.json).

## Current campaigns

One command in the Python 3.12 environment runs the released suites and all integrated active checks from a clean checkout. Use `python3 -B research/iterations/active.py --all`. Omit `--all` for open work alone. A passing replay does not elevate a working hypothesis. The [00:46 UTC review](reviews/2027-01-01T0046.md) distinguishes decisions and pending work.

| Working record | Principal evidence |
|---|---|
| [C062 · transactions](062/RESUME.md) | [Seal continuity](062/extension/independent/seals/DIE112.md), [Malia](062/extension/independent/seals/MALIA.md), [PA-SE-JA](062/extension/independent/seals/PASEJA.md), [linkage](062/linked/HT.md) |
| [C063 · signs](063/RESUME.md) | [A three-label order at Zakros](063/physical/copy/ORDER.md), [nodule devices](063/physical/MATRIX.md) |
| [C064 · Khania](064/RESUME.md) | [Contact sensitivity](064/challenge/SCALE.md), [dimensions](064/challenge/FACES.md), [writing field](064/challenge/field/FIELD.md), [corrections](064/challenge/revision/ERASURES.md) |
| [C065 · reading](065/RESUME.md) | [HT 95 and HT 86](065/READING.md), [HT 120](065/FRACTIONS.md), [account switch](065/PRODUCTS.md), [competing rates](065/rate_review/REPORT.md), [HT 93 and 102](065/common/REPORT.md) |
| [C066 · ritual setting](066/RESUME.md) | [Surface](066/surfaces/REPORT.md), [Syme](066/surfaces/syme/REPORT.md), [Pylos control](066/surfaces/fr/KEY.md), [Thera](066/surfaces/syme/thera/rim/REPORT.md) |
| [C067 · role changes](067/RESUME.md) | [SE, SI and recurring labels](067/affix/REPORT.md) |

## What changed

| Campaign | What to retain | Where to check |
|---|---|---|
| [049](049/REPORT.md) | A model predicts 38 on KH 7a. Its shared-rate premise faces a counterexample on HT 89. | [Decision log](049/pi/LEDGER.md), [campaign records](049/REGISTRY_APPEND.json), [reader](049/reader/read.py) |
| [050](050-054/PRIOR_050.md) | The conditions needed to single out 38 remain unconfirmed. The surviving work for 050 is the report. | [Later tests](050-054/challenge/REPORT.md) |
| [051–054](050-054/REPORT.md) | Keep 18, 28 and 38 open. Withdraw the previous preference for 38. Preserve B as a variable and treat ⅕ as a working hypothesis. Separate account sections until a common unit and scope are justified. | [Calculations](050-054/README.md), [totals](050-054/totals/REPORT.md), [HT 16](050-054/literature.md) |
| [055](055/README.md) | Test exact row and pooled ratios separately. The reading at the line break changes which models survive. Sign matches remain retrospective. | [Formal results](055/formal/REPORT.md), [sign tests](055/formal/SIGNS.md), [offline report](055/Linear_A_055.html) |
| [056](056/REPORT.md) | The line break alone cannot rescue the fourfold rule under the low-count or shared-tail conditions. The source audit corrects the inherited account of GORILA V. | [Reading](056/evidence/READING.md), [two quotas](056/evidence/QUOTAS.md), [balance models](056/results.json) |
| [057](057/REPORT.md) | A uniform proportional adjustment fails in both directions if the four KI-RO entries total at least six under the stated premises. | [Rate tests](057/prices/results.json), [order tests](057/rank/results.json) |
| [058](058/REPORT.md) | Two Knossos spellings survive the six-group test. The jar comparison requires a decision about prefix length. | [Enumeration and Z3](058/study.py) |
| [059](059/REPORT.md) | Keep 18, 28 and 38. The KH 7 reverse challenges a common rate cap across different sign combinations. | [Boundary and counterexamples](059/results.json) |
| [060](060/REPORT.md) | Outside the selected objects, first-position counts favor the conventional pairing in a two-choice test. The wider control does not single out SU. | [Position profiles](060/profiles.json) |
| [061](061/REPORT.md) | Layout supports a closing field on HT 123a. Fixed rates and a direct total predict different counts at a.4 under the specified premises. Reversal of economic direction preserves all the recorded quantities. | [Evidence](061/evidence/README.md), [bounds](061/RATES.md), [rivals](061/REVIEW.md) |

In progress with preserved predictions · [062 masked administrative readings](062/RESUME.md) · [063 independent sign evidence](063/RESUME.md) · [064 KH 22 edge](064/RESUME.md) · [065 connected reading of HT 95](065/RESUME.md) · [066 ritual objects](066/RESUME.md).

The [C048 release](../campaigns/PUBLIC_RELEASE.md) remains frozen. Its references to the next campaign describe that checkpoint. Follow the later decisions here when a claim has been revised. The current research record is maintained separately from the live site.

## Check a clean checkout

Use Python 3.12 with assertions enabled. From the repository root on Linux or macOS, run the following commands. A compatible installed Z3 shared library also works without pip. Set `Z3_LIB` to its absolute path if needed.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r research/iterations/requirements.txt
python3 -B research/iterations/055/check.py
python3 -B research/iterations/verify.py
python3 -B research/iterations/check_056_060.py
python3 -B scripts/verify-public-research.py
```

The quick C055 check regenerates the model families and replays the archived queries. The C049–055 check includes that test, verifies the 954 entries in [SHA256SUMS](SHA256SUMS), rebuilds the reader, reruns selected C049 and C051–054 calculations, checks derived tables and runs the starter. The [C056–060 verifier](check_056_060.py) checks five individual manifests and replays 247 further queries with 55 reduced conflicts and 365 deletion witnesses. The last command separately checks the older public release through C048. These tests use temporary directories and need no network after dependencies are installed. The reference run used Python 3.12 and the native Z3 4.13.3.0 library. NumPy 2.3.5 was used for optional graphic comparisons.

After installing dependencies, **one command** runs these checks and the additional campaigns through the last registered decision.

```sh
python3 -B research/iterations/replay.py --all
```

Omit `--all` for C061 onward only. C061 verifies 556 related queries, 122 reduced conflicts and 1,324 deletion witnesses. The legacy manifests stay frozen. New completed campaigns carry their own manifests.

## Rebuild and inspect the evidence

For exploratory runs, use a disposable checkout. Some original scripts overwrite derived files. Run `python3 -B research/iterations/build_reader.py` from the root to materialize the three ignored `annotated.jsonl` working inputs. It preserves differing local inputs by stopping. Then try these commands.

```sh
python3 -B research/iterations/049/reader/read.py HT94a
python3 -B research/iterations/049/reader/order.py KH11
python3 -B research/iterations/055/material/ht12.py research/iterations/055/prior
```

The public reader combines the [C047 token overlay](../campaigns/iterations/047/analysis/overlays/working_discovery_snapshot.json) with [C049 metadata](049/reader/metadata.json). Each metadata row contains site, indexed hand, locator, presence of AB28 followed by A301, presence of A520 and short local matches around U+10719. These measurements replace the continuous source copy. The token lists, flags, annotations and locators were checked against all 1,721 original reader records. They include fragments, overlaps, different faces and derivative reports. Count independent objects explicitly.

The original reader file had SHA-256 `830b52d4eb9ad88a28fa940ae3018042e45e7f32a18e618eb9fe9c5b41b3e0ee`. The public projection has SHA-256 `10415d9b857c8852c66da0b8b5136c67b5f3979d6ca93ec41d8918e9f10f4d06`. Public adaptations cover the C049 reader and sign audit, the C051 totals input, the C055 ritual screen and the HT 12 digest check. The numeric conclusions and 427 original solver queries are unchanged.

## Scope and credits

This edition includes authored reports, reviews, models, tables, negative results, source locators and checks. The historical restart notes and verification receipts refer to the original working layout. Those receipts document earlier runs. The public checks above define the reproducible subset. Original nested backups, duplicate earlier state, archive assembly scripts, account identifiers, full scholarly caches, plate images and pixel arrays are excluded.

For direct remeasurement of GORILA I, supply a lawful local copy and follow [the C049 extraction code](049/analysis/extract.py), [additional samples](049/analysis/profile_extract.py) and [C055 measurement notes](055/verify/REPORT.md). Earlier image commitments refer to the corresponding original inputs. Other optional comparisons require the specific secondary corpora described in [the C049 comparison](049/comparison/REPORT.md) and [the C055 name study](055/names/README.md). No original photographs or complete third-party source editions are required for the regression suite.

See [licensing and attribution](../../LICENSES.md) and [the source guide](../current/SOURCE_GUIDE.md). Preserve the attribution and noncommercial share-alike terms of the SigLA and DĀMOS derivatives when reusing data.
