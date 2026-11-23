#!/usr/bin/env python3
"""Merge source-qualified opportunities without changing any observed value.

The component ledgers are the frozen human source judgments. This transformation
normalizes field names and relative locators; it does not infer a quantity,
expected slot, administrative status, event identity, or preservation state.
"""
from pathlib import Path
from collections import Counter
import argparse
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build():
    source_path = ROOT / "source/omission_source_ledger.json"
    roundel_path = ROOT / "roundels/roundel_opportunities.json"
    source = json.loads(source_path.read_text())
    roundels = json.loads(roundel_path.read_text())
    rows = []
    objects = {}
    for key, obj in source["objects"].items():
        new = dict(obj)
        new["source_file"] = "source/" + obj["source_file"]
        new["inspected_plate_files"] = ["source/" + p for p in obj["inspected_plate_files"]]
        new["context_provenance_caution"] = "Source attribution retained; no new archaeological or hand autopsy."
        objects[key] = new
    for row in source["opportunities"]:
        obj = source["objects"][row["physical_object"]]
        source_id = "C047-S11" if obj["edition"].endswith(" I") else "C047-S12"
        rows.append({
            "opportunity_id": "C047-" + row["opportunity_id"],
            "component_ledger": "source/omission_source_ledger.json",
            "component_id": row["opportunity_id"],
            "physical_object": row["physical_object"],
            "face_line_region": row["face_line_region"],
            "document_type": "roundel" if row["physical_object"] == "KHWc2113" else "tablet",
            "site": obj["site"],
            "archaeological_context": obj["archaeological_context"],
            "hand": obj["hand"],
            "context_attribution": obj["contextual_attribution"],
            "expected_element": row["expected_element"],
            "independent_expectation": row["independent_expectation"],
            "eligibility": row["eligibility"],
            "omission_classification": row["omission_classification"],
            "preservation_and_traces": row["preservation_and_traces"],
            "layout_and_space": row["layout_and_space"],
            "designation": row["designation"],
            "observed_commodity": row["observed_commodity"],
            "observed_values": {"transcribed_quantity": row["observed_value"]},
            "inferred_values": row["inferred_value"],
            "assumptions": row["assumptions"],
            "relationship_evidence": row["linked_record_or_construction"],
            "event_identity": "Not independently linked to another administrative event by this ledger.",
            "edition": obj["edition"],
            "reading_alternatives": row["edition_reading_alternatives"],
            "source_ids": [source_id, "C047-S13"],
            "source_url": obj["source_url"],
            "source_locator": row["source_locator"],
            "inspection_status": row["inspection_status"],
            "image_paths": ["source/" + p for p in row["inspected_plate_files"]],
            "competing_explanations": row["competing_explanations"],
            "next_discriminating_observation": row["next_discriminating_observation"],
            "administrative_status_identified": False,
        })
    for row in roundels["rows"]:
        object_id = row["object_id"]
        objects.setdefault(object_id, {
            "physical_object": object_id,
            "document_type": row["document_type"],
            "site": row["site"],
            "archaeological_context": row["archaeological_context"],
            "hand": row["hand"],
            "context_provenance_caution": "See opportunity-specific source locators and reading branches.",
        })
        rows.append({
            "opportunity_id": row["opportunity_id"],
            "component_ledger": "roundels/roundel_opportunities.json",
            "component_id": row["opportunity_id"],
            "physical_object": object_id,
            "face_line_region": row["region"],
            "document_type": row["document_type"],
            "site": row["site"],
            "archaeological_context": row["archaeological_context"],
            "hand": row["hand"],
            "context_attribution": "Published catalogue; see sources and object-specific caveats.",
            "expected_element": row["expected_element"],
            "independent_expectation": row["expectation_basis"],
            "eligibility": row["expectedness"],
            "omission_classification": row["omission_classification"],
            "preservation_and_traces": row["preservation"] + " " + row["traces"],
            "layout_and_space": row["layout"] + " " + row["available_space"],
            "designation": row["surrounding_text"],
            "observed_commodity": row["observed_values"].get("commodity"),
            "observed_values": row["observed_values"],
            "inferred_values": row["inferred_values"],
            "assumptions": row["assumptions"],
            "relationship_evidence": row["relationship_evidence"],
            "related_objects": row["related_objects"],
            "event_identity": row["event_identity"],
            "edition": "Multiple primary publications; see source IDs and locator.",
            "reading_alternatives": row["rivals"],
            "source_ids": row["source_ids"],
            "source_url": None,
            "source_locator": row["source_locator"],
            "inspection_status": row["inspection_status"],
            "image_paths": ["roundels/" + p for p in row["image_paths"]],
            "competing_explanations": row["rivals"],
            "next_discriminating_observation": row["next_discriminating_observation"],
            "administrative_status_identified": False,
            "reason_not_eligible_for_status_test": row["reason_not_eligible"],
        })
    assert len(rows) == len({r["opportunity_id"] for r in rows}) == 90
    assert len(objects) == len({r["physical_object"] for r in rows}) == 36
    for row in rows:
        for relative in row["image_paths"]:
            if not (ROOT / relative).is_file():
                raise FileNotFoundError(relative)
    return {
        "schema_version": "1.0",
        "campaign": 47,
        "date": "2026-11-13",
        "unit": "An element opportunity, written control, or explicit exclusion in a specific construction.",
        "scope": "Curated source-verified families following broad discovery; not a corpus-wide omission sample.",
        "value_semantics": {
            "observed_values": "Transcribed quantities and physically counted features are named separately; null is absent/unresolved data, never an implicit zero or one.",
            "inferred_values": "Conditional quantities require the accompanying assumptions. They are not recorded numerals.",
            "seal_impressions": "A modern count of physical impressions, not a written numeral or an identified commodity amount.",
            "physical_object": "Canonical object identifier for dependence; faces, plates, editions and model branches do not add witnesses.",
        },
        "component_hashes": {"source/omission_source_ledger.json": sha(source_path),
                             "roundels/roundel_opportunities.json": sha(roundel_path)},
        "coverage": {
            "rows": len(rows), "physical_objects": len(objects),
            "tablets": 13, "other_objects": 23,
            "classification_counts": dict(sorted(Counter(r["omission_classification"] for r in rows).items())),
            "strict_intact_expected_obligatory_omission_sample": "No pooled denominator established; expectedness must be assessed per construction.",
        },
        "objects": objects,
        "opportunities": rows,
        "limitations": [
            "Photographs, facsimiles and published autopsy descriptions were inspected; the investigators did not handle the original objects.",
            "Optional features are retained as comparisons, not promoted to obligatory missing slots.",
            "Context and hand attributions are source-dependent and not independent evidence of event identity.",
            "Do not pool these heterogeneous rows into an omission rate, status frequency or significance test.",
        ],
    }


def write(payload, output):
    output.mkdir(parents=True, exist_ok=True)
    (output / "OMISSION_EVIDENCE_LEDGER.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    fields = list(dict.fromkeys(k for row in payload["opportunities"] for k in row))
    with (output / "OMISSION_EVIDENCE_LEDGER.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in payload["opportunities"]:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict,list)) else v for k,v in row.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT)
    args = parser.parse_args()
    data = build()
    write(data, args.output.resolve())
    print(json.dumps(data["coverage"], ensure_ascii=False, indent=2))
