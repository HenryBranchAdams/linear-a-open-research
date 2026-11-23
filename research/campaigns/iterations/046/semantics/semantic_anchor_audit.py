#!/usr/bin/env python3
"""C046: exposed fixed-name census and exact bookkeeping of declared overlays.

This code does not read ancient signs, identify places, or infer transaction roles.
It keeps all source-dependent interpretation in CRITICAL_OVERLAY.json.
"""
import argparse
import hashlib
import json
from pathlib import Path


def read(path):
    raw = path.read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def run(args):
    frozen, frozen_hash = read(args.frozen)
    newer, newer_hash = read(args.newer)
    overlay, overlay_hash = read(args.overlay)
    rows = []
    for name in overlay["external_name_set"]:
        target = name["linear_b_spelling"]
        old_matches = []
        for key, record in frozen.items():
            for i, token in enumerate(record.get("transliteratedWords", [])):
                if token == target.upper():
                    old_matches.append({"record": key, "token_index": i,
                                        "following_tokens": record["transliteratedWords"][i+1:i+4]})
        new_matches = [key for key, record in newer.items()
                       if target in (record.get("words") or [])]
        rows.append({"place_comparator": name["place"], "exact_target": target,
                     "frozen_matches": old_matches, "newer_word_matches": new_matches})

    target_rows = []
    for record in overlay["records"]:
        old = frozen[record["id"]]
        new = newer["HT " + record["id"][2:]]
        positions = set(record["modern_derivative_sign_positions"])
        signs = [s for s in new["signs"] if s["n"] in positions]
        assert [s["type"] for s in signs] == record["accepted_graph_sequence"], record["id"]
        target_rows.append({
            "record": record["id"], "carrier": record["carrier"],
            "frozen_literal_present": "PA-I-TO" in old["transliteratedWords"],
            "accepted_graph_sequence": record["accepted_graph_sequence"],
            "GORILA_doubtful_components": record["primary_edition_doubtful_components"],
            "newer_selected_signs": signs,
            "all_newer_selected_signs_marked_certain": all(s["certain"] for s in signs),
            "qualifier_free_under_GORILA": not record["primary_edition_doubtful_components"],
            "quantity": record["quantity"],
            "explicit_local_commodity": record["adjacent_commodity_sign_between_label_and_quantity"],
        })

    control = overlay["HT102_scope_control"]
    marked = sum(control["nominal_amounts_with_explicit_grain_compounds"])
    unmarked = sum(control["nominal_amounts_without_explicit_grain_compounds"])
    result = {
        "scope": "Retrospective diagnostic; exact-token comparisons and declared source-overlay arithmetic only.",
        "input_sha256": {"frozen": frozen_hash, "newer": newer_hash, "overlay": overlay_hash},
        "index_records": {"frozen": len(frozen), "newer": len(newer)},
        "five_external_name_comparisons": rows,
        "reading_sensitivity": {
            "accepted_PA_I_TO_carriers": len(target_rows),
            "fully_qualifier_free_PA_I_TO_carriers_under_GORILA": sum(x["qualifier_free_under_GORILA"] for x in target_rows),
            "newer_all_three_marked_certain_carriers": sum(x["all_newer_selected_signs_marked_certain"] for x in target_rows),
            "meaning": "Accepted-reading and stricter no-doubt branches, not a probability or rejection of the accepted reading.",
            "records": target_rows,
        },
        "local_account_construction": {
            "observed_entries": [{"record": x["record"], "designation": "PA-I-TO (source-qualified)",
                                  "amount": "6" if x["record"] == "HT97a" else "3+D"}
                                 for x in target_rows],
            "independent_meaning_input": "If the designation refers to Phaistos or a Phaistos-related account, these are place-associated quantities.",
            "semantic_consequence_of_place_identification": "The amounts would belong to a place-associated account or resource, rather than enumerating the unique place itself. This is an interpretation of the accepted referent, not an additional independent test or a refutation of personal-name accounts.",
            "role_models_not_distinguished_by_these_fields": ["source-associated account", "destination-associated account", "stock-location account", "responsible establishment or administrator"],
        },
        "HT102_conditional_scope_calculation": {
            "explicit_grain_nominal_subtotal": marked,
            "unmarked_nominal_subtotal": unmarked,
            "nominal_full_sum": marked + unmarked,
            "equals_Uchitel_restored_1070_ignoring_unresolved_tail": marked + unmarked == 1070,
            "does_not_equal_preserved_1060_prefix_as_complete_total": marked + unmarked != 1060,
            "with_unknown_positive_tail_x": "full sum = 1070+x; restored1070 would omit x",
            "limit": control["semantic_limit"],
        },
        "not_claimed": ["new or independent ancient witnesses from derivative rows", "complete corpus absence", "original reading validation by software", "exact fractionD value", "geographic identity from token equality alone", "place-class homogeneity of every co-listed entry", "source or destination role", "held-out validation or discovery priority"],
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "targets": len(rows),
                      "reading_branches": {k: v for k, v in result["reading_sensitivity"].items() if isinstance(v, int)},
                      "nominal_HT102_sum": marked + unmarked}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen", type=Path, required=True)
    parser.add_argument("--newer", type=Path, required=True)
    parser.add_argument("--overlay", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    run(parser.parse_args())
