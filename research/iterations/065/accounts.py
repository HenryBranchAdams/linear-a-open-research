"""C065. Replay the committed forecasts and reconstruct two complete signed histories.

The inputs are observations with explicit variant flags. No missing sign is
supplied by computing a quantity. The reader is a check on indices and
collation, not a substitute for the line divisions on the plates.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "061"))
from proof import Study  # noqa E402

DM, MN, SA, KU, DI, QE, QA = "DA-ME MI-NU-TE SA-RU KU-NI-SU DI-DE-RU QE-RA₂-U QA-RA₂-WA".split()
ABCDE = (DM, MN, SA, KU, DI)
A = dict(zip((*ABCDE, QE), (10, 10, 20, 10, 10, 7)))
B = dict.fromkeys((SA, DM, MN, KU, DI, QE), 10)
C = {KU: 20, SA: 20, DI: 20, QA: 10, DM: 20, MN: 20}
TARGET = "HT86a"
FACES = ("HT95a", "HT95b", TARGET)


def verify_reader():
    d = runpy.run_path(str(HERE.parent / "061/corpus.py"))["reader"]()
    for face, ledger, ptr in zip(FACES, (A, B, C),
                                 ((4, 7, 10, 13, 16, 19), (3, 10, 13, 16, 19, 22),
                                  (3, 7, 10, 13, 21, 25))):
        tokens = d[face]["tokens"]
        for (name, number), n in zip(ledger.items(), ptr, strict=True):
            assert name == tokens[n][2]
            mark = tokens[n + 1][1]
            j = 1
            if face == TARGET and name in (KU, DM):
                assert mark == ("𐛷" if name == KU else "𐛳")
                j += 1
            assert tokens[n + j][1] == {7: "𐄍", 10: "𐄐", 20: "𐄑"}[number]
    t = d["HT120"]["tokens"]
    assert t[3][2] == DM and t[4][1] == "𐛷" and t[5][1] == "𐄖𐄊"
    assert t[7][1] == "𐛭" and t[8][1] + t[9][1] == "𐄕𐄈𐝆𐝀"
    return d


def forecasts(a, b, split):
    """No order-dependent imputation of an unreadable first amount."""
    return {
        "sum": a + b, "separate": a if split else a + b,
        "lot20": 20, "lot10": 10, "twice_a": 2*a, "twice_b": 2*b,
        "mean": Q(a+b, 2), "a_less_b": a-b, "b_less_a": b-a,
    }


def score(me, ten, merger):
    a = A.copy()
    b = B.copy()
    if not me:
        b["DA-ZA"] = b.pop(DM)
    if not ten:
        del b[SA]
    if merger:
        a[QA], b[QA] = a.pop(QE), b.pop(QE)
    comparable = [n for n in C if n in a and n in b]
    by_row = {n: forecasts(a[n], b[n], n == SA) for n in comparable}
    perf = {}
    for rule in next(iter(by_row.values())):
        predicted = {n: row[rule] for n, row in by_row.items()}
        # The common-lot rule explicitly extrapolates to unpaired rows.
        if rule in ("lot20", "lot10"):
            predicted = dict.fromkeys(C, int(rule[3:]))
        hits = [n for n in predicted if predicted[n] == C[n]]
        perf[rule] = dict(predicted={n: str(v) for n, v in predicted.items()},
                          hits=hits, comparable_hits=sum(n in hits for n in comparable),
                          full_hits=len(hits), miss=[n for n in predicted if n not in hits],
                          uncovered=[n for n in C if n not in predicted])
    # Randomly exchange names of all comparable HT 86 rows. Count occurrences,
    # including ties. Each permutation is a perturbation, not a sampling model.
    hist = {r: Counter() for r in perf}
    for p in permutations(comparable):
        for r, z in perf.items():
            hist[r][sum(Q(z["predicted"][n]) == C[m]
                        for n, m in zip(comparable, p))] += 1
    return dict(me=me, ten=ten, merger=merger, comparable=comparable,
                uncarried_a=sorted(set(a)-set(C)), uncarried_b=sorted(set(b)-set(C)),
                scores=perf, exchange={r: dict(sorted(h.items())) for r, h in hist.items()})


def transfer():
    """HT 120 DA-ME. Compare exact sign and amount. Varying is a wide complement."""
    risks = {}
    for k, variant, amount in (("due", 580, 20), ("instalment", 580, 10),
                               ("other", None, None)):
        def marks(v, n):
            return [v == variant, n == amount] if amount else [v != 580, n not in (10, 20)]
        risks[k] = dict(DAME=marks(584, 74), before=None,
                        following_A574=marks(574, "62 JA"))
    return risks


def conservation():
    """Selected coincidence. All ways of deleting postings to get the same grand amount."""
    cells = [(f, n, v) for f, d in (("a", A), ("b", B)) for n, v in d.items()]
    off = sum(A.values()) + sum(B.values()) - sum(C.values())
    cuts = [p for k in range(len(cells)+1) for p in combinations(cells, k)
            if sum(v for _, _, v in p) == off]
    assert off == 17 and len(cuts) == 10
    whole = [n for n in A if A[n]+B[n] == off]
    assert whole == [QE]
    # In the latter solution there is NO literal matching QA row in either input.
    delta = {n: A.get(n, 0) + B.get(n, 0) - C[n] for n in C}
    assert {k: x for k, x in delta.items() if x} == {SA: 10, QA: -10}
    return dict(excess=off, possible_exclusions=cuts, dropped_both=whole,
                unexplained_even_after_dropping=delta)


def histories(save):
    """Solve on the entire 18-posting observation, with independent parties.

    S=1 for movement into an account, S=-1 for outward movement, S=0
    for registration with no movement. U=1 treats 86 as a schedule and
    95 as two rounds. U=0 treats the three groups as separate postings.
    T=1 includes b.1 in consolidation. W is a signed *shortfall in count*
    on the SA line (negative for excess) in schedule units.
    """
    posts = [(f+str(i), n, q) for f, d in zip("abc", (A, B, C))
             for i, (n, q) in enumerate(d.items())]
    variables = "S U T W " + " ".join(f"{k} d{k}" for k, _, _ in posts)
    study = Study(HERE/"histories", variables, write=save)
    obs = {k+"_written": f"(= {k} {q})" for k, _, q in posts}
    obs.update(direction="(or (= S 0) (= S 1) (= S (- 1)))",
               event="(or (= U 1) (= U 0))", include="(or (= T 1) (= T 0))")
    for k, _, _ in posts:
        active = "(= U 0)" if k.startswith("c") else "(= 1 1)"
        obs[k+"_delta"] = (f"(= d{k} (ite (and {active} (= S 1)) {k} "
                           f"(ite (and {active} (= S (- 1))) (- {k}) 0)))")
    slots = {f: {n: k for k, n, q in posts if k[0] == f} for f in "abc"}
    for i, n in enumerate(ABCDE):
        x, y, z = (slots[f][n] for f in "abc")
        if n == SA:
            obs["SA_scope"] = f"(=> (= U 1) (= {z} (+ {x} (ite (= T 1) {y} 0) W)))"
        else:
            obs[f"balanced_{i}"] = f"(=> (= U 1) (= {z} (+ {x} {y})))"
    obs["independent"] = "(=> (= U 0) (and (= W 0) (= T 1)))"
    sat, no = "sat", "unsat"
    study.test("base", obs, sat)
    study.pair("one_schedule", obs, "(= U 1)", sat, sat)
    study.pair("exhaustive_exact", obs, "(and (= U 1) (= T 1) (= W 0))", no, sat)
    study.pair("split_required", dict(obs, schedule="(= U 1)", balanced="(= W 0)"),
               "(= T 0)", sat, no)
    study.pair("admit_excess", dict(obs, schedule="(= U 1)", all_b="(= T 1)"),
               "(= W (- 10))", sat, no)
    # A real receipt would require an independent, directed custody event.
    book = {}
    for u, t, w in ((0, 1, 0), (1, 0, 0), (1, 1, -10)):
        key = f"model_{u}_{t}"
        base = dict(obs, model=f"(= U {u})", scope=f"(= T {t})")
        study.test(key, base, sat)
        study.pair(key+"_received", base, "(= S 1)", sat, sat)
        study.pair(key+"_issued", base, "(= S (- 1))", sat, sat)
        study.pair(key+"_no_delivery", base, "(= S 0)", sat, sat)
        study.pair(key+"_witnessed", dict(base, documented_arrival="(> da0 0)"),
                   "(= S 1)", sat, no)
        records = {}
        for tag, s in (("received", 1), ("issued", -1), ("no_delivery", 0)):
            rec = dict(S=str(s), U=str(u), T=str(t), W=str(w))
            changes = Counter()
            for k, n, q in posts:
                delta = s*q if u == 0 or k[0] != "c" else 0
                rec[k], rec["d"+k] = str(q), str(delta)
                changes["central"] += delta
                changes[n] -= delta
            from proof import verify
            verify(variables, base, rec)
            assert sum(changes.values()) == 0
            assert changes["central"] == s*(127 if u else 237)
            records[tag] = dict(full_witness=rec, counterpart_changes=changes)
        book[key] = records
    study.finish()
    return book


def main(save=False):
    verify_reader()
    cases = [score(*t) for t in product((True, False), repeat=3)]
    assert [z["scores"]["sum"]["comparable_hits"] for z in cases[:2]] == [4, 4]
    assert cases[1]["exchange"]["sum"] == {4: 120}
    assert cases[1]["exchange"]["separate"] == {5: 120}
    result = dict(cases=cases, external=transfer(), global_check=conservation(),
                  flows=histories(save))
    out = HERE/"accounts.json"
    s = json.dumps(result, ensure_ascii=False, indent=1)+"\n"
    if save:
        out.write_text(s)
    else:
        assert s == out.read_text()
    print("ME, numeric b.1, distinct final labels. Hits on paired / all six")
    for k, v in cases[1]["scores"].items():
        print(k, v["comparable_hits"], v["full_hits"])
    print("Eight readings, controls, HT 120 and complete ledger reversals checked")


if __name__ == "__main__":
    assert __debug__ and sys.argv[1:] in ([], ["--save"])
    main("--save" in sys.argv)
