# Reproducing C045

This guide reproduces the four main computations and the supporting frozen-index audit from the files in this campaign. It also explains the separate full-volume search and preservation verifier. The computations check explicit data queries, arithmetic and model assumptions. They do not establish the correctness of an epigraphic reading or an ancient meaning.

## Environment and working directory

Run the commands from the directory containing this file: `Linear_A_Research_Current/iterations/045` in the complete checkpoint, or `Linear_A_Campaign_045` in the standalone campaign archive. Paths below are relative to that directory. The commands use a POSIX shell, `cp`, `mkdir` and `mktemp`, plus Python 3.9 or newer. They were checked with Python 3.12.14.

The four main scripts and `anchors/audit_snapshot.py` use only the Python standard library. They need no network connection, external solver, statistics package or PDF library. The optional full Petras volume search additionally requires PyMuPDF; the acquired run used version 1.26.6.

The input corpora are preserved derivative indexes. Record counts are counts of serialized index records, not counts of independent ancient objects.

| Input | Records | Bytes | SHA-256 |
|---|---:|---:|---|
| `data/discovery_snapshot.json` | 1,721 | 427,041 | `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b` |
| `vessel/navarre-corpus/linear_a/data/corpus.json` | 1,884 | 1,554,764 | `1fc20814f4030f190704dff1d1ab81a25ee2d75dd1658657c8df56e6600524a8` |

The second input is the captured Navarre-AI/linear-a dataset at commit `e4cb48bce98ba9f0979511774b5fa4338e64be35`. Use the included file for this reproduction. Replacing it with a current upstream download changes the experiment and requires a new provenance record. See [the vessel source ledger](vessel/SOURCE_LEDGER.json) and the included [dataset README](vessel/navarre-corpus/README.md).

Check the two inputs before running:

```bash
export PYTHONUTF8=1
python3 - <<'PY'
from pathlib import Path
import hashlib
import json

expected = {
    "data/discovery_snapshot.json": (
        "9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b", 1721
    ),
    "vessel/navarre-corpus/linear_a/data/corpus.json": (
        "1fc20814f4030f190704dff1d1ab81a25ee2d75dd1658657c8df56e6600524a8", 1884
    ),
}
for name, (wanted_hash, wanted_count) in expected.items():
    raw = Path(name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == wanted_hash, name
    assert len(json.loads(raw)) == wanted_count, name
    print("Input matches:", name)
PY
```

## Keep rerun output outside the preserved packet

Three main scripts and both anchor scripts write results beside their own script file. Copy those scripts to a temporary working directory before executing them. The A410 script has an explicit output argument and can run in place. This arrangement preserves the captured outputs and avoids adding unlisted files to the package checked by the root manifest.

```bash
export C045_REPRO
C045_REPRO=$(mktemp -d "${TMPDIR:-/tmp}/linear-a-c045.XXXXXX")
mkdir -p "$C045_REPRO/fractions" "$C045_REPRO/corpus" "$C045_REPRO/vessel" "$C045_REPRO/anchors"
cp fractions/fraction_constraint_audit.py "$C045_REPRO/fractions/"
cp corpus/audit_erasures.py corpus/audit_structures.py "$C045_REPRO/corpus/"
cp anchors/audit_snapshot.py anchors/audit_volume.py "$C045_REPRO/anchors/"
printf 'Reproduction outputs: %s\n' "$C045_REPRO"
```

Use a temporary directory outside `Linear_A_Research_Current` if your environment sets `TMPDIR` inside that tree. Keep the same shell open for the following commands so `C045_REPRO` remains available.

## The four main computations

| Script | Input and arguments | Output | What it computes |
|---|---|---|---|
| `fractions/fraction_constraint_audit.py` | No command-line arguments. Fixed values, 36 H candidates, compounds and constraints are transcribed explicitly in the script. | `fraction_constraint_results.json` beside the script | Exact rational feasibility with eleven other assignments fixed, before and after adding the HT 34 H K constraint. |
| `corpus/audit_erasures.py` | No command-line arguments. Five reconstructed contingency tables are explicit in the script. | `erasure_sensitivity_results.json` beside the script | Two-sided Fisher values for alternative coding rules, plus the stated descriptive paired-face check. |
| `corpus/audit_structures.py` | `--corpus PATH`. Always supply the campaign input explicitly. | `structure_audit_results.json` beside the script | Literal TE tablet-record census, source-overlay arithmetic, and the exposed HT 9 circle-extension sensitivity. |
| `vessel/a410_crosswalk_audit.py` | Required `--frozen PATH`, `--newer PATH`, `--output PATH`. | The supplied output path | A410 literal/Unicode query differences, ring placeholder/parent grouping and exact PU-KO word matches in the two indexes. |

