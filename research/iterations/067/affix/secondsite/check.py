"""Rerun every assignment, nominal screen and SMT query in this study."""
import json
from collections import Counter
from pathlib import Path
import panels,scales,contexts,rosters,formal,conditional

HERE=Path(__file__).resolve().parent

def coefficient(groups,limit,partial):
    poly=Counter({0:1})
    for q in groups:
        acc=Counter()
        for i,n in poly.items():
            for j in (range(q+1) if partial else [0,q]):
                if i+j<=limit:acc[i+j]+=n
        poly=acc
    return poly[limit]

def main():
    assert __debug__
    for study in [panels,scales,contexts,rosters]:
        new=study.run()
        saved=json.loads((HERE/(study.__name__+'.json')).read_text())
        assert json.loads(json.dumps(new))==saved
    assert coefficient(panels.LEDGER,33,False)==4
    assert coefficient(panels.LEDGER,33,True)==136612
    assert coefficient(panels.LEDGER[2:],21,True)==840
    for study,key in [(formal,'proof'),(conditional,'joint')]:
        study.verify()
        v=json.loads((HERE/key/'results.json').read_text())['cases']
        print(key,len(v),'cases',sum(r['status']=='unsat' for r in v.values()),
               'conflicts',sum(len(r.get('delete_one',[])) for r in v.values()),'deletions')
    print('HT 85a, 93a, 102, controls checked')

if __name__=='__main__':
    main()
