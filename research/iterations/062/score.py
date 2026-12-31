"""Score the two pre-key prediction files. Exact fractions, each fold separately."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from statistics import median
import argparse
import json
import random
import predict as p

ROOT = p.HERE
RECORD = ROOT / "scores.json"
TRANSLATE = {"assessed_locality":"district","settlement":"payment","residual":"shortfall",
             "exemption":"nonpayment","prior_balance":"arrears","affected_group":"party",
             "qualifier":"qualifier"}
ROLE = {"person":"handler", "locality":"place", "supervisor":"collector"}
REG = {"Dk":"output","Ak":"control"}


def read(file):
    return json.loads((ROOT/file).read_text())


def provenance():
    for folder, files, record in [
        ("benchmark", ["prepare.py","roles.py","development.json","holdout.json","key.json"], "COMMITMENTS.sha256"),
        ("benchmark", ["revisions.json"], "REVISIONS_PLAN.md"),
        ("flocks", ["mask.py","key.json","development.json","test.json","roles.json","roles.py","CHALLENGE.md"],
         "FREEZE.md"),
    ]:
        reg = (ROOT/folder/record).read_text()
        for f in files:
            assert sha256((ROOT/folder/f).read_bytes()).hexdigest() in reg,(folder,f)
    assert sha256((ROOT/"predictions.json").read_bytes()).hexdigest() == (
        "f865052ecdb2446c452dfe274c4b7a3a205e2c63091f137aed7935466f003de9")


def tab(rows):
    return dict(sorted(Counter(rows).items()))


def board(rows):
    """Rows are (object id, known, called or None). Entire-object hits include no abstention."""
    d = defaultdict(list)
    for oid,expected,answer in rows:
        d[oid].append(answer is not None and expected==answer)
    return dict(n=len(rows), correct=sum(e==a for _,e,a in rows if a is not None),
                skip=sum(a is None for _,_,a in rows), objects=len(d), full=sum(all(v) for v in d.values()))


def crossed(rows):
    """Every other object supplies an equally weighted alternative answer for each position.
    With one position per record this is the mean score over all fixed-point-free shuffles.
    """
    ratio = []
    for doc,_,call in rows:
        replies = [obs for other,obs,_ in rows if doc != other]
        if replies:
            ratio.append(Q(sum(x==call for x in replies),len(replies)))
    return dict(expected_hits=str(sum(ratio)) if ratio else None, comparable=len(ratio))


def families(data,truth):
    rows = [(o,truth[o],r["family"]) for o,r in data.items()]
    return dict(score=board(rows), table=tab(f"{e} -> {y}" for o,e,y in rows))


def people(kn):
    out = {}
    for layer in ("direct","lexical","adjectival","flagged"):
        rows = [r for r in read("flocks/roles.json")["rows"] if r["layer"]==layer and r["doc"] in kn]
        observed = []
        for r in rows:
            o = r["doc"]
            calls = [v for v in kn[o]["calls"] if (v["row"],v["pos"][1])==(r["lineIndex"],r["x"])]
            assert len(calls)<=1
            w = calls[0] if calls else {}
            if w:
                assert w["v"]==r["code"]
            observed.append((o,r["role"],ROLE.get(w.get("role")),ROLE.get(w.get("reuse")),r["code"]))
        rev = {"handler":"place","place":"handler","collector":"collector",None:None}
        out[layer] = dict(
            score=board([(o,r,a) for o,r,a,b,c in observed]),
            pairs=board([(o,r,a) for o,r,a,b,c in observed if r!="collector"]),
            swap=board([(o,r,rev[a]) for o,r,a,b,c in observed if r!="collector"]),
            reuse=board([(o,r,b) for o,r,a,b,c in observed if r!="collector"]),
            types=board([(c,r,a) for o,r,a,b,c in observed]),
            matrix=tab(f"{r} -> {a}" for o,r,a,b,c in observed),
        )
    return out


def kn_scores(kn):
    key = read("flocks/key.json")
    docs = key["documents"]
    actual = {o:REG.get(v["group"],"count") for o,v in docs.items()}
    results = dict(register=families(kn,actual), people=people(kn))
    status = [p.SHORT,p.A,p.B]
    results["term_map"] = {w:key["symbols"][w] for w in status}
    results["status_occurrences"] = tab(f"{c['v']} {actual[o]} {'qualified' if c['flags'] else 'clear'}"
        for o,d in kn.items() for c in d["calls"] if c["v"] in status)
    results["status_objects"] = tab(f"{w} {fam}" for o,w,fam in
        {(o,c["v"],actual[o]) for o,d in kn.items() for c in d["calls"] if c["v"] in status and not c["flags"]})
    results["errors"] = []
    for level in ("strict", "inclusive"):
        dest = results[level] = {}
        def keep(z):
            return z["strict"] or level=="inclusive"
        def readings(name):
            return [(o,d["reading"]) for o,d in kn.items()
                    if d["family"]==name and d["reading"] and keep(d["reading"])]
        for tag,subset in [("multi",lambda r:not r["single"]),("repeated",lambda r:r["repeated"]),
                           ("single",lambda r:r["single"])]:
            samples = [(o,v) for o,v in readings("count") if subset(v)]
            rows = [(o,v["target"]["v"],v["forecast"]) for o,v in samples]
            dest[tag] = dict(
                score=board(rows), shuffle=crossed(rows),
                by50=board([(o,v["target"]["v"],v["by50"]) for o,v in samples]),
                by10=board([(o,v["target"]["v"],v["by10"]) for o,v in samples]),
                median=board([(o,v["target"]["v"],v["baseline"]) for o,v in samples]),
                copy=board([(o,v["target"]["v"],kn[o]["pairs"][-2]["number"]["v"])
                            for o,v in samples if not v["single"]]),
                true_register=tab(actual[o] for o,v in samples))
            if tag=="multi" and level=="strict":
                results["errors"] = [[o,docs[o]["heading"],y,a] for o,y,a in rows if y!=a]
                # Object-level sensitivity to HT-sized samples, not independent replications.
                rng = random.Random(6201)
                for n in (3,4,10):
                    if len(rows)>=n:
                        hist = Counter(sum(y==a for _,y,a in rng.sample(rows,n)) for _ in range(5000))
                        dest[tag][f"draw{n}"] = {str(k):v for k,v in sorted(hist.items())}
        outputs = readings("output")
        dest["output"] = {m:board([(o,Q(v["target"]),Q(v[m])) for o,v in outputs])
                          for m in ("forecast","down","copy")}
        dest["output"]["cases"] = [[o,docs[o]["heading"],v] for o,v in outputs]
        labels = [(o,t) for o,z in kn.items() for t in z["markers"] if keep(t)]
        dest["marker"] = dict(
            score=board([(o,t["target"]["v"],t["forecast"]) for o,t in labels]),
            constants={w:board([(o,t["target"]["v"],w) for o,t in labels]) for w in status},
            matrix=tab(f"{t['target']['v']} -> {t['forecast']}" for o,t in labels))
        # Retrospective sign check. The action class is tested on all multi-count calls.
        # Coefficients pertain to post-primary entries only, even where two labels repeat.
        sign_rows = []
        for o,d in kn.items():
            v = d["reading"]
            if not v or d["family"]!="count" or v["single"] or not keep(v):
                continue
            pairs = d["pairs"]
            changed = [r for r in pairs[1:] if r["word"] and r["word"]["v"] in status]
            if not changed or (level=="strict" and any(r["word"]["flags"] for r in changed)):
                continue
            tally = [sum(r["number"]["v"] for r in changed if r["word"]["v"]==w) for w in status]
            rest = sum(r["number"]["v"] for r in pairs)-sum(tally)
            sign_rows.append((o,rest,tally))
        dest["signs"] = {"".join({1:"+",0:"0",-1:"-"}[k] for k in signs):[
            sum(x>0 and x%div==0 for x in [b+sum(a*c for a,c in zip(signs,y)) for o,b,y in sign_rows])
            for div in (100,50,10)] for signs in product((-1,0,1),repeat=3)}
        dest["signs_n"] = len(sign_rows)
    return results


def py_scores(py):
    key = read("benchmark/key.json")
    actual = {o:d["register"] for o,d in key["documents"].items()}
    for o in actual:
        if actual[o]!="assessment":
            actual[o]="control"
    results = dict(register=families(py,actual))
    reference = [r for r in key["occurrences"] if r["document"] in py and r["active"]]
    forecast = {(o,*c["pos"]):c for o,d in py.items() for c in d["calls"]}
    status_terms = {p.PAY,p.LEFT,p.EXCEPT,p.SECOND}
    def target(r):
        call = forecast.get((r["document"],r["line"],r["index"]))
        if call:
            assert call["v"]==r["code"]
        return TRANSLATE[call["role"]] if call else None
    for layer in ("strict","inclusive"):
        rows = [r for r in reference if r["strict"] or layer=="inclusive"]
        calls = [(r["document"],r["role"],target(r)) for r in rows if target(r)]
        status = [r for r in rows if r["code"] in status_terms]
        role_switch = {"payment":"shortfall", "shortfall":"payment", "nonpayment":"arrears","arrears":"nonpayment"}
        s = [(r["document"], r["role"],target(r)) for r in status]
        layer_scores = results[layer] = dict(
            calls=board(calls), call_matrix=tab(f"{e} -> {a}" for o,e,a in calls),
            status=board(s), status_swap=board([(o,e,role_switch[a]) for o,e,a in s]),
            by_word={key["vocabulary"][w]:board([(r["document"],r["role"],target(r))
                        for r in status if r["code"]==w]) for w in sorted(status_terms)},
            by_grade={g:board([(r["document"],r["role"],target(r)) for r in status if r["grade"]==g])
                      for g in ("lexical","context","uncertain")},
            party=board([(r["document"],r["role"],target(r)) for r in rows if r["role"]=="party"]),
            locality=board([(r["document"],r["role"],target(r)) for r in rows if r["role"]=="district"]),
            control_calls=sum(actual[o]=="control" for o,_,_ in calls))
        def keep(v):
            return layer=="inclusive" or v["strict"]
        layer_scores["paired_assessments"] = board(
            [(o,d["coupled"]["target"]["v"],d["coupled"]["prior"]["v"])
             for o,d in py.items() if d["coupled"] and keep(d["coupled"])])
        pairs = [(o,r) for o,d in py.items() for r in d["pairs"] if keep(r)]
        layer_scores["subtraction"] = board([(o,r["target"]["v"],r["forecast"]) for o,r in pairs])
        for m in ("prior","gross"):
            layer_scores["copy_"+m] = board([(o,r["target"]["v"],r[m]["v"]) for o,r in pairs])
        layer_scores["subtraction_cases"] = [[key["documents"][o]["heading_short"],key["vocabulary"][r["item"]],
            r["gross"]["v"],r["prior"]["v"],r["forecast"],r["target"]["v"]] for o,r in pairs]
        sch = [(o,r) for o,d in py.items() for r in d["schedule"] if keep(r)]
        call = [(o,r["target"]["v"],r["forecast"]) for o,r in sch]
        med = {i:median([r["target"]["v"] for d in read("training.json")["PY"].values()
                         for r in d["schedule"] if keep(r) and r["item"]==i]) for i in p.CHARGE[:-1]}
        layer_scores["ratios"] = board(call)
        layer_scores["copy_first"] = board([(o,r["target"]["v"],py[o]["coupled"]["prior"]["v"])
            for o,r in sch if r["item"]!=p.CHARGE[0] and py[o]["coupled"]])
        layer_scores["medians"] = board([(o,r["target"]["v"],p.rounded(Q(med[r["item"]]))) for o,r in sch])
        layer_scores["shuffled"] = {i:crossed([(o,v["target"]["v"],v["forecast"]) for o,v in sch if v["item"]==i])
                                     for i in p.CHARGE[:-1]}
    nom = {(o,*r["target"]["pos"]):r["draft_change"]
           for o,d in py.items() for r in d["schedule"] if r["nominate"]}
    revisions = {(d["document"],r["line"],r["index"]):r
                 for d in read("benchmark/revisions.json")["documents"] if d["document"] in py
                 for r in d["changes"]}
    results["nominations"] = [list(loc)+[v] for loc,v in nom.items()]
    for grade in ("explicit","possible","inferred"):
        gold = {loc:r for loc,r in revisions.items() if r["grade"]==grade}
        matches = [loc for loc in gold if loc in nom]
        results[grade] = dict(
            changes=len(gold), objects=len({loc[0] for loc in gold}), nominated=len(nom),
            object_overlap=len({loc[0] for loc in gold} & {loc[0] for loc in nom}),
            positions=len(matches), sign=sum(any((gold[l]["after"]-n)*nom[l]>0 for n in gold[l]["before"])
                                          for l in matches),
            opposite=sum(any((gold[l]["after"]-n)*nom[l]<0 for n in gold[l]["before"]) for l in matches),
            exact=sum(gold[l]["after"]-nom[l] in gold[l]["before"] for l in matches))
    return results


def compute():
    provenance()
    result = {"attribution":"Analysis of masked DĀMOS samples by F. Aurora, University of Oslo, "
                             "and cited editorial material. Modifications and scoring. CC BY-NC-SA 4.0."}
    for fold, filename in [("test","predictions.json"),("development","training.json")]:
        z = read(filename)
        assert p.generate(fold=="test")==z
        result[fold] = {"KN":kn_scores(z["KN"]), "PY":py_scores(z["PY"])}
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--save",action="store_true")
    args = ap.parse_args()
    result = compute()
    data = json.dumps(result,ensure_ascii=False,indent=1)+"\n"
    if args.save:
        RECORD.write_text(data)
    else:
        assert data==RECORD.read_text()
    print("Verified masked inputs, keys and scores on 204 held-out objects and 410 development objects")
    print("KN counts",result["test"]["KN"]["strict"]["multi"]["score"],
          "PY paired residuals",result["test"]["PY"]["strict"]["subtraction"])
