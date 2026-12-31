"""C061. Offline replay without scans or a saved working reader."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from replay import check_manifest, run


def main():
    n = check_manifest(HERE)
    for name in ("corpus.py","layout.py","physical/check.py","rates.py","tails.py","ledger.py",
                 "custody.py","observe.py","administration/check.py","challenge/check.py"):
        run(HERE/name)
    queries = set(HERE.rglob("*.smt2"))
    cases = {}
    for part in ("proportions","comparisons","membership","histories","observations",
                 "administration/storage","challenge/offset"):
        folder = HERE/part
        record = json.loads((folder/"results.json").read_text())
        for name,case in record["cases"].items():
            cases[folder/"queries"/(name+".smt2")] = case
    assert queries==set(cases)
    unsat = [r for r in cases.values() if r["status"]=="unsat"]
    assert all(r["conflict"] and set(r["conflict"])==set(r["delete_one"]) for r in unsat)
    counts = (len(cases),sum(r["status"]=="sat" for r in cases.values()),len(unsat),
              sum(len(r["delete_one"]) for r in unsat))
    assert counts==(556,434,122,1324),counts
    print(f"PASS C061 · {n} files, {counts[0]} cases ({counts[1]} sat), "
          f"{counts[2]} minimal conflicts, {counts[3]} deletion witnesses.")


if __name__=="__main__":
    main()
