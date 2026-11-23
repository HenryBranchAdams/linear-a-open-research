"""Audit source-conditioned physical orders. No readings or values are fitted."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import deque
from pathlib import Path


def path_between(nodes: list[str], edges: list[dict], start: str, end: str):
    if start not in nodes or end not in nodes:
        raise ValueError("Unknown node")
    adjacency = {node: [] for node in nodes}
    for edge in edges:
        before, after = edge["before"], edge["after"]
        if before not in adjacency or after not in adjacency:
            raise ValueError("Edge refers to an unknown node")
        adjacency[before].append(after)
    queue = deque([(start, [start])])
    seen = {start}
    while queue:
        node, path = queue.popleft()
        for following in sorted(adjacency[node]):
            candidate = path + [following]
            if following == end:
                return candidate
            if following not in seen:
                seen.add(following)
                queue.append((following, candidate))
    return None


def assess(nodes: list[str], edges: list[dict], before: str, after: str):
    conflict_path = path_between(nodes, edges, after, before)
    if before == after or conflict_path:
        return {"status": "contradicted_by_source_order", "opposing_path": conflict_path or [before]}
    implied_path = path_between(nodes, edges, before, after)
    return {
        "status": "entailed_by_source_order" if implied_path else "compatible_not_entailed",
        "supporting_path": implied_path,
    }


def analyze(spec: dict, input_sha256: str):
    nodes, edges = spec["nodes"], spec["mandatory_edges"]
    if len(nodes) != len(set(nodes)):
        raise ValueError("Duplicate node")
    for node in nodes:
        if path_between(nodes, edges, node, node):
            raise ValueError("Source graph contains a directed cycle")
    rivals = []
    for rival in spec["rival_orders"]:
        rivals.append({**rival, **assess(nodes, edges, rival["before"], rival["after"])})
    sensitivities = []
    for omitted in edges:
        reduced = [edge for edge in edges if edge["id"] != omitted["id"]]
        sensitivities.append({
            "omitted_edge": omitted["id"],
            "postfiring_order": assess(nodes, reduced, "firing", "incision_ensemble"),
            "interpretation": "Dependency diagnostic only; removing an encoded observation does not refute that observation.",
        })
    return {
        "schema": "source_conditioned_order_results_v1",
        "experiment_id": spec["experiment_id"],
        "object": spec["object"],
        "input_sha256": input_sha256,
        "source": spec["source"],
        "source_page": spec["source_page"],
        "mandatory_edges": edges,
        "rival_orders": rivals,
        "incision_and_stamping": {
            "incision_before_stamping": assess(nodes, edges, "incision_ensemble", "seal_impressions"),
            "stamping_before_incision": assess(nodes, edges, "seal_impressions", "incision_ensemble"),
            "interleaving_excluded": False,
            "number_of_ancient_sequences": None,
        },
        "edge_omission_diagnostics": sensitivities,
        "semantic_result": spec["semantic_result"],
        "compatible_role_interpretations": spec["compatible_role_interpretations"],
        "limitations": spec["limitations"],
        "statistical_test": False,
        "held_out_prediction": False,
        "new_ancient_witness": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[1]
    parser.add_argument("--root", type=Path, default=root)
    args = parser.parse_args()
    input_path = args.root / "data/production_order.json"
    raw = input_path.read_bytes()
    result = analyze(json.loads(raw), hashlib.sha256(raw).hexdigest())
    output = args.root / "results/production_order_results.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(output), "rival_orders": {r["id"]: r["status"] for r in result["rival_orders"]}, "semantic_result": result["semantic_result"]}))


if __name__ == "__main__":
    main()
