#!/usr/bin/env python3
"""Audit A410 indexing across two exposed derivative corpora.

This does not edit either input, infer readings, or count placeholder glyphs as
independent primary attestations. Paths can be supplied explicitly for reruns.
"""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen", type=Path, required=True)
    parser.add_argument("--newer", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    old = json.loads(args.frozen.read_text())
    new = json.loads(args.newer.read_text())
    glyph = chr(0x106AA)

    old_literal = []
    old_glyph = []
    old_puko = []
    for key, entry in old.items():
        transliteration = entry.get("transliteratedWords", [])
        if "*410-VS" in transliteration:
            old_literal.append(key)
        if any(glyph in token for token in entry.get("words", [])):
            old_glyph.append({"id": key, "transliteratedWords": transliteration})
        if "PU-KO" in transliteration:
            old_puko.append(key)

    new_glyph = []
    new_puko = []
    for key, entry in new.items():
        if glyph in (entry.get("unicode_text") or ""):
            new_glyph.append({
                "id": key,
                "parent_object": entry.get("parent_object", key),
                "unicode_text": entry.get("unicode_text"),
                "has_typed_A410": any(sign.get("type") == "A410" for sign in (entry.get("signs") or [])),
                "unpublished": entry.get("unpublished", False),
                "rila_note": entry.get("rila", {}).get("unpublished_note"),
            })
        if "pu-ko" in (entry.get("words") or []):
            new_puko.append(key)

    result = {
        "input_provenance": {
            "frozen": {"path": str(args.frozen), "sha256": digest(args.frozen)},
            "newer": {
                "path": str(args.newer), "sha256": digest(args.newer),
                "repository": "https://github.com/Navarre-AI/linear-a",
                "commit": "e4cb48bce98ba9f0979511774b5fa4338e64be35",
            },
        },
        "target": {"unicode": "U+106AA", "glyph": glyph, "frozen_literal": "*410-VS"},
        "frozen_literal_matches": old_literal,
        "frozen_unicode_matches": old_glyph,
        "newer_unicode_matches": new_glyph,
        "newer_raw_record_count": len(new_glyph),
        "newer_unique_parent_ids": sorted(set(x["parent_object"] for x in new_glyph)),
        "ring_placeholders_identical": new["KN Zg 57a"]["unicode_text"] == new["KN Zg 57b"]["unicode_text"],
        "puko_exact_word_matches": {"frozen": old_puko, "newer": new_puko},
        "interpretation_limit": (
            "A literal transliteration query and a Unicode query have different scopes. "
            "The newer three-row index contains two identical explicitly unread ring placeholders "
            "for one carrier. These are not three independent edited A410 attestations. "
            "Neither corpus establishes the material of counted objects or PU-KO scope. "
            "The primary ring overview must be consulted separately."
        ),
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "frozen_literal": old_literal,
        "frozen_unicode": [x["id"] for x in old_glyph],
        "newer_unicode": [x["id"] for x in new_glyph],
        "newer_parent_objects": result["newer_unique_parent_ids"],
        "same_placeholder": result["ring_placeholders_identical"],
        "puko": result["puko_exact_word_matches"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
