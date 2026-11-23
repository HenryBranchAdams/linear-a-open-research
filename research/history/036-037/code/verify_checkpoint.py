"""Verify this research checkpoint's preservation and internal consistency.

These checks concern authored records and bytes. They do not validate readings,
archaeological observations, linguistic meaning or scholarly novelty.
"""
from pathlib import Path
import hashlib
import json
import zipfile

root = Path(__file__).resolve().parents[1]
prior = root / "history" / "Linear_A_Iteration_35.zip"
prior_sha = "a39a89c9a0bde1302fa77c3e3c1a15a64a6475e311eb3ab12353f6e497a094eb"
raw_sha = "9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b"

def sha(data):
    return hashlib.sha256(data).hexdigest()

assert sha(prior.read_bytes()) == prior_sha
assert sha((root / "corpus" / "discovery_snapshot.json").read_bytes()) == raw_sha
counts = {}
with zipfile.ZipFile(prior) as old:
    for name, baseline_n, current_n in [
        ("claims.json", 79, 80),
        ("experiments.json", 26, 28),
        ("sources.json", 85, 92),
    ]:
        previous = json.loads(old.read("Linear_A_Iteration_35/registry/" + name))
        current = json.loads((root / "registry" / name).read_text())
        if name == "claims.json":
            previous, current = previous["claims"], current["claims"]
        assert len(previous) == baseline_n
        assert len(current) == current_n
        assert current[:baseline_n] == previous, name
        ids = [entry["id"] for entry in current]
        assert len(ids) == len(set(ids)), name
        counts[name] = current_n

decision = json.loads((root / "results" / "CAMPAIGN_DECISION.json").read_text())
assert decision["decision"] == "pause_semantic_fitting_on_investigated_branches"
assert decision["next_semantic_run_automatically_authorized_by_checkpoint"] is False
assert all(decision[k] == 0 for k in [
    "new_independent_semantic_relationships",
    "serious_semantic_rivals_falsified",
    "new_unused_witness_linguistic_predictions",
    "established_action_participant_constructions",
])
vessel = json.loads((root / "iterations" / "036" / "observations.json").read_text())
participant = json.loads((root / "iterations" / "037" / "observations.json").read_text())
assert vessel["decision"] == "park_semantic_branch"
assert vessel["semantic_meaning_promoted"] is None
assert vessel["participant_role_promoted"] is None
assert vessel["serious_rival_falsified"] is None
assert participant["semantic_experiment_admitted"] is False
assert participant["status"] == "parked"

freeze = json.loads((root / "protocol" / "PROTOCOL_FREEZE.json").read_text())
assert sha((root / "protocol" / freeze["protocol_path"]).read_bytes()) == freeze["sha256"]
manifest = json.loads((root / "MANIFEST.json").read_text())
listed = {entry["path"] for entry in manifest["files"]}
actual = {
    str(p.relative_to(root))
    for p in root.rglob("*")
    if p.is_file() and p.name != "MANIFEST.json"
}
assert listed == actual
for entry in manifest["files"]:
    data = (root / entry["path"]).read_bytes()
    assert len(data) == entry["bytes"], entry["path"]
    assert sha(data) == entry["sha256"], entry["path"]
    assert not any(part in ["raw", "sources", "__pycache__"] for part in Path(entry["path"]).parts)

print(json.dumps({
    "status": "passed",
    "scope": "preservation_and_internal_consistency_only",
    "prior_archive_sha256": prior_sha,
    "raw_sha256": raw_sha,
    "inherited_registry_prefixes_unchanged": True,
    "prospective_root_protocol_digest_unchanged": True,
    "registry_counts": counts,
    "manifest_files_verified": len(listed),
    "semantic_evidence_validated_by_this_program": False,
}, indent=2))
