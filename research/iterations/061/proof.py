"""Small exact-real SMT-LIB studies. Reuse C055's portable Z3 interface and evaluator."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "055/formal"))
from engine import lib, version, read, ev  # noqa: E402

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def smt(variables, premises, logic):
    return (
        "(set-option :produce-models true)\n"
        f"(set-logic {logic})\n"
        + "".join(f"(declare-const {x} Real)\n" for x in variables.split())
        + "".join(f"; {k}\n(assert {v})\n" for k, v in premises.items())
        + "(check-sat)\n"
    )


def verify(variables, premises, values):
    assert set(values) == set(variables.split())
    d = {k: Q(v) for k, v in values.items()}
    for k, expr in premises.items():
        assert ev(read(expr), d) is True, (k, expr, values)


def solve(variables, premises, logic, witness=True):
    # The same SMT-LIB has different elimination costs under different NLSAT orders.
    # A timeout or an irrational model is never an exclusion.
    failures = []
    if logic == "QF_NRA" and "J" in variables.split() and "J_half" not in premises:
        # Avoid a hard three-parameter CAD when a rational example suffices.
        # A slice can establish existence only. Failure on a slice is discarded.
        for q in ("(/ 1 8)", "(/ 3 4)", "(/ 1 4)", "(/ 1 16)"):
            try:
                d = dict(premises, trial=f"(= J {q})")
                result = attempt(variables, d, logic, True, 1)
                if result["status"] == "sat":
                    return result
            except (ArithmeticError, TimeoutError):
                continue
    for order in ((1, 0, 2, 3) if logic == "QF_NRA" else (None,)):
        try:
            return attempt(variables, premises, logic, witness, order)
        except (ArithmeticError, TimeoutError) as exc:
            failures.append(str(exc))
            if isinstance(exc, ArithmeticError) and "E" in variables.split():
                # Conic sections have convenient rational points at these parameters.
                for q in ("(= E (/ 1 4))", "(= E (/ 9 44))", "(= b 2)", "(= b 1)",
                          "(= b 4)", "(= b (/ 17 16))", "(= b (- (/ 17 16)))"):
                    try:
                        d = dict(premises, trial_point=q)
                        answer = attempt(variables, d, logic, True, order)
                        if answer["status"] == "sat":
                            return answer
                    except (ArithmeticError, TimeoutError):
                        continue
    raise RuntimeError((failures, premises))


def attempt(variables, premises, logic, witness, order):
    src = smt(variables, premises, logic)
    cfg = lib.Z3_mk_config()
    ctx = lib.Z3_mk_context(cfg)
    lib.Z3_del_config(cfg)

    def run(t):
        return lib.Z3_eval_smtlib2_string(ctx, t.encode()).decode().strip()

    try:
        options = "" if order is None else f"(set-option :nlsat.variable_ordering_strategy {order})\n"
        status = run(options + "(set-option :timeout 5000)\n" + src)
        if status == "unknown":
            raise TimeoutError("unknown")
        if status not in ("sat", "unsat"):
            raise RuntimeError((status, premises))
        answer = {"status": status}
        if witness and status == "sat":
            raw = run(f"(get-value ({variables}))\n")
            if "root-obj" in raw:
                raise ArithmeticError(raw)
            d = {k: str(ev(x, {})) for k, x in read(raw)}
            verify(variables, premises, d)
            answer["values"] = d
        return answer
    finally:
        lib.Z3_del_context(ctx)


def omit(d, key):
    return {k: v for k, v in d.items() if k != key}


class Study:
    """Write once to an explicit directory, or replay stored queries and rational certificates."""
    def __init__(self, root, variables, logic="QF_LRA", write=False):
        self.root = Path(root)
        self.variables = variables
        self.logic = logic
        self.write = write
        self.results = {}
        self.files = self.root / "queries"
        self.index = self.root / "results.json"
        if write:
            self.files.mkdir(parents=True, exist_ok=True)
        else:
            self.saved = json.loads(self.index.read_text())
            assert self.saved["variables"] == variables and self.saved["logic"] == logic

    def test(self, name, premises, expected=None):
        assert name not in self.results and premises
        src = smt(self.variables, premises, self.logic)
        path = self.files / (name + ".smt2")
        res = solve(self.variables, premises, self.logic, witness=self.write)
        if expected is not None:
            assert res["status"] == expected, (name, expected, res)
        if self.write:
            path.write_text(src)
            if res["status"] == "unsat":
                conflict = premises.copy()
                last = ["first_count", "V_proper", "C_proper", "E_proper", "J_proper", "J_half"]
                priority = lambda key: last.index(key) + 1 if key in last else 0
                for key in sorted(conflict, key=priority):
                    test = omit(conflict, key)
                    if solve(self.variables, test, self.logic, False)["status"] == "unsat":
                        conflict = test
                res["conflict"] = list(conflict)
                res["delete_one"] = {
                    k: solve(self.variables, omit(conflict, k), self.logic)["values"]
                    for k in conflict
                }
        else:
            assert src == path.read_text(), name
            saved = self.saved["cases"][name]
            assert res["status"] == saved["status"], name
            if res["status"] == "sat":
                verify(self.variables, premises, saved["values"])
            else:
                conflict = {k: premises[k] for k in saved["conflict"]}
                assert conflict and set(conflict) == set(saved["delete_one"])
                assert solve(self.variables, conflict, self.logic, False)["status"] == "unsat"
                for k, values in saved["delete_one"].items():
                    verify(self.variables, omit(conflict, k), values)
            res = saved
        self.results[name] = res
        return res["status"]

    def pair(self, name, base, claim, positive=None, negative=None):
        assert "claim" not in base and "denial" not in base
        return (
            self.test(name, dict(base, claim=claim), positive),
            self.test(name + "_neg", dict(base, denial=f"(not {claim})"), negative),
        )

    def finish(self):
        r = self.results
        if self.write:
            index = dict(z3=version, logic=self.logic, variables=self.variables, cases=r)
            self.index.write_text(json.dumps(index, indent=2) + "\n")
        else:
            assert set(r) == set(self.saved["cases"])
        assert set(r) == {p.stem for p in self.files.glob("*.smt2")}
        print(self.root.name, len(r), "cases,", sum(v["status"] == "sat" for v in r.values()),
              "sat,", sum("conflict" in v for v in r.values()), "minimal conflicts,",
              sum(len(v.get("conflict", [])) for v in r.values()), "deletion witnesses")
