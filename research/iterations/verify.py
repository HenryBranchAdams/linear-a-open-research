"""Offline public regression suite. Run with python3 -B research/iterations/verify.py."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from build_reader import build

ROOT = Path(__file__).resolve().parent
FROZEN = ("049", "050-054", "055")
OVERLAY = Path("campaigns/iterations/047/analysis/overlays/working_discovery_snapshot.json")


def run(folder, script, *args):
    return subprocess.check_output([sys.executable, "-B", "-X", "utf8", script, *args],
                                   cwd=folder, env={**os.environ, "PYTHONHASHSEED": "0"})


def check():
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        sys.exit("Enable Python assertions for verification.")
    files = {}
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        sha, name = line.split("  ", 1)
        rel = Path(name)
        if rel.parts[0] not in FROZEN or ".." in rel.parts or name in files:
            raise ValueError(f"Invalid manifest entry {name}")
        path = ROOT / name
        if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            raise ValueError(f"Archive mismatch {name}")
        files[name] = path
    if len(files) != 954:
        raise ValueError("Incomplete C049–055 manifest")
    print(f"Checked {len(files)} C049–055 file hashes.", flush=True)
    with tempfile.TemporaryDirectory(prefix="linear-a-") as temp:
        work = Path(temp) / "research/iterations"
        for name, path in files.items():
            (work / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, work / name)
        (work.parent / OVERLAY).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT.parent / OVERLAY, work.parent / OVERLAY)
        build(work)
        a, b, c = (work / d for d in FROZEN)
        for script, output in [("analysis/check.py", "analysis/results.json"),
                               ("analysis/attest.py", "analysis/attest.json"),
                               ("analysis/stress.py", "analysis/stress.json"),
                               ("newtest/joint.py", "newtest/joint.json")]:
            if json.loads(run(a, script)) != json.loads((a / output).read_bytes()):
                raise ValueError(f"C049 mismatch {script}")
        print("C049 arithmetic, sign audit, stress and joint checks passed.", flush=True)
        print("C051–054", run(b, "verify.py").decode().strip(), flush=True)
        if json.loads(run(c, "material/ht12.py", "prior")) != json.loads((c / "material/ht12_controls.json").read_bytes()):
            raise ValueError("HT 12 controls changed")
        run(c / "names", "extract.py", "../prior/annotated.jsonl")
        run(c, "ritual/check.py", "prior/annotated.jsonl")
        for subdir, pattern in (("names", "*.tsv"), ("ritual", "*.csv")):
            for path in (c / subdir).glob(pattern):
                if path.read_bytes() != (ROOT / "055" / subdir / path.name).read_bytes():
                    raise ValueError(f"C055 reader mismatch {path.name}")
        print("C055 reader, name, ritual and HT 12 controls passed.", flush=True)
        print(run(c, "check.py").decode().strip(), flush=True)
        run(ROOT, "template/test_hypothesis.py", str(work / "example"))
        print("Starter example passed.")


if __name__ == "__main__":
    check()
