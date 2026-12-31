"""Rebuild reference annotations, audit the split, commitments and revisions offline."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent


def verify(directory):
    from roles import key
    from prepare import ATTRIBUTION, SOURCE, opaque, VOCAB
    d = Path(directory)
    for row in (d / "COMMITMENTS.sha256").read_text().splitlines():
        digest, name = row.split()
        assert sha256((d / name).read_bytes()).hexdigest() == digest, name
    revisions = d / "revisions.json"
    rhash = sha256(revisions.read_bytes()).hexdigest()
    assert rhash == "aaab86606aaa227848dd1e17e6cd7b08e754eafbef3195851bad571d02ff9a5c"
    assert rhash in (d / "REVISIONS_PLAN.md").read_text()
    gold = json.loads((d / "key.json").read_text())
    by_id, rows, used_ids, hands, places = {}, {}, set(), set(), {}
    orders = {"Ma": [], "Ta": []}
    VOCAB.clear()
    for fold in ("development", "holdout"):
        blind = json.loads((d / (fold + ".json")).read_text())
        assert blind["attribution"] == ATTRIBUTION and blind["schema"] == 1
        for doc in blind["documents"]:
            uid = doc["id"]
            assert uid not in by_id
            by_id[uid] = doc
            rec = gold["documents"][uid]
            series, sid = rec["series"], rec["damos_id"]
            assert rec["split"] == fold and opaque("D", sid) == uid
            orders[series].append((sha256(("C062-PY-v1/" + sid).encode()).hexdigest(), int(sid), fold))
            assert rec["physical_direction"] == "unknown"
            codes = [doc["place"], doc["hand"]]
            codes += [t["v"] for l in doc["lines"] for t in l["tokens"]
                      if t["t"] in ("unit", "word", "item")]
            for code in codes:
                assert opaque(code[0], gold["vocabulary"][code]) == code
            hands.add(doc["hand"])
            assert places.setdefault(doc["place"], series) == series
            pieces = [rec["number"]] + list(map(int, re.findall(r"(?:\+|\[\+\])\s*(\d+)", rec["joins"] or "")))
            assert not set(pieces).intersection(used_ids)
            used_ids.update(pieces)
            raw = dict(id=sid, heading_short=rec["heading_short"], joins=rec["joins"], permalink=rec["url"])
            rows[uid] = (raw, rec["number"], series, fold)
    assert len(hands) == 1 and len(places) == 6
    assert len(orders["Ma"]) == 18 and len(orders["Ta"]) == 13
    for series, values in orders.items():
        for rank, (_, _, fold) in enumerate(sorted(values)):
            assert (fold == "holdout") == (rank < (len(values)+1)//3)
    assert key(rows, by_id, VOCAB, ATTRIBUTION, SOURCE) == gold
    assert len(gold["occurrences"]) == 371
    assert sum(not e["active"] for e in gold["occurrences"]) == 9
    assert len(gold["numerical_links"]) == 19
    # Do not repair inconsistent figures. An omitted role has no pointer.
    mismatches = []
    for link in gold["numerical_links"]:
        uid = link["document"]
        lines = {l["line"]:l["tokens"] for l in by_id[uid]["lines"]}
        terms = []
        for name in ("assessment", "payment", "shortfall", "nonpayment", "other"):
            if link[name] is not None:
                line, i = link[name]
                t = lines[line][i]
                assert t["t"] == "number" and "erased" not in t["flags"]
                terms.append(t["v"])
        if terms[0] != sum(terms[1:]):
            mismatches.append((rows[uid][1], VOCAB[link["item"]], terms[0], sum(terms[1:])))
    assert sorted(mismatches) == [(346, "ME", 400, 440), (393, "*152", 12, 11), (393, "O", 5, 8)]
    inspected, edited, moves = set(), set(), Counter()
    for obj in json.loads(revisions.read_text())["documents"]:
        uid = obj["document"]
        assert uid not in inspected
        inspected.add(uid)
        assert (obj["number"], obj["series"]) == rows[uid][1:3]
        lines = {l["line"]:l["tokens"] for l in by_id[uid]["lines"]}
        for change in obj["changes"]:
            point = (uid, change["line"], change["index"])
            assert point not in edited
            edited.add(point)
            t = lines[point[1]][point[2]]
            assert t["t"] == "number" and t["v"] == change["after"]
            assert "erased" not in t["flags"]
            sign = {1 if t["v"] > old else -1 if t["v"] < old else 0 for old in change["before"]}
            assert len(sign) == 1
            moves[(change["grade"], sign.pop())] += 1
    assert inspected == set(by_id)
    assert moves == {("explicit", -1):6, ("possible", -1):2, ("inferred", 1):1}
    print("PY benchmark verified: 31 objects, 371 wording occurrences, 19 comparisons, 9 apparatus candidates.")


if __name__ == "__main__":
    assert __debug__
    verify(HERE if len(sys.argv)==1 else sys.argv[1])