Run them:

```bash
python3 "$C045_REPRO/fractions/fraction_constraint_audit.py" > "$C045_REPRO/fractions/stdout.json"
python3 "$C045_REPRO/corpus/audit_erasures.py" > "$C045_REPRO/corpus/erasures_stdout.json"
python3 "$C045_REPRO/corpus/audit_structures.py" --corpus data/discovery_snapshot.json > "$C045_REPRO/corpus/structures_stdout.json"
python3 vessel/a410_crosswalk_audit.py \
  --frozen data/discovery_snapshot.json \
  --newer vessel/navarre-corpus/linear_a/data/corpus.json \
  --output "$C045_REPRO/vessel/A410_CROSSWALK_RESULT.json" \
  > "$C045_REPRO/vessel/stdout.json"
```

Expected checkpoints, whose qualifications are developed in the linked reports:

- **Fractions:** domain size 36; 21 baseline numeral phrases; H = `1/7` and `1/9` survive the restricted model with H K added. The preferred H = `1/16` violates H > K when K remains `1/10`. This is not a replication of the original optimization or a proof of H's value. See the [charter](fractions/FRACTION_AUDIT_CHARTER.md) and [fraction report](fractions/FRACTION_REPORT.md).
- **Erasures:** the reported 5/6 versus 0/8 table yields `3/1001`; the broad-rule 5/6 versus 2/8 table yields `4/39`. The code calculates these selected tables; it does not observe erasures, repair the sampling design or establish causality. See the [source audit](corpus/ERASURE_SOURCE_AUDIT.md).
- **Structure:** 26 index records have literal TE and `support == "Tablet"`. HT 19's later amounts exceed its first amount under the positive-J and common-scope assumptions. The four-label HT 9 orders conflict under the tested circle model; removing either doubtful group removes that discrimination. See the [structural source audit](corpus/STRUCTURAL_SOURCE_AUDIT.md).
- **A410:** the newer Unicode query returns three records grouped under two parent identifiers. The two ring entries have identical explicitly unread placeholders. Exact PU-KO word queries return HT 31 in each index. None of these counts determines vessel material or PU-KO's meaning. See the [vessel comparison](vessel/VESSEL_COMPARISON.md).

## Supporting Petras/Gournia index audit

The copied `anchors/audit_snapshot.py` accepts an explicit corpus input:

```bash
python3 "$C045_REPRO/anchors/audit_snapshot.py" --corpus data/discovery_snapshot.json > "$C045_REPRO/anchors/snapshot_stdout.json"
```

It selects six frozen records and checks the concatenated PE Wy 5 / PE Zg 5 Unicode strings, among other literal fields. Matching strings do not establish an archaeological alias. The script does not infer firing time, sign identity, support material or denotation from images; the source-based assessment is in the [anchor research notes](anchors/RESEARCH_NOTES.md) and [evidence overlay](anchors/EVIDENCE_OVERLAY.json).

**Portability-only change in this canonical copy:** `--corpus PATH` was added without changing the calculations. The prior positional repository-root form remains accepted: `python3 audit_snapshot.py /path/to/linear-a-open-research`. Supply exactly one of these input forms. New output records the resolved path actually read in its `source` field. The acquired `anchors/SNAPSHOT_AUDIT.json` remains unchanged and retains its historical source label. Both input forms were checked against the same frozen bytes and produced identical computational results.

## Compare rerun results with the captures

The fraction and erasure outputs matched the captured files byte for byte in the verification run. The structural, A410 and anchor outputs include location metadata, which can change when the packet moves. The comparison below ignores only those documented path fields and compares every remaining JSON value, including input hashes and all scientific qualifications.

