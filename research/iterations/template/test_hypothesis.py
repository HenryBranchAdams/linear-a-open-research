"""Worked C055 replay. Copy to a sibling campaign and replace premises and predictions.

Usage: python3 -B research/iterations/template/test_hypothesis.py OUTPUT_DIRECTORY
The output directory must be new. Nothing in the reference archive is changed.
"""
import json
from pathlib import Path
import sys

if not __debug__:
    sys.exit("Use normal Python, since the engine checks its witnesses with assertions.")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "055" / "formal"))
from engine import query, version

# HT 123a, fourth row, following C055 formal/REPORT.md and the alternatives there.
# The source has quantities 15, 4 + E, and a tail conventionally labelled J E.
# These clauses encode hypotheses about the signs and the account, not translations.
VARS = "j e"
BASE = {
    "J proper": "(and (> j 0) (< j 1))",
    "E positive": "(> e 0)",
    "JE additive proper": "(< (+ j e) 1)",
}
RATIO = "(= (+ 15 j e) (* 4 (+ 4 e)))"
# With J < 1 and E > 0 the signed difference 1 + 3E - J is positive.
# Ask whether that difference can be below one. This arbitrary tolerance
# is a sensitivity check with no independent evidence of scribal rounding.
TOLERANCE = "(< (- (* 4 (+ 4 e)) (+ 15 j e)) 1)"
CASES = {
    "baseline": (BASE, "sat"),
    "literal": ({**BASE, "exact row rule": RATIO}, "unsat"),
    "relaxed": ({**BASE, "difference below one": TOLERANCE}, "sat"),
    "necessity": ({**BASE, "negate positive discrepancy": "(<= (- (* 4 (+ 4 e)) (+ 15 j e)) 0)"}, "unsat"),
}


def solve(out):
    out.mkdir(parents=True, exist_ok=False)
    results = {}
    for key, (clauses, expected) in CASES.items():
        answer = query(VARS, clauses, out / f"{key}.smt2")
        if answer["status"] != expected:
            raise ValueError(f"{key} differs from prediction: {answer}")
        if answer["status"] == "unsat":
            core = clauses.copy()
            for name in clauses:
                subset = {k: v for k, v in core.items() if k != name}
                if query(VARS, subset)["status"] == "unsat":
                    core = subset
            witnesses = {}
            for name in core:
                subset = {k: v for k, v in core.items() if k != name}
                trial = query(VARS, subset)
                if trial["status"] != "sat":
                    raise ValueError(f"Deletion failed: {name}")
                witnesses[name] = trial["values"]
            answer.update(conflict=list(core), deletion_witnesses=witnesses)
        results[key] = answer
        print(key, answer["status"])
    (out / "results.json").write_text(json.dumps(
        {"z3": version, "results": results}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    solve(Path(sys.argv[1]))
