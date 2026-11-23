#!/usr/bin/env python3
"""Reproduce C046's SA-RA2 census and selected account-model comparisons.

The critical overlay is an explicit human source judgment. This program verifies
its selected frozen-token correspondences and computes the stated consequences;
it does not infer archaeological scope, classify a word as a name, or translate it.
Only integer quantities enter the decisive comparisons.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path

TARGET = "SA-RA₂"
IGNORED = {"\n", "𐄁"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def meaningful(tokens):
    return [t for t in tokens if t not in IGNORED]


def object_id(record: str) -> str:
    # Used only for the exact target's HT tablet IDs, not as a corpus-wide joiner.
    return re.sub(r"[ab]$", "", record)


def value_dict(block):
    return {r["resource"]: Fraction(r["value"]) for r in block["resources"] if "value" in r}


def rational(n: Fraction):
    return str(n.numerator) if n.denominator == 1 else f"{n.numerator}/{n.denominator}"


def block_slice(corpus, block):
    tokens = corpus[block["record"]]["transliteratedWords"]
    start = tokens.index(block["label"])
    stop = tokens.index(block["stop_before"], start + 1) if block["stop_before"] else len(tokens)
    return meaningful(tokens[start:stop]), start, stop


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--corpus", type=Path, required=True)
    ap.add_argument("--overlay", type=Path, default=Path(__file__).with_name("account_source_overlay.json"))
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    corpus = json.loads(args.corpus.read_text())
    overlay = json.loads(args.overlay.read_text())
    args.output.mkdir(parents=True, exist_ok=True)

    records = {k: v for k, v in corpus.items() if TARGET in v.get("transliteratedWords", [])}
    census = []
    for rid, rec in records.items():
        tokens = rec["transliteratedWords"]
        positions = [i for i, t in enumerate(tokens) if t == TARGET]
        for i in positions:
            after = meaningful(tokens[i + 1:])
            census.append({
                "record": rid,
                "object": object_id(rid),
                "support": rec.get("support"),
                "token_index": i,
                "next_nonseparator_token": after[0] if after else None,
                "an_integer_token_precedes": any(re.fullmatch(r"\d+", t) for t in tokens[:i]),
                "KU-RO_before": "KU-RO" in tokens[:i],
                "KU-RO_after": "KU-RO" in tokens[i + 1:],
                "KI-RO_before": "KI-RO" in tokens[:i],
                "KI-RO_after": "KI-RO" in tokens[i + 1:],
            })

    # The complete records are retained, not only concordance snippets.
    extraction = {
        "corpus_sha256": sha256(args.corpus),
        "target": TARGET,
        "selection": "exact list-token equality, not substring/phonetic normalization",
        "records": records,
    }
    (args.output / "sara_exact_contexts.json").write_text(json.dumps(extraction, ensure_ascii=False, indent=2) + "\n")

    blocks = {b["id"]: b for b in overlay["blocks"]}
    checks = []
    for bid, block in blocks.items():
        section, start, stop = block_slice(corpus, block)
        resource_checks = []
        for resource in block["resources"]:
            label = resource["resource"]
            assert label in section, (bid, label, "resource missing")
            j = section.index(label)
            if "value" in resource:
                assert section[j + 1] == resource["value"], (bid, label, resource["value"], section[j + 1])
            resource_checks.append({"resource": label, "source_selected_value": resource.get("value"), "frozen_correspondence": True})
        if "untyped_count" in block:
            assert section[1] == block["untyped_count"], (bid, section)
        checks.append({"block": bid, "start_token": start, "stop_token": stop, "resources": resource_checks})

    ratio_tests = []
    for spec in overlay["fixed_vector_discriminators"]:
        left, right = value_dict(blocks[spec["left"]]), value_dict(blocks[spec["right"]])
        dimensions = spec["resources"]
        scales = {d: right[d] / left[d] for d in dimensions}
        proportional = len(set(scales.values())) == 1
        cross_products = []
        for a, b in itertools.combinations(dimensions, 2):
            x, y = left[a] * right[b], left[b] * right[a]
            cross_products.append({"dimensions": [a, b], "left_a_times_right_b": rational(x), "left_b_times_right_a": rational(y), "equal": x == y})
        ratio_tests.append({
            "left": spec["left"], "right": spec["right"],
            "left_vector": {d: rational(left[d]) for d in dimensions},
            "right_vector": {d: rational(right[d]) for d in dimensions},
            "required_right_over_left_scales": {d: rational(v) for d, v in scales.items()},
            "proportional": proportional, "cross_products": cross_products,
            "limits": "Applies to the proposed multiresource scope and constant per-resource written units. It is not a proof against variable bundles or alternative units/scopes.",
        })

    total_spec = overlay["enclosing_total_case"]
    purported = value_dict(blocks[total_spec["total_block"]])
    totals = []
    for resource in total_spec["matched_resources"]:
        listed = []
        for bid in total_spec["subsequent_blocks"]:
            vals = value_dict(blocks[bid])
            if resource in vals:
                listed.append({"block": bid, "value": rational(vals[resource])})
        lower_bound = sum((Fraction(x["value"]) for x in listed), Fraction())
        top = purported[resource]
        totals.append({
            "resource": resource,
            "purported_total_or_bound": rational(top),
            "later_explicit_positive_entries": listed,
            "later_lower_bound": rational(lower_bound),
            "total_minus_later_lower_bound": rational(top - lower_bound),
            "negative_residual": top < lower_bound,
            "single_later_entry_exceeds": any(Fraction(x["value"]) > top for x in listed),
        })

    controls = []
    for spec in overlay["within_object_controls"]:
        left, right = blocks[spec["left"]], blocks[spec["right"]]
        a = [r["resource"] for r in left["resources"]]
        b = [r["resource"] for r in right["resources"]]
        assert object_id(left["record"]) == object_id(right["record"])
        assert left["label"] == right["label"] == spec["label"]
        controls.append({
            "label": spec["label"],
            "object": object_id(left["record"]),
            "left": left["id"], "right": right["id"],
            "left_exact_resource_sequence": a,
            "right_exact_resource_sequence": b,
            "same_exact_resource_set": set(a) == set(b),
            "same_first_resource": a[0] == b[0],
            "intersecting_exact_resources": sorted(set(a) & set(b)),
            "shared_written_outer_opening": meaningful(corpus[left["record"]]["transliteratedWords"])[0] == meaningful(corpus[right["record"]]["transliteratedWords"])[0] == "A-SI-JA-KA",
            "historical_referent_identity_established": False,
        })

    # Explicit construction of both surviving latent readings from the same data.
    # Every resource tuple can be indexed by the word as an account holder or as
    # an abstract account category, without changing a single observed quantity.
    tuples = []
    for block in overlay["blocks"]:
        if block["label"] != TARGET:
            continue
        for item in block["resources"]:
            tuples.append({"block": block["id"], "written_label": TARGET, "resource": item["resource"], "quantity": item.get("value", item.get("source_fraction"))})
    constructions = {
        "name_account_model": {"latent_interpretation": "persistent named/person/place/institutional account", "observed_tuples": tuples},
        "abstract_category_model": {"latent_interpretation": "abstract accounting category qualified by local context", "observed_tuples": tuples},
        "observed_tuples_identical": True,
        "inference": "The selected quantities and block memberships alone cannot choose between these constructions. This is a sufficiency/non-identifiability demonstration, not a probabilistic model fit or a proof that every possible future observation is nondiagnostic.",
    }

    ht11 = meaningful(corpus["HT11b"]["transliteratedWords"])
    conversion = {
        "frozen_contains_SA_RA2": TARGET in ht11,
        "frozen_contains_RU_RA2": "RU-RA₂" in ht11,
        "frozen_contains_integer20": "20" in ht11,
        "known_KA_entries": [40, 30, 50, 30, 30],
        "KA_entries_sum": sum([40, 30, 50, 30, 30]),
        "conditional_180_divided_by_assumed20": "9",
        "condition_supported_in_frozen_reading": False,
        "source_note": overlay["HT11b_conversion_check"],
    }

    results = {
        "schema": "C046-account-category-results-v1",
        "inputs": {"corpus_file": args.corpus.name, "corpus_sha256": sha256(args.corpus), "overlay_file": args.overlay.name, "overlay_sha256": sha256(args.overlay)},
        "scope": "descriptive corpus census plus retrospective source-selected model comparisons; no blind validation or inferential p-values",
        "exact_census": {
            "corpus_record_count": len(corpus),
            "occurrences": len(census), "face_records": len(records),
            "objects": len(set(x["object"] for x in census)),
            "next_token_counts": dict(Counter(x["next_nonseparator_token"] if x["next_nonseparator_token"] is not None else "<end>" for x in census)),
            "integer_precedes_count": sum(x["an_integer_token_precedes"] for x in census),
            "KU_RO_before_records": [x["record"] for x in census if x["KU-RO_before"]],
            "KU_RO_after_records": [x["record"] for x in census if x["KU-RO_after"]],
            "KI_RO_after_records": [x["record"] for x in census if x["KI-RO_after"]],
            "records": census,
            "warning": "Immediate adjacency and line breaks are frozen-index features; do not identify semantic scope automatically.",
        },
        "overlay_frozen_correspondence_checks": checks,
        "fixed_proportional_basket_tests": ratio_tests,
        "enclosing_total_same_face_test": {"assumptions": total_spec["assumptions"], "dimensions": totals, "closed_total_or_bound_compatible": not any(x["negative_residual"] for x in totals), "surviving_alternative": total_spec["surviving_alternative"]},
        "same_object_exact_label_controls": controls,
        "surviving_account_interpretations": constructions,
        "alternative_scopes": overlay["alternative_scope_trials"],
        "HT11b_conversion": conversion,
        "strongest_supported_function": "SA-RA2 is a recurrent resource-account designation in the selected accounting syntax, including local peer blocks and different following resource families. This does not identify a particular person, place, institution, abstract category, transfer direction or lexical meaning.",
        "mission_action_and_participant_roles_met": False,
        "scholarship_priority_claim": False,
    }
    (args.output / "account_category_results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "exact_occurrences": len(census), "objects": len(set(x["object"] for x in census)),
        "overlay_blocks_verified_against_frozen_tokens": len(checks),
        "integer_basket_tests": len(ratio_tests), "proportional_tests": sum(x["proportional"] for x in ratio_tests),
        "HT28b_negative_residual_resources": [x["resource"] for x in totals if x["negative_residual"]],
        "same_object_control_labels": [x["label"] for x in controls],
        "category_vs_named_account_discriminated": False,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