```bash
python3 - <<'PY'
from pathlib import Path
import copy
import json
import os

rerun = Path(os.environ["C045_REPRO"])
files = [
    "fractions/fraction_constraint_results.json",
    "corpus/erasure_sensitivity_results.json",
    "corpus/structure_audit_results.json",
    "vessel/A410_CROSSWALK_RESULT.json",
    "anchors/SNAPSHOT_AUDIT.json",
]

def comparable(name, payload):
    value = copy.deepcopy(payload)
    if name == "corpus/structure_audit_results.json":
        value.pop("corpus_path")
    if name == "vessel/A410_CROSSWALK_RESULT.json":
        for layer in ("frozen", "newer"):
            value["input_provenance"][layer].pop("path")
    if name == "anchors/SNAPSHOT_AUDIT.json":
        value.pop("source")
    return value

for name in files:
    captured = json.loads(Path(name).read_text(encoding="utf-8"))
    reproduced = json.loads((rerun / name).read_text(encoding="utf-8"))
    assert comparable(name, captured) == comparable(name, reproduced), name
    print("Computational result matches:", name)
PY
```

## Full source books and the optional volume search

Selected inspected source-page images are included in `anchors/sources`, `corpus/sources`, `fractions/sources` and `vessel`. The full Petras 2012 volume and GORILA I and V PDFs are retained separately. [SOURCE_CAPTURE_REFERENCES.json](SOURCE_CAPTURE_REFERENCES.json) records their exact filenames, sizes, hashes and saved-file references. They are not dependencies of the five computations above.

To repeat the full Petras text-layer search, obtain the retained `Petras2012.pdf` through that reference and put it outside the preserved tree, for example at `$C045_REPRO/Petras2012.pdf`. Check its SHA-256 against `SOURCE_CAPTURE_REFERENCES.json`. Then run the copied script with the explicit PDF path; its default path is not populated in the portable packet.

```bash
python3 -m venv "$C045_REPRO/pdf-env"
"$C045_REPRO/pdf-env/bin/python" -m pip install PyMuPDF==1.26.6
"$C045_REPRO/pdf-env/bin/python" "$C045_REPRO/anchors/audit_volume.py" "$C045_REPRO/Petras2012.pdf" > "$C045_REPRO/anchors/volume_stdout.json"
```

The output is `$C045_REPRO/anchors/VOLUME_JOIN_AUDIT.json`. The script searches the embedded text/OCR layer for five declared identifier/context patterns. Its `context_passages_read`, narrative `result` and `limits` fields preserve the human inspection record; executing the script does not perform that reading again. An OCR non-match is not proof that an object or substantive relationship is absent. Rechecking the archaeological conclusion requires reading the cited passages and relevant images, including the qualifications on inscription a's apparent post-firing date.

## Preservation verification is a separate check

When working inside the complete current research tree, run its current verifier from this campaign directory:

```bash
python3 ../../verify.py --root ../..
```

That verifier checks file hashes, inherited bytes, registry consistency, evidence-file joins and navigation against the complete package. It does not establish source authenticity, read signs, reproduce an autopsy, validate a chemical assay or test an ancient meaning. A standalone C045 folder lacks the surrounding tree needed for this check. The copy in `inherited_state/verify.py` documents the through-C044 state and must not be substituted for the current root verifier. Do not use `--skip-manifest` as a final preservation result.

## Remaining portability and interpretation limits

- `audit_structures.py` retains a historical default corpus location. The explicit `--corpus data/discovery_snapshot.json` command above avoids that location. Its recorded `control_path` is also a historical label; the recovered control is included at `fractions/historical_round3_control`. The computation does not read that label as a path.
- Scripts that write beside themselves have no output-directory argument. The temporary-copy workflow avoids overwriting captures without changing those scripts.
- The A410 script's repository commit label is fixed to the captured input and its ring comparison expects the captured record keys. It is a reproduction script for this dataset version, not a general validator of arbitrary future releases.
- Several numerical premises are manually transcribed from the sources or exposed candidate analyses. Rerunning code checks their consequences. Source reading, editorial alternatives, object identity, material comparison and semantic interpretation remain separately reviewable judgments.
- The figures retain the inspected evidence available for this campaign. An unacquired figure, unread source or missing exact object-to-content link is not supplied by a successful script run. The source ledgers and [cross-track review](vessel/CROSS_TRACK_REVIEW.md) preserve those boundaries.
