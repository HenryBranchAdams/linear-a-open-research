"""Check preserved inputs, authored references and reproducible Iteration35 results."""
import argparse
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate(root):
    checks = []

    def check(name, condition):
        checks.append({"check": name, "passed": bool(condition)})

    def read(name):
        return json.loads((root / name).read_text())

    snapshot = (root / "data/discovery_snapshot.json").read_bytes()
    raw = json.loads(snapshot)
    check("unchanged1721_record_snapshot", len(raw) == 1721 and digest(snapshot) == "9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b")
    previous = read("history/previous_checkpoint.json")
    prior_zip = (root / previous["path"]).read_bytes()
    check("exact_previous_archive", len(prior_zip) == previous["bytes"] and digest(prior_zip) == previous["sha256"] == "60e6c45832030ae400304adf794243283623457d9c541897f923d93f03d0d43c")
    with zipfile.ZipFile(root / previous["path"]) as z:
        prior_snapshot = z.read("Linear_A_Iteration_34/data/discovery_snapshot.json")
        check("embedded_prior_snapshot_identical", prior_snapshot == snapshot)
        for name in ("claims", "experiments", "sources"):
            embedded = json.loads(z.read(f"Linear_A_Iteration_34/registry/{name}.json"))
            check(f"prior_{name}_matches_embedded_archive", embedded == read(f"history/iteration34_{name}.json"))
    claims = read("registry/claims.json")["claims"]
    experiments = read("registry/experiments.json")
    sources = read("registry/sources.json")
    rows_by_kind = {"claims": claims, "experiments": experiments, "sources": sources}
    prior_counts = {"claims": 73, "experiments": 22, "sources": 55}
    for name, rows in rows_by_kind.items():
        old = read(f"history/iteration34_{name}.json")
        if name == "claims":
            old = old["claims"]
        check(f"{name}_prefix_unchanged", len(old) == prior_counts[name] and rows[:len(old)] == old)
        ids = [row["id"] for row in rows]
        check(f"{name}_unique_ids", len(ids) == len(set(ids)))
    summary = read("results/registry_summary.json")
    check("registry_summary_counts", summary["current"] == {name: len(rows) for name, rows in rows_by_kind.items()})
    all_ids = {row["id"] for rows in rows_by_kind.values() for row in rows}
    for claim in claims[73:]:
        check(claim["id"] + "_dependencies", all(dep in all_ids for dep in claim["dependencies"]))
        paths = [claim["evidence_path"]] + claim.get("additional_evidence_paths", [])
        check(claim["id"] + "_evidence_paths", all((root / name).is_file() for name in paths))
        check(claim["id"] + "_roles_unassigned", claim["action_meaning"] is None and claim["participant_role"] is None)
    overlay = read("agents/review/THE_Zb13_CRITICAL_OVERLAY.json")
    check("critical_overlay_preserves_raw_jar_entry", overlay["raw_entry_verbatim"] == raw["THEZb13"] and overlay["raw_entry_mutated"] is False)
    spec_bytes = (root / "data/production_order.json").read_bytes()
    spec = json.loads(spec_bytes)
    module_spec = importlib.util.spec_from_file_location("production_order", root / "code/production_order.py")
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    expected = module.analyze(spec, digest(spec_bytes))
    result = read("results/production_order_results.json")
    check("production_order_output_reproduces", result == expected)
    check("timing_result_scope", result["rival_orders"][0]["status"] == "contradicted_by_source_order" and not result["held_out_prediction"] and result["semantic_result"]["participant_role"] is None)
    comparison = read("data/conditional_device_sign.json")
    full = sorted({row["class"] for row in comparison["rows"]})
    reduced = sorted({row["class"] for row in comparison["rows"] if row["object"] != comparison["exclude_qualified_third_impression"]["excluded"]})
    check("conditional_device_classes", full == comparison["full_retained_packet"]["classes"] and reduced == comparison["exclude_qualified_third_impression"]["classes"])
    check("conditional_device_omission", (len(full) == 1) == comparison["full_retained_packet"]["model_compatible"] and (len(reduced) == 1) == comparison["exclude_qualified_third_impression"]["model_compatible"])
    check("conditional_device_roles_unassigned", all(comparison[key] is None for key in ("action_meaning", "participant_role", "number_of_people", "event_direction")))
    check("protocol_unchanged", (root / "context/RESEARCH_PROTOCOL.md").read_bytes() == (root / "history/iteration34_RESEARCH_PROTOCOL.md").read_bytes())
    for name in ("DO_NOT_REUSE", "HISTORY", "CHANGELOG"):
        check(name + "_historical_prefix_preserved", (root / f"context/{name}.md").read_bytes().startswith((root / f"history/iteration34_{name}.md").read_bytes()))
    implementation = read("agents/review/ORDER_IMPLEMENTATION_REVIEW.json")
    check("independent_implementation_review_current", implementation["status"] == "pass" and implementation["code_sha256"] == digest((root / "code/production_order.py").read_bytes()) and implementation["input_sha256"] == digest(spec_bytes))
    result = {"status": "pass" if all(item["passed"] for item in checks) else "fail", "checks_passed": sum(item["passed"] for item in checks), "checks_total": len(checks), "checks": checks, "scope": "Artifact preservation, authored dependency resolution and calculation reproduction. No archaeological, linguistic or participant-role proof."}
    (root / "results/validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("status", "checks_passed", "checks_total")}))
    if result["status"] != "pass":
        raise SystemExit("Validation failed: " + ", ".join(item["check"] for item in checks if not item["passed"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    validate(parser.parse_args().root)
