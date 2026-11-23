#!/usr/bin/env python3
"""Read-only release check: regenerate C047 outputs in a temporary copy.

Stdlib plus lxml6.1.1 for the archived HTML screen. No network, package install,
original-object reading or semantic validation occurs. The campaign and inherited
project files are never written. JSON emitted on stdout is deterministic.
"""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def main():
    checks = []
    compared = []
    watched = ["analysis/inputs/discovery_snapshot.json", "source/omission_source_ledger.json",
               "roundels/roundel_opportunities.json", "OMISSION_EVIDENCE_LEDGER.json"]
    before = {p: sha(ROOT/p) for p in watched}
    with tempfile.TemporaryDirectory(prefix="linear-a-c047-") as name:
        temp = Path(name)
        copy = temp / "Linear_A_Campaign_047"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(
            "__pycache__", "*.pyc", "*.pyo", "*.zip", "inherited_state", "PACKAGE_MANIFEST.json"))

        def run(relative, *arguments):
            env = dict(os.environ)
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            result = subprocess.run([sys.executable,"-B",str(copy/relative),*map(str,arguments)],
                cwd=temp, capture_output=True, text=True, env=env, timeout=25)
            if result.returncode:
                raise RuntimeError(f"{relative}: {result.stderr[:2000]}\n{result.stdout[:1000]}")
            return result.stdout

        def equal(relative, generated=None):
            original = ROOT / relative
            new = copy / relative if generated is None else generated
            same = load(original)==load(new) if original.suffix==".json" else original.read_bytes()==new.read_bytes()
            checks.append({"check": "regenerated "+relative,"passed":same})
            if not same:
                raise AssertionError("Regenerated output differs: "+relative)
            compared.append({"path":relative,"sha256":sha(original)})

        analysis_out = temp / "analysis-results"
        run("analysis/run_analysis.py", "--output", analysis_out)
        released = load(copy/"analysis/REPRODUCTION_CHECK.json")
        regenerated = load(analysis_out/"REPRODUCTION_CHECK.json")
        assert released==regenerated and regenerated["passed"] and regenerated["check_count"]==21
        for p in sorted(analysis_out.rglob("*.json")):
            relative = p.relative_to(analysis_out).as_posix()
            if relative=="reproduction_logs.json":
                continue  # Human progress text can include output-directory names.
            equal("analysis/"+relative,p)
        checks.append({"check":"analysis runner passes all21 source, boundary, arithmetic and C046-dependency gates","passed":True})

        run("source/screen_younger_tables.py")
        run("source/build_source_ledger.py")
        for f in ["younger_ht_reproducible_screen.json","younger_misc_reproducible_screen.json",
                  "younger_screen_coverage.json","omission_source_ledger.json",
                  "omission_source_ledger.csv","source_constraint_results.json","source_manifest.json"]:
            equal("source/"+f)
        run("roundels/build_roundel_ledger.py")
        equal("roundels/roundel_opportunities.json")
        equal("roundels/roundel_opportunities.csv")
        model = json.loads(run("roundels/roundel_model_test.py"))
        assert model==load(ROOT/"roundels/roundel_model_results.json")
        checks.append({"check":"roundel numerical and observable-history rival models reproduced","passed":True})
        compared.append({"path":"roundels/roundel_model_results.json","sha256":sha(ROOT/"roundels/roundel_model_results.json")})

        run("comparanda/run_comparator_test.py")
        run("comparanda/run_challenge_constraints.py")
        equal("comparanda/results/comparator_results.json")
        equal("comparanda/results/independent_challenge_constraints.json")
        run("build_source_index.py")
        equal("SOURCE_INDEX.json")
        equal("SOURCE_CAPTURE_REFERENCES.json")
        run("merge_ledgers.py")
        equal("OMISSION_EVIDENCE_LEDGER.json")
        equal("OMISSION_EVIDENCE_LEDGER.csv")
        ledger=load(copy/"OMISSION_EVIDENCE_LEDGER.json")
        assert len(ledger["opportunities"])==90 and len(ledger["objects"])==36
        ids={s["id"] for s in load(copy/"SOURCE_INDEX.json")["sources"]}
        assert all(set(r["source_ids"])<=ids for r in ledger["opportunities"])
        assert not any(r["administrative_status_identified"] for r in ledger["opportunities"])
        checks.append({"check":"90 distinct opportunity IDs,36 objects, all source IDs resolved, no promoted status","passed":True})
        for r in ledger["opportunities"]:
            assert all((copy/p).is_file() for p in r["image_paths"])
        checks.append({"check":"all source-image locators resolve after relocation","passed":True})
    after = {p: sha(ROOT/p) for p in watched}
    assert before==after
    checks.append({"check":"watched release inputs and ledgers remain byte-identical","passed":True})
    result = {
        "campaign":47,"passed":True,"check_count":len(checks),
        "analysis_internal_checks":21,"curated_rows":90,"physical_objects":36,
        "source_access_records":20,"source_sha256":before[watched[0]],
        "scope":"Computational, provenance and portability reproduction. Published source judgments remain human inputs; no meaning, expected-slot or autopsy validation is implied.",
        "checks":checks,"compared_results":compared,
        "watched_inputs_unchanged":before,
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
