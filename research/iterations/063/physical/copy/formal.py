"""SMT projection and deletion witnesses for the En copy test. All maps are finite."""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "055/formal"))
import engine  # noqa: E402


def either(choices):
    choices = list(choices)
    if not choices:
        return "(= 0 1)"
    return choices[0] if len(choices) == 1 else "(or " + " ".join(choices) + ")"


def finite(name, values):
    return either(f"(= {name} {v})" for v in values)


def both(conditions):
    conditions = list(conditions)
    return conditions[0] if len(conditions) == 1 else "(and " + " ".join(conditions) + ")"


class Archive:
    def __init__(self):
        self.record = {}
        self.queries = []

    def check(self, label, variables, predicates, allowed):
        """Engine validates every SAT value. Also require the complete finite witness."""
        assert label not in self.record
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "trial.smt2"
            result = engine.query(" ".join(variables), predicates, path)
            query = path.read_text()
        assert (result["status"] == "sat") == bool(allowed), (label, result, allowed)
        if allowed:
            witness = tuple(Fraction(result["values"][v]) for v in variables)
            assert witness in allowed, (label, witness)
        item = {"status": result["status"], "assignments": len(allowed)}
        if result["status"] == "unsat":
            core = dict(predicates)
            for key in list(core):
                rest = {k: v for k, v in core.items() if k != key}
                if engine.query(" ".join(variables), rest)["status"] == "unsat":
                    core = rest
            deleted = {}
            for key in core:
                rest = {k: v for k, v in core.items() if k != key}
                test = engine.query(" ".join(variables), rest)
                assert test["status"] == "sat"
                deleted[key] = test["values"]
            item["core"] = list(core)
            item["deletion_witnesses"] = deleted
        if allowed:
            # A canonical finite model is portable across Z3 model choices.
            item["witness"] = dict(zip(variables, min(allowed), strict=True))
        self.record[label] = item
        self.queries.append("; " + label + "\n" + query + "(reset)\n")

    def audit(self):
        return {"solver": engine.version, "queries": self.record}, "".join(self.queries)


def distance(a, b):
    """Count unequal sign positions. Different lengths do not qualify."""
    x, y = a.split("-"), b.split("-")
    return sum(s != t for s, t in zip(x, y)) if len(x) == len(y) else 99


def copy_map(archive, label, source_rows, target_rows, qcheck):
    """Source i chooses target j. Role 1 retains D, role 2 retains Y."""
    n = len(source_rows)
    assert n == len(target_rows)
    names = ["p" + str(i + 1) for i in range(n)]
    variables = ["role"] + names
    index = list(range(1, n + 1))
    domain = {"D0": finite("role", (1, 2)),
              "D1": both(finite(v, index) for v in names),
              "D2": both(f"(not (= {a} {b}))" for j, a in enumerate(names) for b in names[j + 1:])}
    universe = [(r,) + p for r in (1, 2) for p in permutations(index)]
    archive.check(label + "_base", variables, domain, universe)

    def fit(i, j, role, tolerance):
        key = "party" if role == 1 else "Y"
        return distance(source_rows[i][key], target_rows[j - 1]["label"]) <= tolerance

    for limit in (0, 1):
        theory = domain.copy()
        for i, position in enumerate(names):
            theory[f"L{limit}_{i + 1}"] = either(
                f"(and (= role {role}) {finite(position, [j for j in index if fit(i, j, role, limit)])})"
                for role in (1, 2))
        survivors = [p for p in universe if all(fit(i, j, p[0], limit) for i, j in enumerate(p[1:]))]
        name = f"{label}_name{limit}"
        archive.check(name, variables, theory, survivors)
        if not survivors:
            continue
        for role in (1, 2):
            archive.check(f"{name}_role{role}", variables, theory | {"R": f"(= role {role})"},
                          [p for p in survivors if p[0] == role])
        # Block all complete projections. A single changed sign can also
        # exchange E-KO-TO with E-*65-TO, so keep nonunique cases visible.
        items = {}
        for k, survivor in enumerate(survivors):
            same = both(f"(= {v} {w})" for v, w in zip(variables, survivor, strict=True))
            items[f"B{k + 1}"] = "(not " + same + ")"
            archive.check(f"{name}_blocked{k + 1}", variables, theory | items, survivors[k + 1:])
        preserve = []
        allowed = []
        for i, x in enumerate(names):
            compatible = [j for j in index if qcheck(source_rows[i], target_rows[j - 1])]
            if len(compatible) != n:
                preserve.append(finite(x, compatible))
            allowed.append(compatible)
        q_pred = both(preserve)
        for negate in (False, True):
            target = "qty_miss" if negate else "qty"
            term = "(not " + q_pred + ")" if negate else q_pred
            candidates = [p for p in survivors if
                          all(j in row for j, row in zip(p[1:], allowed)) != negate]
            archive.check(name + "_" + target, variables, theory | {"Q": term}, candidates)
        exact_order = both(f"(= {k} {j})" for j, k in enumerate(names, 1))
        for back in (False, True):
            suffix = "reordered" if back else "ordered"
            term = "(not " + exact_order + ")" if back else exact_order
            expected = [p for p in survivors if (list(p[1:]) != index) == back]
            archive.check(name + "_" + suffix, variables, theory | {"O": term}, expected)
    return [list(p[1:]) for p in survivors]


def chronology(archive):
    """Conditional ordering of three distinct events. Class membership is held fixed."""
    names = ["edit5", "edit6", "copy"]
    models = list(permutations([1, 2, 3]))
    base = {"T0": both(finite(n, [1, 2, 3]) for n in names),
            "T1": both(f"(not (= {a} {b}))" for n, a in enumerate(names) for b in names[n + 1:])}
    extras = {
        "S": ("(< copy edit5)", lambda e5, e6, c: c < e5),
        "V": ("(< edit6 copy)", lambda e5, e6, c: e6 < c),
        "up": ("(< edit6 edit5)", lambda e5, e6, c: e6 < e5),
        "down": ("(< edit5 edit6)", lambda e5, e6, c: e5 < e6),
        "late": ("(and (< edit5 copy) (< edit6 copy))", lambda e5, e6, c: e5 < c and e6 < c),
        "early": ("(and (< copy edit5) (< copy edit6))", lambda e5, e6, c: c < e5 and c < e6),
    }
    for subset in ((), ("S",), ("V",), ("S", "V"), ("S", "V", "up"),
                   ("S", "V", "down"), ("S", "V", "late"), ("S", "V", "early"),
                   ("S", "early"), ("V", "late"), ("S", "down"), ("V", "down")):
        terms = {k: extras[k][0] for k in subset}
        survivors = [m for m in models if all(extras[k][1](*m) for k in subset)]
        archive.check("time_" + ("_".join(subset) or "base"), names, base | terms, survivors)
