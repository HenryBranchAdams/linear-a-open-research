"""Audit the conversion coincidence by reusing the 051 endings parser.
Standalone: python3 ht12.py
For a fresh extraction: python3 ht12.py /path/to/extracted/051-054 > reextracted.json
"""
import sys, os, hashlib, json
from pathlib import Path
def extract(path):
    path=Path(path).resolve()
    os.chdir(path)
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(path))
    assert hashlib.sha256(Path("annotated.jsonl").read_bytes()).hexdigest() in ("830b52d4eb9ad88a28fa940ae3018042e45e7f32a18e618eb9fe9c5b41b3e0ee", "10415d9b857c8852c66da0b8b5136c67b5f3979d6ca93ec41d8918e9f10f4d06")
    import endings
    D={r["id"]:r for r in endings.data}
    out={}
    for row in endings.calc():
        if row['trail']:continue
        ident=row["face"]
        g=endings.extract(D[ident])[0]
        out[ident]=dict(gap=row['gap'],label=row["label"],end=g[-1][1],
            previous_exact_integers=[n for label,n,tail in g[:-1] if not tail],
            whole_sum=sum(n for label,n,tail in g[:-1]))
    return out

def control(rows):
    for flag in [False,True]:
        subset={k:d for k,d in rows.items() if d['end']>0 and d['end']%10==0 and not(flag and d['gap'])}
        matches={k:d['previous_exact_integers'].count(d['end']//10) for k,d in subset.items() if d['end']//10 in d['previous_exact_integers']}
        both=[k for k in matches if subset[k]['end']==subset[k]['whole_sum']]
        print(dict(intact_proxy_required=flag,multiple_of_ten=len(subset),matches=matches,both=both))
if __name__=="__main__":
    if len(sys.argv)>1:
        print(json.dumps(extract(sys.argv[1]),ensure_ascii=False,indent=1))
    else:
        rows=json.loads(Path(__file__).with_name("ht12_controls.json").read_text())
        print("faces",len(rows))
        control(rows)
