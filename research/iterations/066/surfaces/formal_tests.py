"""Finite placement tests and exact residuals. Run via check.py."""
from itertools import product
import json
import sys
import selection as q
import rank
import score

sys.path.insert(0, str(q.BASE / "iterations/063/physical/copy"))
from formal import Archive, both, either, finite  # noqa: E402


def complement(a, label, names, base, candidates, expression, predicate):
    for positive in (True, False):
        term = expression if positive else "(not " + expression + ")"
        rhs = [c for c in candidates if predicate(c) == positive]
        a.check(label + ("_yes" if positive else "_no"), names,
                base | {"claim": term}, rhs)


def block(a, label, names, base, survivors):
    rejected = {}
    for j, prior in enumerate(survivors, 1):
        clause = both(f"(= {name} {v})" for name, v in zip(names, prior, strict=True))
        rejected[f"exclude_{j}"] = "(not " + clause + ")"
        a.check(f"{label}_block_{j}", names, base | rejected, survivors[j:])


def surface(a, label, panel, target, rule):
    names = ["absent", "present"]
    cases = list(product((0, 1), repeat=2))
    domain = {"D_" + n: finite(n, (0, 1)) for n in names}
    a.check(label + "_base", names, domain, cases)
    records = [x for x in panel if x["choice"] != "-" and x[target] != "-"]
    hard, costs = {}, {}
    for x in records:
        i = int(score.fixed(x)[rule] == "L")
        val = int(x[target] == "L")
        hard[x["id"]] = f"(= {names[i]} {val})"
        costs[x["id"]] = (i, val)
    loss = {case: sum(case[i] != value for i, value in costs.values()) for case in cases}
    best = min(loss.values())
    a.check(label + "_strict", names, domain | hard, [case for case in cases if not loss[case]])
    terms = " ".join(f"(ite {expr} 0 1)" for expr in hard.values())
    total = f"(+ {terms})"
    opt = [case for case in cases if loss[case] == best]
    bounded = domain | {"minimum": f"(<= {total} {best})"}
    a.check(label + "_minimum", names, bounded, opt)
    a.check(label + "_better", names, domain | {"better": f"(< {total} {best})"}, [])
    complement(a, label + "_registered", names, bounded, opt,
               "(and (= absent 0) (= present 1))", lambda case: case == (0, 1))
    block(a, label, names, bounded, opt)
    return {"records": list(hard), "minimum": best, "optima": [list(case) for case in opt],
            "losses": {"".join(map(str, k)): v for k, v in loss.items()}}


def anchor(a, label, words, length):
    """Shared substring with identical offset and one flanking sign on each side."""
    names = ["slot", "sequence"]
    spans = {}
    for w in sorted(set(words)):
        spans[w] = [(j+1, w[j:j+length]) for j in range(1, len(w)-length)]
    keys = sorted({text for ws in spans.values() for _, text in ws} | ({q.TARGET} if length == 2 else set()))
    codes = {k: i for i, k in enumerate(keys)}
    offsets = sorted({j for ws in spans.values() for j, _ in ws})
    cases = list(product(offsets, sorted(codes.values())))
    domain = {"D_slot": finite("slot", offsets), "D_sequence": finite("sequence", codes.values())}
    a.check(label + "_base", names, domain, cases)
    clauses = {}
    for i, ws in enumerate(spans.values(), 1):
        clauses[f"form_{i}"] = either(
            f"(and (= slot {j}) (= sequence {codes[x]}))" for j, x in ws)
    survivors = [(j, k) for j, k in cases if all(
        w[j-1:j-1+length] == keys[k] and j >= 2 and j + length <= len(w) for w in spans)]
    a.check(label + "_common", names, domain | clauses, survivors)
    if length == 2:
        complement(a, label + "_pair", names, domain | clauses, survivors,
                   f"(and (= slot 3) (= sequence {codes[q.TARGET]}))",
                   lambda v: v == (3, codes[q.TARGET]))
    block(a, label, names, domain | clauses, survivors)
    return {"length": length, "codes": codes, "forms": list(spans),
            "survivors": [[j, keys[k]] for j, k in survivors]}


def run():
    archive = Archive()
    rows = score.read()
    f = rank.fields()
    stone = score.primary(rows)
    amended = [dict(r, surface=f.get(r["id"], {}).get("surface", r["surface"]))
               for r in rows if r in stone or r["id"] in ("TYZb4", "ZAZb3", "ZAZb34")]
    report = {}
    for label, panel, target, rule in [
        ("stone_surface", stone, "surface", "pair"),
        ("stone_form", stone, "table", "pair"),
        ("field_surface", amended, "surface", "pair"),
        ("field_sign", amended, "surface", "S"),
        ("field_open", amended, "surface", "opening"),
    ]:
        report[label] = surface(archive, label, panel, target, rule)
    groups = sorted(set(r["family"] for r in rows if r["pattern"] == "pair"))
    assert len(groups) == 6
    no_common = [g for g in groups if g != q.OPEN]
    witnesses = [r["family"] for r in rows if r["pattern"] == "pair" and f[r["id"]]["anchor"] == "left"]
    for label, collection, span in [
        ("single", groups, 1), ("double", groups, 2), ("triple", groups, 3),
        ("without_common", no_common, 2), ("left_edge", witnesses, 2),
        ("ATA_only", [g for g in groups if g.startswith(q.OPEN[:2])], 2),
        ("TI_variant", groups + ["𐘇𐘅𐘠𐙕𐘮𐘱"], 2),
    ]:
        report[label] = anchor(archive, label, collection, span)
    data, queries = archive.audit()
    data["interpretation"] = report
    return {"formal.json": json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + "\n",
            "surface.smt2": queries}


if __name__ == "__main__":
    for name, text in run().items():
        (q.HERE / name).write_text(text, encoding="utf-8")
