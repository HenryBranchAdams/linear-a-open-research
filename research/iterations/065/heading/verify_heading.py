"""Rebuild the exposed opening, alternation, adjacency and recap tests."""
from collections import Counter
from pathlib import Path
from itertools import combinations
import json
import switch
import openings
import onset
import recap


def main():
    here=Path(__file__).resolve().parent
    def rerun(key,fn):
        data=json.loads((here/(key+'.json')).read_text())
        assert data==json.loads(json.dumps(fn()))
        return data
    a=rerun('openings',openings.run)
    assert a['opening_count']==140 and a['opening_forms']==120 and a['distinct_recurrent']==10
    assert a['totals']['A-DU|others|direct']=={'hit':7}
    assert a['totals']['A-DU|neighbor|shape']=={'hit':5,'miss':2}
    b=rerun('switch',switch.comparisons)
    assert Counter(t['test'] for t in b['pairs'])==dict(prefix=33,double=14,insert=3)
    assert len(b['numbered'])==43 and [x[0] for x in b['nested']]==['ZA10a']
    # Sensitivity conditional on seven labels and the two tentative counts.
    assignments=list(combinations(range(7),2))
    eq=lambda x,a,b: (a in x)==(b in x)
    assert (len(assignments),sum(eq(v,1,4) for v in assignments),
            sum(eq(v,1,4) and not eq(v,0,2) for v in assignments))==(21,11,6)
    c=rerun('onset',onset.run)
    assert (c['n_kh'],len(c['rows']),sum(not v['cut'] for v in c['rows']))==(103,80,23)
    assert {k:len(v) for k,v in c['repeated'].items()}==dict(exact=1,same_signs=4,same_counts=7,singletons=1)
    assert c['repeated']['exact'][0][1]==[['KH4',2,True],['KH11',15,False]]
    recap.verify()
    print('C065 headings verified. 140 openings, 43 numbered lists, 80 KH windows and HT 92 scope.')


if __name__=='__main__':
    main()
