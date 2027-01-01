"""Influence of different editorial decisions on reused formulas."""
import json
import hashlib
from pathlib import Path
import re
import sys

from forecast import RULES, call
from grade import HERE, data, table, write
from model import chosen, enumerate_pointers, forced, score, setup
from reader import docs


def crosswalk(source, register):
    rows = docs(source)
    raw = register.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "fdf8eebfcb128241e07e14188f7ffc2603b8f7d0c702716b968ba0d35fa90f95"
    records = [r for r in json.loads(raw)["data"] if r[2] == "Pylos" and r[9] == "Fr"]
    a = {int(r["heading_short"].split()[-1]):r for r in rows.values()}
    b = {r[13]:r for r in records}
    assert len(a) == len(b) == len(rows) == len(records) == 51
    assert set(a)-set(b) == {1214} and set(b)-set(a) == {1479}
    assert b[1479][1] == 5052 and a[1214]["id"] == "4676"
    assert a[1214]["find_area"].endswith("23") and b[1479][4] == "Room 38"
    for k in a.keys() & b.keys():
        assert len(set(re.findall(r"\d{3,}", a[k]["inventory"])) & set(re.findall(r"\d{3,}", b[k][8]))) == 1
    for row in table("objects.tsv"):
        n = int(row["fr"])
        assert row["athens"] in a[n]["inventory"] and row["athens"] in b[n][8]
        assert row["liber"] == str(b[n][1])
        assert row["damos_hand"] == a[n]["scribe"]
        assert row["liber_hand"] == b[n][5].replace("—", "-")
        assert a[n]["find_area"].endswith("Room "+row["room"]) and b[n][4] == "Room "+row["room"]


def variants():
    obj = {int(r["fr"]):r for r in table("objects.tsv")}
    docs = [r for r in data() if r["run"] == "base"]
    negative, = [r for r in data() if r["fr"] == 1203]
    result = []
    for method in ("liber_hand", "by_room", "with_1203", "supply_WE", "qualified_joins"):
        candidates = docs + ([negative] if method == "with_1203" else [])
        def filtered(r):
            info = obj[r["fr"]]
            if method == "liber_hand":
                return info["liber_hand"] == "-"
            if method == "qualified_joins":
                return r["fr"] in (1206, 1219, 1225)
            return False
        def words(r):
            return tuple("pa-ko-we" if method == "supply_WE" and w == "pa-ko" else w for w in r["words"])
        retained = [r for r in candidates if not filtered(r)]
        for test in retained:
            n = test["fr"]
            if n != 1203 and not test["core"]:
                continue
            frames = set()
            for r in retained:
                j = r["fr"]
                if method == "liber_hand" and obj[j]["liber_hand"] == obj[n]["liber_hand"]:
                    continue
                if method == "by_room" and obj[j]["room"] == obj[n]["room"]:
                    continue
                if words(r) != words(test):
                    frames.add(words(r))
            picks = call(words(test), frames)
            for k, w in zip(RULES, picks, strict=True):
                success = w != "-" and words(test).index(w)+1 in test["core"]
                result.append([method, n, len(frames), k, w, "skip" if w == "-" else
                               ("hit" if success else "miss")])
    # All-frames frequency hypothesis, re-run on alternative observations.
    rows, gold = setup()
    tables = []
    for label in ("base", "supply_WE", "with_1203", "merge_NO_NA", "earlier_1219"):
        changed = {
            "supply_WE": {"pa-ko": "pa-ko-we"},
            "merge_NO_NA": {"wa-no-so-i": "wa-na-so-i"}
        }.get(label, {})
        edited = [(k, tuple("po-se-da-i-jo" if label == "earlier_1219" and k == 1219 and
                            w == "po-se-da-o-ne" else changed.get(w, w) for w in ws)) for k, ws in rows]
        if label == "with_1203":
            edited.insert(0, (1203, negative["words"]))
        cases = list(enumerate_pointers(edited, {k for k, _ in edited}))
        values = [len(chosen(edited, x)) for x in cases]
        best = min(values)
        opt = [x for x, c in zip(cases, values, strict=True) if c == best]
        tables.append([label, len(cases), best, len(opt), " ".join(sorted(forced(edited, opt))) or "-",
                       json.dumps(score(edited, gold, opt), separators=(",", ":"))])
    return {"editions.tsv": write(["branch", "fr", "training", "rule", "call", "grade"], result),
            "edited_models.tsv": write(["branch", "all", "best", "optima", "forced",
                                       "hist_against_final_positions"], tables)}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    if len(sys.argv) > 1:
        crosswalk(Path(sys.argv[1]), Path(sys.argv[2]))
    for filename, content in variants().items():
        (HERE / filename).write_text(content)
