"""Replay the fixed masks, calls, controls and finite role search without network."""
from fractions import Fraction
import json
from pathlib import Path
import sys

from alternate import crosswalk, variants
from grade import HERE, check_source, products, table
from model import run
from sensitivity import sensitivity
from transfer import result


def stored_deletions(text, queries):
    """Check published reduced-core witnesses independently of Z3 model choice."""
    from formal import engine
    sections = [q.strip().splitlines() for q in text.split("(reset)") if q.strip()]
    assert len(sections) == len(queries)
    for lines in sections:
        label = lines[0].removeprefix("; ")
        q = queries[label]
        if q["status"] != "unsat":
            continue
        pairs = {lines[i-1].removeprefix("; "): engine.read(line)[1]
                 for i, line in enumerate(lines) if line.startswith("(assert ")}
        assert set(q["core"]) == set(q["deletion_witnesses"])
        for dropped, witness in q["deletion_witnesses"].items():
            env = {n: Fraction(v) for n, v in witness.items()}
            for field in q["core"]:
                assert engine.ev(pairs[field], env) == (field != dropped), (label, field)


def main():
    if len(sys.argv) > 1:
        check_source(Path(sys.argv[1]))
    if len(sys.argv) > 2:
        crosswalk(Path(sys.argv[1]), Path(sys.argv[2]))
    expected = products() | sensitivity() | variants() | {"transfer.tsv": result()}
    for name, text in expected.items():
        assert text == (HERE / name).read_text(), name
    base = [r for r in table("results.tsv") if r["run"] == "base" and r["key"] == "core"]
    assert [int(r["hit"]) for r in base] == [3, 3, 4, 5, 1]
    primary = table("nulls.tsv")
    assert [r["upper_tail"] for r in primary if r["rule"] == "omit"] == ["19/3200", "1/18"]
    print("Fr replay: 51 structures, 11 primary, 8 core, 1 separate negative control. "
          "First and nearest 3/8. Modifier exclusion 5/8 with 2 abstentions.", flush=True)
    archive = run()
    for name, text in archive.items():
        if name == "proofs.json":
            latest, stored = json.loads(text), json.loads((HERE / name).read_text())
            for k, item in latest["queries"].items():
                old = stored["queries"][k]
                # Exact assignments are independently re-enumerated. Solver
                # versions can choose different witnesses after a deletion.
                assert item.keys() == old.keys()
                for field in item.keys()-{"deletion_witnesses"}:
                    assert item[field] == old[field], (k, field)
            assert set(latest["queries"]) == set(stored["queries"])
        else:
            assert text == (HERE / name).read_text(), name
    stored_deletions(archive["roles.smt2"], stored["queries"])
    queries = latest["queries"]
    print("Fr formal:", len(queries), "cases,", sum(q["status"] == "unsat" for q in queries.values()),
          "conflicts,", sum(len(q.get("deletion_witnesses", [])) for q in queries.values()),
          "deletion witnesses")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
