"""Run the C056–060 suite offline. No edits to the research archive."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import hashlib, json, os, re, subprocess, sys, tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"055/formal"))
from engine import query, version, ev, read
if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
    sys.exit("Python assertions must be enabled.")
CAMPAIGNS = ("056","057","058","059","060")

def run(script,*args):
    cmd = [sys.executable,"-B","-X","utf8",str(ROOT/script),*args]
    return subprocess.check_output(cmd,cwd=ROOT,encoding="utf-8")

def load(path):
    return json.loads(path.read_bytes())

def manifest():
    for campaign in CAMPAIGNS:
        folder = ROOT/campaign
        listing = folder/"SHA256SUMS"
        entries = {}
        for line in listing.read_text().splitlines():
            sha,name = line.split("  ",1)
            rel = Path(name)
            assert not rel.is_absolute() and ".." not in rel.parts and name not in entries
            file = folder/rel
            assert not file.is_symlink() and hashlib.sha256(file.read_bytes()).hexdigest()==sha,name
            entries[name]=sha
        observed = {p.relative_to(folder).as_posix() for p in folder.rglob("*")
                    if p.is_file() and p!=listing and "__pycache__" not in p.parts}
        assert observed==entries.keys(), observed ^ entries.keys()

def witness(values,names,clauses):
    d = {k:Fraction(v) for k,v in values.items()}
    assert sorted(names.split())==sorted(d)
    for name,expr in clauses.items():
        assert ev(read(expr),d) is True, name

def replay(file,scratch,totals):
    src=file.read_text()
    names=" ".join(re.findall(r"^\(declare-const (\w+) Real\)$",src,re.M))
    clauses=dict(re.findall(r"^; ([^\n]+)\n\(assert (.+)\)$",src,re.M))
    actual=query(names,clauses,scratch)
    assert scratch.read_text()==src, file
    status=actual["status"]
    totals[status]+=1
    folder=file.parent if file.parent.name=="quota_queries" else file.parent.parent
    archive=load(folder/"results.json")
    if folder.name=="058":
        # study.py verifies the complete finite maps. The conflict has three
        # assumptions and all its deletion witnesses are stored at the top level.
        if file.stem!="conflict":
            assert status==("sat" if "(get-value " in src else "unsat")
            return
        row=dict(status="unsat",conflict=list(clauses),delete_one=archive["deletions"])
    else:
        row=archive["results" if folder.name=="059" else "cases"][file.stem]
    assert row["status"]==status,file
    if status=="sat":
        witness(row["values"],names,clauses)
    core=row.get("conflict",row.get("core"))
    if core:
        part={n:clauses[n] for n in core}
        assert query(names,part)["status"]=="unsat"
        drops=row.get("delete_one",row.get("deletions",row.get("after_dropping")))
        assert set(drops)==set(part)
        totals["minimal_conflicts"]+=1
        for n,w in drops.items():
            witness(w,names,{k:v for k,v in part.items() if k!=n})
            totals["deletion_witnesses"]+=1

def verify():
    manifest()
    with tempfile.TemporaryDirectory() as temp:
        work=Path(temp)
        for script in ["056/evidence/quotas.py","058/study.py","059/check.py"]:
            print(run(script).strip(),flush=True)
        for script in ["056/balance.py","057/schedules.py","060/positions.py"]:
            dest=work/script[:3]
            run(script,str(dest))
            saved=ROOT/dest.name
            old={p.relative_to(saved) for p in saved.rglob("*.smt2") if "quota_queries" not in p.parts}
            new={p.relative_to(dest) for p in dest.rglob("*.smt2")}
            assert new==old and new,script
            for name in new:
                assert (saved/name).read_bytes()==(dest/name).read_bytes(),name
            for path in dest.rglob("results.json"):
                def outcomes(data):
                    return {k:v["status"] for k,v in data["cases"].items()}
                assert outcomes(load(path))==outcomes(load(saved/path.relative_to(dest)))
            if dest.name=="060":
                assert load(dest/"profiles.json")==load(saved/"profiles.json")
        totals=Counter()
        for campaign in CAMPAIGNS:
            for file in sorted((ROOT/campaign).rglob("*.smt2")):
                replay(file,work/"replay.smt2",totals)
        expected=dict(sat=154,unsat=93,minimal_conflicts=55,deletion_witnesses=365)
        assert totals==expected,totals
        print("PASS C056–060",version,dict(totals))

if __name__=="__main__":
    verify()
