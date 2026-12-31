"""Offline regression entry point for registered post-C060 campaigns."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def check_manifest(path):
    entries = {}
    for line in (path/"SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        f = path/name
        if (Path(name).is_absolute() or ".." in Path(name).parts or f.is_symlink()
                or name in entries or name=="SHA256SUMS" or not f.is_file()):
            raise ValueError(name)
        if sha256(f.read_bytes()).hexdigest()!=digest:
            raise ValueError("Digest mismatch "+str(f))
        entries[name] = digest
    assert {"BRIEF.md","REPORT.md","RESUME.md","check.py"} <= set(entries)
    for pattern in ("*.smt2","*.py"):
        assert {f.relative_to(path).as_posix() for f in path.rglob(pattern)} <= set(entries)
    return len(entries)


def run(path,*args):
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        raise RuntimeError("Enable assertions")
    result = subprocess.run([sys.executable,"-B","-X","utf8",str(path),*args],
                            env={**os.environ,"PYTHONHASHSEED":"0"},cwd=ROOT,
                            stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding="utf-8")
    if result.returncode:
        sys.exit(result.stdout or "Failed "+str(path))
    return result.stdout


def main(all_checks):
    state = json.loads((HERE/"state.json").read_text())
    end = int(state["completed_through"])
    assert end>=61
    if all_checks:
        for test in ("research/iterations/055/check.py","research/iterations/check_056_060.py",
                     "research/iterations/verify.py","scripts/verify-public-research.py"):
            lines = run(ROOT/test).strip().splitlines()
            print("PASS",test," ".join(lines[-2:]),flush=True)
    for i in range(61,end+1):
        path = HERE/f"{i:03d}"
        entry, = [c for c in state["campaigns"] if c["id"]==path.name]
        assert (ROOT/entry["manifest"]) == path/"SHA256SUMS"
        assert (ROOT/entry["report"]) == path/"REPORT.md"
        print(run(path/"check.py").strip(), flush=True)
    print(f"Passed C061–{end:03d}. Verification establishes computation and provenance, not translation.")


if __name__=="__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--all",action="store_true",help="include reference and historical suites")
    main(ap.parse_args().all)
