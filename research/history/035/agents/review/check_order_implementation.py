"""Independent graph QA; abstract test graphs are not ancient event reconstructions."""
from __future__ import annotations

import copy
import argparse
import hashlib
import importlib.util
import itertools
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REVIEW = Path(__file__).resolve().parent
ROOT = REVIEW.parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def valid_orders(nodes, edges):
    """Enumeration oracle, independent of the production reachability traversal."""
    results = []
    for order in itertools.permutations(nodes):
        positions = {value: index for index, value in enumerate(order)}
        if all(positions[e["before"]] < positions[e["after"]] for e in edges):
            results.append(positions)
    return results


def oracle_status(orders, before, after):
    allowed = [order[before] < order[after] for order in orders]
    if not any(allowed):
        return "contradicted_by_source_order"
    if all(allowed):
        return "entailed_by_source_order"
    return "compatible_not_entailed"


def run(logical_only=False):
    code_path = ROOT / "code/production_order.py"
    spec_path = ROOT / "data/production_order.json"
    output_path = ROOT / "results/production_order_results.json"
    loader = importlib.util.spec_from_file_location("root_order_reviewed", code_path)
    module = importlib.util.module_from_spec(loader)
    loader.loader.exec_module(module)
    spec = json.loads(spec_path.read_text())
    baseline = copy.deepcopy(spec)
    actual = module.analyze(spec, digest(spec_path))
    assert spec == baseline, "analyze mutated its input"
    assert actual == json.loads(output_path.read_text()), "stored result does not reproduce"

    # Independently transcribed minimal edges from inspected original p219.
    expected_edges = {
        ("incision_ensemble", "paint_application"),
        ("seal_impressions", "paint_application"),
        ("paint_application", "wet_clay_deformation"),
        ("wet_clay_deformation", "firing"),
    }
    assert {(e["before"], e["after"]) for e in spec["mandatory_edges"]} == expected_edges
    assert len({e["id"] for e in spec["mandatory_edges"]}) == len(spec["mandatory_edges"])
    source_record = next(s for s in json.loads((REVIEW / "SOURCES.json").read_text())["sources"] if s["id"] == spec["source"])
    assert source_record["id"] == "REV35-S04" and spec["source_page"] == 219
    if not logical_only:
        assert digest(REVIEW / source_record["local_file"]) == source_record["sha256"]
    assert spec["object"] == "THEZb13"
    assert spec["object_crosswalk"] == {"Akrotiri_inventory": "A8534", "Karnava2018_catalogue": "I2"}
    inherited_digest = json.loads((REVIEW / "THE_Zb13_CRITICAL_OVERLAY.json").read_text())["raw_snapshot_sha256"]
    assert digest(ROOT / "data/discovery_snapshot.json") == inherited_digest
    if not logical_only:
        assert digest(ROOT / "data/discovery_snapshot.json") == digest(ROOT.parent / "iteration34/data/discovery_snapshot.json")

    actual_orders = valid_orders(spec["nodes"], spec["mandatory_edges"])
    for rival in actual["rival_orders"]:
        assert rival["status"] == oracle_status(actual_orders, rival["before"], rival["after"])
    omissions = []
    for result in actual["edge_omission_diagnostics"]:
        reduced = [e for e in spec["mandatory_edges"] if e["id"] != result["omitted_edge"]]
        expected = oracle_status(valid_orders(spec["nodes"], reduced), "firing", "incision_ensemble")
        assert result["postfiring_order"]["status"] == expected
        omissions.append({"omitted_edge": result["omitted_edge"], "verified_status": expected})
    assert module.assess(spec["nodes"], spec["mandatory_edges"], "incision_ensemble", "seal_impressions")["status"] == "compatible_not_entailed"
    assert module.assess(spec["nodes"], spec["mandatory_edges"], "seal_impressions", "incision_ensemble")["status"] == "compatible_not_entailed"
    assert actual["incision_and_stamping"]["interleaving_excluded"] is False
    assert actual["incision_and_stamping"]["number_of_ancient_sequences"] is None
    assert actual["semantic_result"] == {
        "action_meaning": None,
        "participant_role": None,
        "complete_designation_stable": False,
        "quantity_value_assigned": None,
    }
    assert all(actual[key] is False for key in ["statistical_test", "held_out_prediction", "new_ancient_witness"])

    # All directed graphs on four abstract nodes, including cyclic graphs.
    # This checks the algorithm against an independent finite-order definition.
    generic_nodes = ["incision_ensemble", "seal_impressions", "paint_application", "firing"]
    arcs = [(a, b) for a in generic_nodes for b in generic_nodes if a != b]
    graph_count = cyclic_count = pair_checks = 0
    for mask in ([] if logical_only else range(1 << len(arcs))):
        edges = [{"id": str(i), "before": a, "after": b} for i, (a, b) in enumerate(arcs) if mask & (1 << i)]
        orders = valid_orders(generic_nodes, edges)
        test_spec = {**spec, "nodes": generic_nodes, "mandatory_edges": edges}
        if not orders:
            cyclic_count += 1
            try:
                module.analyze(test_spec, "abstract-graph-only")
            except ValueError as exc:
                assert "cycle" in str(exc)
            else:
                raise AssertionError("cyclic graph accepted")
        else:
            for before, after in itertools.product(generic_nodes, repeat=2):
                result = module.assess(generic_nodes, edges, before, after)
                assert result["status"] == oracle_status(orders, before, after)
                pair_checks += 1
        graph_count += 1

    invalid_cases = {
        "duplicate_node": {**spec, "nodes": spec["nodes"] + [spec["nodes"][0]]},
        "unknown_edge_node": {**spec, "mandatory_edges": spec["mandatory_edges"] + [{"id": "invalid", "before": "absent", "after": "firing"}]},
        "self_cycle": {**spec, "mandatory_edges": spec["mandatory_edges"] + [{"id": "invalid", "before": "firing", "after": "firing"}]},
    }
    invalid_rejected = []
    for label, invalid in invalid_cases.items():
        try:
            module.analyze(invalid, "invalid-fixture-only")
        except ValueError:
            invalid_rejected.append(label)
        else:
            raise AssertionError(f"invalid graph accepted: {label}")

    result = {
        "status": "pass",
        "mode": "portable_logical_only" if logical_only else "with_research_inputs",
        "scope": "Implementation/source-mapping QA. Abstract graph enumeration is not a count or probability of ancient event sequences.",
        "code_sha256": digest(code_path),
        "input_sha256": digest(spec_path),
        "stored_output_sha256": digest(output_path),
        "stored_output_reproduced": True,
        "source_page_metadata_verified": True,
        "source_pdf_hash_verified_this_run": not logical_only,
        "prior_snapshot_direct_bytes_checked_this_run": not logical_only,
        "object_crosswalk_verified": True,
        "frozen_snapshot_preserved": True,
        "input_unmodified": True,
        "actual_rivals_match_enumeration_oracle": True,
        "omissions": omissions,
        "semantic_nulls_verified": True,
        "abstract_algorithm_graphs_checked": graph_count if not logical_only else None,
        "abstract_cyclic_graphs_rejected": cyclic_count if not logical_only else None,
        "abstract_pair_assessments_checked": pair_checks if not logical_only else None,
        "invalid_graph_fixtures_rejected": invalid_rejected,
        "skipped_checks": ([
            "Original primary PDF bytes and their hash: research inputs excluded from portable release.",
            "Direct earlier iteration snapshot bytes: portable mode checks the recorded inherited snapshot digest instead.",
            "Broad abstract-graph sweep: already performed and retained in ORDER_IMPLEMENTATION_REVIEW.json.",
        ] if logical_only else []),
        "limits": [
            "Source observations are reviewed archaeologically in the accompanying audit; the code cannot validate their truth.",
            "The source-conditioned ensemble node does not independently date every shallow numerical stroke.",
            "Role compatibility is supplied by the semantic audit, not calculated from graph topology.",
            "No tests infer an action meaning, participant identity, exact quantity or ancient sequence count.",
        ],
    }
    filename = "ORDER_IMPLEMENTATION_REVIEW_LOGICAL_ONLY.json" if logical_only else "ORDER_IMPLEMENTATION_REVIEW.json"
    (REVIEW / filename).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logical-only", action="store_true", help="Portable logical QA; skip unbundled primary PDF and direct previous-tree checks, preserving the earlier with-source result.")
    run(parser.parse_args().logical_only)
