#!/usr/bin/env python3
"""Reproduce the Petras/Gournia frozen-index audit without changing inputs.

Usage: python audit_snapshot.py /absolute/path/to/linear-a-open-research
   or: python audit_snapshot.py --corpus data/discovery_snapshot.json
The source edition, physical timing and sign alternatives are human-reviewed
evidence in EVIDENCE_OVERLAY.json; this script does not infer them from glyphs.
"""

import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, nargs="?",
                        help="repository root containing research/campaigns/corpus/discovery_snapshot.json")
    parser.add_argument("--corpus", type=Path,
                        help="explicit discovery snapshot path; alternative to the repository root")
    args = parser.parse_args()
    if (args.repo is None) == (args.corpus is None):
        parser.error("provide either a repository root or --corpus PATH")
    source = (args.corpus.resolve() if args.corpus is not None else
              args.repo.resolve() / "research/campaigns/corpus/discovery_snapshot.json")
    raw = source.read_bytes()
    snapshot = json.loads(raw)
    ids = ["PEZb7", "PEZb8", "PEZg6", "PEWy5", "PEZg5", "GOWc3"]
    rows = {key: snapshot[key] for key in ids}
    wy5 = "".join(rows["PEWy5"]["words"])
    zg5 = "".join(rows["PEZg5"]["words"])
    report = {
        "source": str(source),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "record_count": len(snapshot),
        "selected_records": rows,
        "mechanical_findings": {
            "PE5_unicode_strings_identical_after_concatenation": wy5 == zg5,
            "PE5_shared_unicode_string": wy5 if wy5 == zg5 else None,
            "PE5_alias_established_by_this_computation": False,
            "PEZg6_raw_support": rows["PEZg6"]["support"],
            "PEZg6_first_line_tokens": rows["PEZg6"]["transliteratedWords"][:3],
            "PEZb7_frozen_suffix": rows["PEZb7"]["transliteratedWords"][2:],
            "GOWc3_numeric_token_requires_source_interpretation": rows["GOWc3"]["transliteratedWords"][-1],
        },
        "limits": [
            "Identical serialized text is not an archaeological identity proof.",
            "This code does not adjudicate sign shapes, editorial branches, ancient phonetics or meanings.",
            "Physical observations and their qualifications come from the separately cited original edition.",
            "The frozen input is not modified.",
        ],
    }
    output = Path(__file__).resolve().with_name("SNAPSHOT_AUDIT.json")
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(output), "input_sha256": report["source_sha256"],
                      "records": len(rows), "PE5_serializations_equal": wy5 == zg5}, indent=2))


if __name__ == "__main__":
    main()
