"""Reproduce the PY En forecasts, alignment sensitivity and revision models."""
import itertools
import json
import re
import sys
from collections import Counter
from pathlib import Path

import evidence
from evidence import HERE, qty
import formal


def source_id(s):
    return s["source"] + "." + s["line"]


def role(text):
    return next((w for w in text.split(",") if w.startswith("do-e-")), None)


def usable_name(s, t):
    return s["party_quality"] == "secure"


def usable_amount(s, t):
    # LiBER qualifies Eo 160.4 T and En 74.7 V 3 and .8 3.
    return s["amount_quality"] == "secure" and source_id(s) != "160.4" and t["line"] not in ("7", "8")


def score(pairs):
    pairs = list(pairs)

    def count(check, include=lambda s, t: True):
        tests = [check(s, t) for s, t in pairs if include(s, t)]
        return [sum(tests), len(tests)]

    def name(s, t):
        return s["party"] == t["label"]

    def quantity(s, t):
        return qty(s) == qty(t)

    def status(s, t):
        return role(s["descriptor"]) == role(t["descriptor"])

    def typed(s, t):
        return bool(role(s["descriptor"]))

    def strict_initial(s, t):
        return usable_name(s, t) and source_id(s) not in ("247.2", "276.5")

    return {
        "D": count(name),
        "D_strict_initial": count(name, strict_initial),
        "D_predeclared_variant": count(lambda s, t: name(s, t) or (
            s["party"] == "ta-ra-to" and t["label"] == "ta-ra2-to")),
        "Y_or_header": count(lambda s, t: t["label"] in (
            s["Y"], {"160": "pi-ke-re-wo", "247": "a3-ti-jo-qo", "276": "ru-*83-o"}[s["source"]])),
        "descriptor_with_TE_O_JO": count(lambda s, t: (
            s["descriptor"].replace("te-o,", "te-o-jo,") == t["descriptor"])),
        "secure_D_and_quantity_strict_initial": count(lambda s, t: name(s, t) and quantity(s, t),
                                                      lambda s, t: strict_initial(s, t) and usable_amount(s, t)),
        "D_secure": count(name, usable_name),
        "Y": count(lambda s, t: s["Y"] == t["label"]),
        "Y_one_substitution": count(lambda s, t: formal.distance(s["Y"], t["label"]) <= 1),
        "status": count(status, typed),
        "status_ending_written": count(status, lambda s, t: typed(s, t) and t["line"] != "9"),
        "descriptor": count(lambda s, t: s["descriptor"] == t["descriptor"]),
        "raw_quantity": count(quantity),
        "secure_quantity": count(quantity, usable_amount),
        "D_and_quantity": count(lambda s, t: name(s, t) and quantity(s, t)),
        "secure_D_and_quantity": count(lambda s, t: name(s, t) and quantity(s, t),
                                       lambda s, t: usable_name(s, t) and usable_amount(s, t)),
        "written_interest": count(lambda s, t: t["clause"] == "interest",
                                  lambda s, t: t["line"] not in ("3", "6", "15")),
        "interest_with_supply": count(lambda s, t: t["clause"] == "interest"),
    }


def permutation_audit(left, right):
    """Align within a block without rates or a numerical sign distance."""
    n = len(left)
    scores = Counter()
    by_tuple = []
    strict = []
    by_names = []
    ordered = tuple(range(n))
    for mapping in itertools.permutations(ordered):
        paired = list(zip(left, [right[i] for i in mapping], strict=True))
        nc = sum(s["party"] == t["label"] for s, t in paired)
        yc = sum(s["Y"] == t["label"] for s, t in paired)
        ac = sum(qty(s) == qty(t) for s, t in paired)
        sc = sum(qty(s) != qty(t) and usable_amount(s, t) for s, t in paired)
        scores[nc, yc, ac] += 1
        if ac == n:
            by_tuple.append(mapping)
        if sc == 0:
            strict.append(mapping)
        if all(formal.distance(s["party"], t["label"]) <= 1 for s, t in paired):
            by_names.append(mapping)
    max_names = max(k[0] for k in scores)
    shifts = [ordered[i:] + ordered[:i] for i in ordered]
    cyclic = [sum(left[j]["party"] == right[i]["label"] for j, i in enumerate(p)) for p in shifts]
    best = [p for p in by_names if sum(left[j]["party"] == right[i]["label"]
                                          for j, i in enumerate(p)) == max_names]
    assert len(best) == 1
    test = best[0]
    return {
        "permutations": sum(scores.values()),
        "by_quantities_with_supply": len(by_tuple),
        "by_secure_quantities_allow_missing": len(strict),
        "max_exact_names": max_names,
        "maps_at_max": sum(v for (n, _, _), v in scores.items() if n == max_names),
        "max_Y": max(k[1] for k in scores),
        "cyclic_exact_by_source_shift": cyclic,
        "maps_at_one_sign": len(by_names),
        "one_sign_target_lines_per_source": [right[i]["line"] for i in test],
        "one_sign_map": [x + 1 for x in test],
        "all_one_sign_maps": [[x + 1 for x in p] for p in by_names],
        "one_sign_quantities": [sum(qty(left[i]) == qty(right[j]) for i, j in enumerate(p))
                                 for p in by_names],
    }


