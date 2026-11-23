"""Package only authored artifacts and the exact inherited checkpoint."""
import argparse
import hashlib
import json
import shutil
import zipfile
from pathlib import Path


def package(root, destination):
    stage = destination / "Linear_A_Iteration_35"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    allowed = {".md", ".json", ".py", ".zip"}
    excluded_parts = {"raw", "text", "rendered", "__pycache__"}
    excluded_names = {"fetch_sources.py", "fetch_public.py"}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if not path.is_file() or path.suffix not in allowed or any(part in excluded_parts for part in rel.parts):
            continue
        if path.name in excluded_names or path.name.startswith("fetch_requests_") or path.name == "MANIFEST.json":
            continue
        target = stage / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
    entries = []
    for path in sorted(stage.rglob("*")):
        if path.is_file():
            raw = path.read_bytes()
            entries.append({"path": str(path.relative_to(stage)), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    manifest = {"schema": "checkpoint_manifest_v1", "iteration": 35, "scope": "Every other file in this archive; manifest excluded from its own digest set.", "files": entries}
    (stage / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    archive = destination / "Linear_A_Iteration_35.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in sorted(stage.rglob("*")):
            if path.is_file():
                z.write(path, Path(stage.name) / path.relative_to(stage))
    report = destination / "Linear_A_Iteration_35_Report.md"
    shutil.copyfile(stage / "REPORT.md", report)
    raw = archive.read_bytes()
    print(json.dumps({"archive": str(archive), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(), "members": len(entries) + 1, "manifest_entries": len(entries), "report": str(report)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--destination", type=Path, required=True)
    args = parser.parse_args()
    package(args.root, args.destination)
