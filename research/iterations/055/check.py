#!/usr/bin/env python3
"""Offline Linear A 055 regression check. Requires Python 3.11+ and Z3's shared library.

Run python3 -B check.py [--root /path/to/Linear_A_055]. Only temporary copies
are written. No PDFs, earlier campaigns, NumPy or command-line solver needed.
"""
import argparse
import ast
from collections import Counter
import csv
from fractions import Fraction
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

JAR = {"jar_fit": "sat", "jar_rival": "unsat"}
JAR_VALUES = (67072, 67098, 67106, 67123, 67121, 67122, 67128, 67117)
INPUTS = (
    "formal/engine.py", "formal/run.py", "formal/topology.py", "formal/minimal.py",
    "formal/jar.py", "names/shapes.tsv", "names/ab.tsv", "names/knossos.tsv",
    "names/model/core.py", "names/model/check.py",
)


def require(test, message):
    if not test:
        raise ValueError(message)


def stage(root, work):
    """Copy a small allowlist. Do not seed the output folder with old results."""
    files = list(INPUTS) + ["formal/results.json", "formal/matrix.csv"]
    files += [p.relative_to(root) for p in (root / "formal/queries").glob("*.smt2")]
    for item in files:
        rel = Path(item)
        require(not any((root / p).is_symlink() for p in (rel, *rel.parents)),
                f"Unexpected symbolic link in {rel}")
        target = work / rel if item in INPUTS else work / "reference" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / rel, target)


def execute(work, script, *args):
    cmd = [sys.executable, "-B", "-X", "utf8", str(script), *args]
    proc = subprocess.run(cmd, cwd=work, capture_output=True, encoding="utf8")
    if proc.returncode:
        detail = (proc.stderr or proc.stdout).strip()[-1800:]
        raise ValueError(f"{Path(script).name} failed ({proc.returncode})\n{detail}")
    return proc.stdout


def load(folder):
    data = json.loads((folder / "results.json").read_text(encoding="utf8"))
    results = data["results"]
    statuses = {key: item["status"] for key, item in results.items()}
    require(Counter(statuses.values()) == {"sat": 175, "unsat": 250},
            f"Unexpected core totals in {folder.name}")
    require(data["n_queries"] == 774, "Unexpected core solver call count")
    with (folder / "matrix.csv").open(newline="", encoding="utf8") as stream:
        rows = list(csv.DictReader(stream))
    matrix = {}
    for r in rows:
        columns = ("second_KI", "second_goods", "schedule", "conversion", "scope", "direction")
        key = "fit_" + "_".join(r[c] for c in columns)
        require(key == r["id"] and key not in matrix, f"Invalid or repeated matrix ID {key}")
        matrix[key] = r["result"]
    require(matrix == {k: v for k, v in statuses.items() if k.startswith("fit_")},
            "Matrix and JSON disagree")
    require(Counter(matrix.values()) == {"sat": 158, "unsat": 226}, "Matrix totals changed")
    strict = [r for r in rows if r["scope"] == "both" and r["result"] == "sat"]
    require(len(strict) == 5 and all((r["second_KI"], r["second_goods"], r["direction"])
                                    == ("2", "E", "short") for r in strict),
            "Unexpected survivors in the most constrained matrix scope")
    files = {p.stem for p in (folder / "queries").glob("*.smt2")}
    require(files == set(statuses) | set(JAR) and len(files) == 427,
            "Expected precisely 425 core and two jar query files")
    return data, statuses | JAR


def maps(results, size):
    """Compare complete sets because Z3 can list two valid maps in either order."""
    return {tuple(sorted((k, Fraction(v)) for k, v in row["values"].items()))
            for key, row in results.items()
            if key.startswith(f"chart_{size}_") and row["status"] == "sat"}