def evaluate():
    f, h = evidence.load()
    src = {s: [r for r in f if r["source"] == s] for s in ("160", "247", "276")}
    blocks = []
    for row in (t for t in h if t["en"] == "74"):
        if row["kind"] == "header":
            blocks.append([row])
        elif row["kind"] != "space":
            blocks[-1].append(row)
    assert len(blocks) == len(src) == 3
    assert all(b[1]["kind"] == "group" and all(t["kind"] == "detail" for t in b[2:]) for b in blocks)
    matches = {
        s: next(b for b in blocks if b[0]["label"] == rows[0]["party"])
        for s, rows in src.items()
    }
    assert len({b[0]["line"] for b in matches.values()}) == 3
    # Cardinality, used alone, yields the same three correspondences.
    distinct = [p for p in itertools.permutations(blocks)
                if all(len(src[s]) == len(b) for s, b in zip(src, p, strict=True))]
    assert distinct == [tuple(matches.values())]
    details = {"ordered": [], "reversed": [], "one_sign": []}
    blocks_out = {}
    archive = formal.Archive()
    for s, rows in src.items():
        block = matches[s]
        left, right = rows[2:], block[2:]
        assert len(left) == len(right)
        panel = permutation_audit(left, right)
        z = formal.copy_map(archive, "eo" + s, left, right, lambda a, b: qty(a) == qty(b))
        assert panel["all_one_sign_maps"] == z
        for name, targets in [("ordered", right), ("reversed", right[::-1]),
                              ("one_sign", [right[i - 1] for i in panel["one_sign_map"]])]:
            pairs = list(zip(left, targets, strict=True))
            details[name].extend(pairs)
            panel[name] = score(pairs)
        panel["header"] = {
            "observed_line": block[0]["line"], "name": rows[0]["party"] == block[0]["label"],
            "descriptor": rows[0]["descriptor"] == block[0]["descriptor"],
            "quantity_with_supply": qty(rows[0]) == qty(block[0]),
            "group_index_name": block[1]["label"] == rows[1]["party"],
            "predicted_group_clause": "early", "observed_group_clause": block[1]["clause"],
        }
        blocks_out[s] = panel

    # Negative test: allow any detail in each other block, with no offset penalty.
    cross = []
    for s, rows in src.items():
        for a in rows[2:]:
            for other, block in matches.items():
                if s == other:
                    continue
                for b in block[2:]:
                    cross.append((a, b))
    negatives = score(cross)
    # Singleton alignment uses a full name or its initial preserved sequence, never amount.
    singles = [r for r in f if r["destination"] == "467"]
    actual = [t for t in h if t["en"] == "467" and t["kind"] == "header"]
    reduced = {}
    for row in singles:
        (candidate,) = [t for t in actual if t["label"] == row["party"]
                        or t["label"].startswith(row["party"] + "-")]
        reduced[row["source"]] = {
            "line": candidate["line"],
            "exact_name": row["party"] == candidate["label"],
            "exact_descriptor": row["descriptor"] == candidate["descriptor"],
            "amount_with_supply": qty(row) == qty(candidate),
            "source_amount_secure": row["amount_quality"] == "secure",
        }
    assert len({x["line"] for x in reduced.values()}) == 3
    formal.chronology(archive)
    solver, queries = archive.audit()
    result = {
        "forecast_sha256": evidence.FORECAST, "blocks": blocks_out, "isolated": reduced,
        "written": {key: [sum(t["en"] == key and t["kind"] != "space" for t in h),
                          sum(t["en"] == key and t["kind"] == "space" for t in h)]
                    for key in ("74", "467")},
        "pooled": {k: score(v) for k, v in details.items()},
        "other_blocks_all_pairs": {k: negatives[k] for k in
                                   ("D", "Y", "raw_quantity", "D_and_quantity", "secure_D_and_quantity")},
        "solver": solver,
    }
    return result, queries


def check(path=None):
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    if path:
        evidence.validate(path)
    result, queries = evaluate()
    assert queries == (HERE / "copy.smt2").read_text(encoding="utf-8")
    saved = json.loads((HERE / "scores.json").read_bytes())
    # Deletion witnesses can differ between builds. The engine checks all fresh
    # models exactly. The stored witnesses are checked against their own clauses.
    assert result["solver"].pop("solver")
    assert saved["solver"].pop("solver")
    for name, row in result["solver"]["queries"].items():
        if "deletion_witnesses" not in row:
            continue
        case = queries.split("; " + name + "\n", 1)[1].split("(reset)", 1)[0]
        clauses = dict(re.findall(r"; ([^\n]+)\n\(assert (.+)\)", case))
        for edition in (row, saved["solver"]["queries"][name]):
            witnesses = edition.pop("deletion_witnesses")
            assert set(witnesses) == set(edition["core"])
            for deleted, model in witnesses.items():
                env = {k: formal.Fraction(v) for k, v in model.items()}
                assert all(formal.engine.ev(formal.engine.read(clauses[k]), env)
                           for k in edition["core"] if k != deleted)
    assert result == saved
    print("En/Eo copy", result["written"], "D→D", result["pooled"]["ordered"]["D"],
          "Y→D", result["pooled"]["ordered"]["Y"], len(result["solver"]["queries"]), "SMT cases")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
