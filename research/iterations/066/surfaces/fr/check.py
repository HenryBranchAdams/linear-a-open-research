"""Replay the fixed masks, calls, controls and finite role search without network."""
import json
from pathlib import Path
import sys

from grade import HERE, check_source, products, table
from model import run
from sensitivity import sensitivity
from transfer import result


def main():
    if len(sys.argv) > 1:
        check_source(Path(sys.argv[1]))
    expected = products() | sensitivity() | {"transfer.tsv": result()}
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
    queries = latest["queries"]
    print("Fr formal:", len(queries), "cases,", sum(q["status"] == "unsat" for q in queries.values()),
          "conflicts,", sum(len(q.get("deletion_witnesses", [])) for q in queries.values()),
          "deletion witnesses")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
