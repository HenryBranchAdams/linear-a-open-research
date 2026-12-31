"""Offline check of the five documents, the supplementary controls and the SMT."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re

from prepare import STAGES, ATTRIBUTION, SOURCE, blind
from roles import annotate
from liquids import generate
from grade import grade

HERE = Path(__file__).resolve().parent


def check():
    for row in (HERE / "COMMITMENTS.sha256").read_text().splitlines():
        digest, name = row.split()
        assert sha256((HERE/name).read_bytes()).hexdigest() == digest
    files = {s:json.loads((HERE/(s+".json")).read_text()) for s in STAGES}
    key = json.loads((HERE / "key.json").read_text())
    vocab = key["vocabulary"]
    ids = {uid:{k:v for k,v in d.items() if k in ("damos_id","heading","joins","url","liber")}
           for uid,d in key["documents"].items()}
    unmasked = {}
    for doc in files["typed"]["documents"]:
        lines = []
        for l in doc["lines"]:
            tokens = []
            for t in l["tokens"]:
                v = vocab[t["v"]] if t["t"] in ("word","item","unit") else t["v"]
                tokens.append(t | {"v":v})
            lines.append(dict(line=l["line"],tokens=tokens))
        unmasked[doc["id"]] = lines
    maps = {u:r["damos_id"] for u,r in ids.items()}
    for stage in STAGES:
        assert blind(unmasked, stage, ids, maps) == files[stage]
    assert maps == vocab
    assert annotate(ids, unmasked, vocab, SOURCE, ATTRIBUTION) == key
    assert len(key["numbers"]) == 73
    active = [n for n in key["numbers"] if n["active"]]
    assert len(active) == 72
    assert Counter(n["referent"] for n in active) == {"person":25,"nonperson":32,"unknown":15}
    # Distinguish one numeral counting two persons from two written numerals.
    assert sum(n["amount"] for n in active if n["referent"]=="person") == 26
    assert Counter(n["indicator"] for n in active if n["document"]=="D53974205") == {
        "MUL":7,"VIR":2,"*215VAS":3,"*216VAS":2,"*213VAS":6,"AUR+*213VAS":2}
    assert vocab["G64054021"]=="du-ni-jo"
    assert vocab["G68496545"]==vocab["I29493952"]=="VIR"
    assert vocab["G11818955"]==vocab["I66937235"]=="MUL"
    oil = [n for n in active if n["document"]=="D51093519"]
    totals = Counter()
    for row in oil:
        totals[(row["function"],row["indicator"])] += row["amount"]
    assert totals == {("entry","V"):19,("entry","S"):1,("entry","OLE+WE"):1,
                      ("summary","V"):1,("summary","S"):1,("summary","OLE+WE"):2}
    assert sum(n["amount"] for n in oil if n["indicator"]=="V" and
               n["function"]=="entry" and n["strict"]) == 15
    # Independent, retrospective controls from the source ledger. No source
    # images or licensed full texts are needed for replay.
    control = json.loads((HERE / "controls.json").read_text())
    gg = control["KN Gg 705"]["counts"]
    assert gg == [["*209VAS",1]]*3
    fp = control["KN Fp 1"]
    c = Counter()
    for _, unit, n in fp["rows"]:
        c[unit] += n
    assert c == {"OLE":1,"S":6,"V":8} and fp["summary"] == {"OLE":3,"S":2,"V":2}
    assert 18+6*6+8 == 3*18+2*6+2-6
    labels = ("qe-ra-si-ja","a-mi-ni-so-de / pa-si-te-o-i")
    analogies = [tuple(control["KN Fp "+i]["S_signs"][l] for l in labels)
                 for i in ("14","48")]
    assert analogies == [(1,2),(1,1)]
    grade()
    with TemporaryDirectory() as tmp:
        root = Path(tmp)/"liquids"
        generate(root)
        before = HERE / "liquids"
        saved = json.loads((before/"results.json").read_text())["cases"]
        current = json.loads((root/"results.json").read_text())["cases"]
        assert len(saved)==len(current)==50 and set(saved)==set(current)
        assert len(list((before/"queries").glob("*.smt2")))==50
        for k, v in current.items():
            assert v["status"] == saved[k]["status"]
            assert v.get("conflict") == saved[k].get("conflict")
            name = "queries/"+k+".smt2"
            assert (before/name).read_bytes()==(root/name).read_bytes()
            # The solver checks fresh witnesses. Replay the frozen rationals
            # too, robust against different choices of a satisfying model.
            from engine import read, ev, Q
            clauses = dict(re.findall(r"; ([^\n]+)\n\(assert (.*)\)", (root/name).read_text()))
            def validates(model, keys):
                d = {x:Q(y) for x,y in model.items()}
                return all(ev(read(clauses[p]), d) is True for p in keys)
            assert clauses
            if v["status"]=="sat":
                assert validates(saved[k]["values"], clauses)
            else:
                core = set(saved[k]["conflict"])
                assert core == set(saved[k]["delete_one"])
                for bad, model in saved[k]["delete_one"].items():
                    assert validates(model, core-{bad})
    print("Five roster objects, three masks, 72 active numeral slots and paired controls verified.")


if __name__ == "__main__":
    assert __debug__
    check()