def check_jar(minimal, jar):
    for phrase in ("unicode 428 pairs 9 long forms 72 triples 1",
                   "240 templates: matches per template and counts [(0, 190), (1, 39), (2, 7), (3, 3), (4, 1)]",
                   "stem+position and KI-DA-? together, corpus-wide 2 ",
                   "['PHWa32']", "['HT117a']", "['PHZb4']", "['PRZa1']"):
        require(phrase in minimal, f"Jar enumeration changed at {phrase}")
    line = next(s for s in minimal.splitlines() if s.startswith("SMT first "))
    first, blocked = map(ast.literal_eval, line[len("SMT first "):].split(" blocked "))
    require((first["status"], blocked["status"]) == ("sat", "unsat"), "Jar status mismatch")
    require(tuple(Fraction(first["values"][s]) for s in "abcdefgh") == JAR_VALUES,
            "Jar sign assignment changed")
    counts = dict(re.findall(r"^(any|six|tail|six_tail|remove jar) (\d+)\b", jar, re.M))
    require(counts == {"any": "14", "six": "3", "tail": "1", "six_tail": "1", "remove jar": "0"},
            f"Unexpected jar controls {counts}")


def replay():
    """Child process. Recheck the archived queries, including solver-specific blocks."""
    sys.path.insert(0, str(Path.cwd() / "formal"))
    import engine

    ref = Path("reference/formal")
    data, expected = load(ref)
    cores = deletions = 0
    for key, status in expected.items():
        text = (ref / "queries" / (key + ".smt2")).read_text(encoding="utf8")
        variables = " ".join(re.findall(r"^\(declare-const (\w+) Real\)$", text, re.M))
        clauses = dict(re.findall(r"^; ([^\n]+)\n\(assert (.+)\)$", text, re.M))
        # Round-trip the exact generated subset of SMT-LIB to reject ignored lines.
        scratch = Path("replayed.smt2")
        answer = engine.query(variables, clauses, scratch)
        require(answer["status"] == status, f"Archived query {key} disagrees with {status}")
        require(scratch.read_text(encoding="utf8") == text, f"Unexpected SMT-LIB form in {key}")
        if key in JAR:
            continue
        row = data["results"][key]

        def witness(values, constraints):
            values = {k: Fraction(v) for k, v in values.items()}
            require(set(values) == set(variables.split()), f"Incomplete model for {key}")
            for name in constraints:
                require(engine.ev(engine.read(clauses[name]), values) is True,
                        f"Invalid saved witness in {key}, constraint {name}")

        if status == "sat":
            witness(row["values"], clauses)
        if "one_irreducible_conflict" in row:
            core = row["one_irreducible_conflict"]
            subset = {n: clauses[n] for n in core}
            require(engine.query(variables, subset)["status"] == "unsat", f"Invalid conflict {key}")
            cores += 1
            for n in core:
                witness(row["witness_after_dropping_from_conflict"][n], set(core) - {n})
                deletions += 1
    require((cores, deletions) == (21, 138), "Conflict coverage changed")
    print(f"Saved queries replayed. {cores} minimal conflicts and {deletions} deletion witnesses checked.")


def check(root):
    with tempfile.TemporaryDirectory(prefix="linear-a-055-") as tmp:
        work = Path(tmp)
        stage(root.resolve(strict=True), work)
        reference, expected = load(work / "reference/formal")
        execute(work, "formal/run.py")
        minimal = execute(work, "formal/minimal.py")
        check_jar(minimal, execute(work, "formal/jar.py"))
        execute(work, "names/model/check.py")
        rebuilt, observed = load(work / "formal")
        changed = [k for k in expected.keys() | observed.keys() if expected.get(k) != observed.get(k)]
        require(not changed, f"Changed query statuses: {sorted(changed)[:10]}")
        for size, count in ((3, 1), (4, 1), (6, 2)):
            old = maps(reference["results"], size)
            new = maps(rebuilt["results"], size)
            require(old == new and len(new) == count, f"Changed map set for {size} words")
        replay_note = execute(work, Path(__file__).resolve(), "--replay").strip()
        print(f"PASS with Z3 {rebuilt['z3']}. All 427 statuses agree (176 sat, 251 unsat).")
        print("384 matrix rows, sign maps, jar assignment and controls agree.")
        print(replay_note)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--replay", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        if args.replay:
            replay()
        else:
            check(args.root)
    except (OSError, ValueError, KeyError, TypeError, StopIteration, ImportError) as exc:
        sys.exit(f"FAIL. {exc}")
