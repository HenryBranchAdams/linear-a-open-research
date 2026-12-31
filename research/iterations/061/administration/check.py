"""Replay C061 administration offline with an independent witness check."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json
import os
import re
import sys
import tempfile

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    sys.exit("Assertions are required.")

import links
import cycle
import seals
import storage
from engine import ev, query, read, version

HERE = Path(__file__).resolve().parent


def build(dest):
    cycle.check()
    links.save(dest)
    seals.save(dest)
    storage.models(dest / "storage")


def verify(temp):
    build(temp)
    def load(path):
        return json.loads(path.read_bytes())
    for name in ["links.json", "seals.json", "storage/partitions.json"]:
        assert load(temp / name) == load(HERE / name), name
    orig, new = HERE / "storage", temp / "storage"
    data = load(orig / "results.json")
    redo = load(new / "results.json")
    names = data["variables"]
    assert names == redo["variables"]
    archived = data["cases"]
    files = {p.stem for p in orig.rglob("*.smt2")}
    assert files == archived.keys() == redo["cases"].keys()
    assert len(files) == 59
    sat = conflicts = deletions = 0

    def confirm(clauses, values):
        assert sorted(values) == sorted(names.split())
        assignment = {n: Q(v) for n, v in values.items()}
        assert all(ev(read(expr), assignment) is True for expr in clauses.values())

    for name, row in archived.items():
        rel = f"queries/{name}.smt2"
        text = (orig / rel).read_text()
        assert text == (new / rel).read_text(), rel
        assert row["status"] == redo["cases"][name]["status"]
        c = dict(re.findall(r"^; ([^\n]+)\n\(assert (.+)\)$", text, re.M))
        assert len(c) == text.count("(assert ")
        if row["status"] == "sat":
            sat += 1
            confirm(c, row["values"])
            continue
        assert row["status"] == "unsat"
        core = {n: c[n] for n in row["conflict"]}
        assert core and row["delete_one"].keys() == core.keys()
        assert query(names, core)["status"] == "unsat"
        conflicts += 1
        for dropped, witness in row["delete_one"].items():
            confirm({n: v for n, v in core.items() if n != dropped}, witness)
            deletions += 1
    assert (sat, conflicts, deletions) == (43, 16, 71)
    print("PASS C061 administration", version, "1721 index records, 15 partitions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", type=Path, help="Regenerate in a new directory")
    opts = parser.parse_args()
    if opts.write:
        opts.write.mkdir(parents=True, exist_ok=False)
        build(opts.write)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
