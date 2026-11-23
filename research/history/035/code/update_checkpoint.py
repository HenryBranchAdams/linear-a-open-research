"""Append authored Iteration35 records without modifying inherited registry entries."""
import argparse
import copy
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def update(root):
    updates = read(root / "data/iteration_updates.json")
    prior_claims = read(root / "history/iteration34_claims.json")
    prior_experiments = read(root / "history/iteration34_experiments.json")
    prior_sources = read(root / "history/iteration34_sources.json")
    claims = copy.deepcopy(prior_claims)
    claims["updated_date"] = updates["updated_date"]
    for item in updates["claims"]:
        claims["claims"].append({
            "iteration": 35,
            "updated_date": updates["updated_date"],
            "campaign_archive": "iterations/035/Linear_A_Iteration_35.zip",
            "archive_path_resolution": "New paths relative to the iteration35 archive root; inherited paths keep historical checkpoint scope.",
            "novelty": "New project source inspection or bounded consistency analysis of known material; not bibliographic priority, a new ancient witness or decipherment.",
            **item,
        })
    experiments = copy.deepcopy(prior_experiments)
    for item in updates["experiments"]:
        experiments.append({
            "iteration": 35, "status": "completed", "archive": "iterations/035/Linear_A_Iteration_35.zip",
            "report": "REPORT.md", "novelty": "Source-led relation audit; no old sampler or constant-ratio rerun.", **item,
        })
    sources = copy.deepcopy(prior_sources)
    ledgers = ["agents/phwa32_material/source_ledger.json", "agents/seal_relations/source_ledger.json", "agents/review/SOURCES.json", "sources/root/source_ledger.json"]
    for ledger in ledgers:
        raw = read(root / ledger)
        rows = raw["sources"] if isinstance(raw, dict) else raw
        for item in rows:
            sources.append({
                **item, "iteration": 35, "checkpoint_archive": "iterations/035/Linear_A_Iteration_35.zip",
                "portable_provenance": ledger,
                "path_scope": "Paths in this source entry refer to the original acquisition workspace under its branch, unless explicitly inherited; full new external source bytes excluded from this archive.",
                "independent_new_ancient_objects": 0,
            })
    for label, rows in [("claims", claims["claims"]), ("experiments", experiments), ("sources", sources)]:
        ids = [row["id"] for row in rows]
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate {label} ID")
    write(root / "registry/claims.json", claims)
    write(root / "registry/experiments.json", experiments)
    write(root / "registry/sources.json", sources)
    summary = {"iteration": 35, "inherited": {"claims": len(prior_claims["claims"]), "experiments": len(prior_experiments), "sources": len(prior_sources)}, "current": {"claims": len(claims["claims"]), "experiments": len(experiments), "sources": len(sources)}, "source_records_are_independent_attestation_counts": False}
    write(root / "results/registry_summary.json", summary)
    print(json.dumps(summary))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    update(parser.parse_args().root)
