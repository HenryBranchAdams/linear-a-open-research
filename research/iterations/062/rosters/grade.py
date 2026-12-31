"""Independent reading of the three registered forecasts. No random sampling."""
from collections import Counter, defaultdict
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
AN, V52, V60, FO, TN = "D22730336 D23189351 D31330591 D51093519 D53974205".split()
# (Line, pair start among number tokens including erased positions).
PAIRS = {("r.3",0), ("r.4",0), ("r.4",2), ("v.3b",0), ("v.5",0),
         ("v.6",1), ("v.7",0), ("v.9",0), ("v.9",2)}
ISOLATED = {("r.5",0), ("r.5",1), ("v.6",0), ("v.10",0)}


def calls(uid, line, idx):
    if uid in (AN, V52, V60):
        return "person"
    if uid == FO:
        # The explicit allocation prediction on stripped excludes .15.
        return "summary" if line == "r.15" else "nonperson"
    assert uid == TN
    if (line, idx) in PAIRS | ISOLATED:
        return "nonperson"
    assert (line, idx-1) in PAIRS
    return "person"


def grade():
    stripped = json.loads((HERE/"stripped.json").read_text())
    gold = json.loads((HERE/"key.json").read_text())
    typed = json.loads((HERE/"typed.json").read_text())
    nums = {(n["document"],n["line"],n["ordinal"]):n for n in gold["numbers"] if n["active"]}
    assert len(nums)==72
    # Test R with the numeral and label fields alone. The full face fails if
    # any entry has a second consecutive numeral or any amount differs from 1.
    # Keep a narrower subset where loss cannot intervene after a word.
    faces = defaultdict(list)
    for doc in stripped["documents"]:
        uid = doc["id"]
        for group in doc["lines"]:
            line = group["line"]
            index, preceded, damaged = 0, False, False
            for t in group["tokens"]:
                if t["t"]=="number":
                    cell = (uid, line, index)
                    index += 1
                    if "erased" in t["flags"]:
                        assert cell not in nums
                        continue
                    assert t["v"] == nums[cell]["amount"]
                    faces[(uid, line.split(".")[0])].append(
                        (cell, t["v"], preceded, damaged or bool(t["flags"])))
                    preceded, damaged = False, False
                elif t["t"]=="word" and "erased" not in t["flags"]:
                    preceded, damaged = True, bool(t["flags"])
                elif t["t"] in ("gap","trace"):
                    damaged = True
    assert sum(map(len,faces.values()))==len(nums)
    assert {k for k,row in faces.items() if all(v==1 for _,v,_,_ in row)} == {
        (AN,"r"),(V52,"r"),(V60,"r"),(TN,"r")}
    common = {k for k,row in faces.items()
              if len(row)>=2 and all(v==1 and p for _,v,p,_ in row)}
    assert common=={(AN,"r"),(V52,"r")}
    # Lost intervening label? V 60 .3 contains a one with no surviving word.
    assert [p for p,_,a,_ in faces[V60,"r"] if not a]==[(V60,"r.3",2)]
    assert sum(a and not d for _,_,a,d in faces[V60,"r"])==7
    assert Counter(nums[c]["referent"] for c,_,p,_ in faces[TN,"r"] if p)=={"nonperson":5}
    assert Counter(nums[c]["referent"] for c,_,p,_ in faces[TN,"r"] if not p)=={"person":3}
    assert all(not p or nums[c]["referent"]=="nonperson"
               for c,_,p,_ in faces[TN,"r"])
    totals = Counter()
    for (uid,l,j), n in nums.items():
        guess = calls(uid,l,j)
        ref = n["referent"]
        if ref=="unknown":
            assert uid in (V52,V60) and guess=="person"
            totals["unresolved"]+=1
        elif guess=="summary":
            assert n["function"]==guess and ref=="nonperson"
            totals["summary"]+=1
        else:
            assert ref==guess
            totals["entry"]+=1
            if n["strict"]:
                totals["strict_entry"]+=1
    assert totals=={"entry":54, "strict_entry":49, "summary":3, "unresolved":15}
    tn = [nums[TN,l,j+1] for l,j in PAIRS]
    assert sum(n["amount"] for n in tn)==10
    assert Counter(n["indicator"] for n in tn)=={"VIR":2,"MUL":7}
    assert {(n["line"],n["ordinal"]) for n in tn if n["indicator"]=="VIR"}=={
        ("v.7",1),("v.9",1)}
    assert {(n["line"],n["ordinal"]) for n in tn if n["amount"]==2}=={("v.3b",1)}
    # Registered group codes, known terminology, and rejected qualifier.
    names = gold["vocabulary"]
    assert [names[x] for x in ("G68496545","G11818955","G39117206","G72481064",
                                  "I29493952","I66937235","I70735673","I57904571",
                                  "I06222459","U23507819","U41586548")] == [
        "VIR","MUL","AUR","AUR+*213VAS","VIR","MUL","AUR","AUR+*213VAS",
        "OLE+WE","V","S"]
    an = next(d for d in typed["documents"] if d["id"]==AN)
    labels = {l["line"]:[names[t["v"]] for t in l["tokens"] if t["t"]=="word"]
              for l in an["lines"]}
    assert names["G64054021"]=="du-ni-jo"
    assert labels["r.3"]==["du-ni-jo","du-ma"]
    assert labels["r.5"]==["du-ni-jo","a-no-ke-wa"]
    print("R admits two intact associations by face, only one classifier-confirmed. "
          "Object calls recover 54 typed entry slots, leave 15 uncertain, and test a separate summary.")


if __name__=="__main__":
    assert __debug__
    grade()
