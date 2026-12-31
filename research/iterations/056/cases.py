"""Shared generator for C056 and C057. Writes to an explicit output directory."""
from pathlib import Path
import sys, json
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "055/formal"))
from engine import query, version

class Study:
    def __init__(self, output, variables):
        if not __debug__:
            raise RuntimeError("Assertions are required for rational model evaluation")
        self.folder = output
        (output / "queries").mkdir(parents=True, exist_ok=True)
        self.variables = variables
        self.answers = {}

    def test(self, name, clauses, expect, core=False):
        assert name not in self.answers
        answer = query(self.variables, clauses, self.folder / "queries" / (name + ".smt2"))
        if answer["status"] != expect:
            raise ValueError((name, expect, answer))
        if core:
            assert expect == "unsat"
            conflict = clauses.copy()
            def omit(key):
                return {k: v for k, v in conflict.items() if k != key}
            for key in list(conflict):
                if query(self.variables, omit(key))["status"] == "unsat":
                    del conflict[key]
            witnesses = {}
            for key in conflict:
                result = query(self.variables, omit(key))
                assert result["status"] == "sat"
                witnesses[key] = result["values"]
            answer["conflict"] = list(conflict)
            answer["delete_one"] = witnesses
        self.answers[name] = answer

    def save(self):
        rows = self.answers
        data = dict(z3=version, variables=self.variables, cases=rows)
        (self.folder / "results.json").write_text(json.dumps(data, indent=2) + "\n")
        print(self.folder.name, len(rows), "cases,", sum(r["status"] == "sat" for r in rows.values()),
              "sat,", sum("conflict" in r for r in rows.values()), "minimal conflicts,",
              sum(len(r.get("conflict", [])) for r in rows.values()), "deletion witnesses")
