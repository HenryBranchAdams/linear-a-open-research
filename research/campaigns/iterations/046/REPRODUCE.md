# Reproduce C046

## One command

From the complete current research root:

```bash
python3 -I -B iterations/046/reproduce_all.py
```

From the extracted C046-only packet:

```bash
python3 -I -B reproduce_all.py
```

The standard-library program resolves its own directory, verifies the frozen corpus hash, runs four audits in temporary directories, and compares five generated JSON files with their preserved counterparts byte for byte. It prints its receipt to standard output and does not modify the research packet. No network or external Python package is required. The retained receipt is `REPRODUCTION_CHECK.json`.

## What is actually reproduced

| Audit | Computed operations | Human inputs that remain assumptions |
| --- | --- | --- |
| Accounts | Exact SA-RA₂ census, 14 overlay-to-token checks, integer proportionality comparisons, local total residuals and matched-label resource sets | Critical readings, chosen resource-block scope, unit comparability, account model and referent class |
| PA-I-TO | Five declared exact-name comparisons across two dependent indexes, qualifier-field comparison and nominal HT102 sums | Original underdots, geographic identification, commodity carry-forward, restored total and role interpretation |
| A321 | Exact label and Unicode census; accepted/optional and context counts from the overlay; breaks preserved | Source grouping, phonetic function and pictorial identification |
| A646 | Exact token/glyph occurrences and nearby integer entries | Graphic relation to B, material identity, PI's function and sound |

Agreement checks calculations and preservation. It does not constitute source authenticity adjudication, an epigraphic reading, physical autopsy, an archaeological assay, blind validation or proof of ancient meaning.

## Individual commands

Choose an output directory outside the retained packet, then pass its explicit path. For example, from the C046 directory:

```bash
python3 -I -B accounts/account_category_analysis.py \
  --corpus semantics/data/discovery_snapshot.json \
  --overlay accounts/account_source_overlay.json \
  --output /tmp/c046-accounts

python3 -I -B semantics/semantic_anchor_audit.py \
  --frozen semantics/data/discovery_snapshot.json \
  --newer semantics/data/navarre_corpus_e4cb48b.json \
  --overlay semantics/CRITICAL_OVERLAY.json \
  --output /tmp/c046-semantics.json

python3 -I -B anchors/audit_packet.py \
  --corpus semantics/data/discovery_snapshot.json \
  --overlay anchors/READING_OVERLAYS.json \
  --output /tmp/c046-anchors.json

python3 -I -B rootsign/a646_audit.py \
  semantics/data/discovery_snapshot.json /tmp/c046-rootsign.json
```

`anchors/build_packet.py` is retained working provenance. It constructs hand-entered source/object ledgers and contains original workspace paths; it is not the portable audit and is not run by reproduction. Its qualitative model statements must not be mistaken for inferred or statistically validated code outputs.

## Sources and packaging

Small source files and inspected figures are included. Larger complete source books are retained separately and listed, with hashes and persistent references, in `SOURCE_CAPTURE_REFERENCES.json`. Original agent source ledgers may retain acquisition-time absolute paths; that reference file and `SOURCE_INDEX.json` supply the portable current mapping. Reproduction needs only the included index files and overlays.

Original track manifests describe their captured track state. The campaign's `PACKAGE_MANIFEST.json` controls the integrated packet, including final reviews and the central adjudication. The current root's `MANIFEST.json` and `verify.py` control the complete historical checkpoint. Run older campaign verifiers only inside their original snapshots.
