"""Independent numerical checks and projected family tests."""
import json
from itertools import permutations
from fractions import Fraction as Q
from pathlib import Path
import sys
import census
import flows

HERE = Path(__file__).resolve().parent


def projected():
    # PA-DE, *324-DI-RA, *306-TU. Assign the three labels to slots on
    # HT 9b and HT 122a independently. Repeated quantities retain distinct slots.
    a = (Q(23,4),Q(5,2),Q(10))
    rows = []
    for pb in permutations(range(3)):
        b = [(3,2,8)[i] for i in pb]
        for pz in permutations(range(3)):
            k = pz.index(2)
            i,j = (t for t in range(3) if t!=k)
            # a + B*b + Z*z = 0 on all three, z_i=z_j=1.
            B = (a[j]-a[i])/(b[i]-b[j])
            Z = -a[i]-B*b[i]
            whole = (0 if B<0 and Z<0 else 1 if B<0<Z else 2 if Z<0<B else None)
            X = (-a[k]-B*b[k])/Z if Z else None
            valid = whole is not None and X is not None and X>=1
            if valid:
                assert all(a[t]+B*b[t]+Z*(X if t==k else 1)==0 for t in range(3))
            rows.append(dict(b=list(pb),ht122a=list(pz),whole=whole,
                             valid=valid,ratio=[str(abs(B)),str(abs(Z))],implied=str(X)))
    return rows


def verify():
    assert __debug__
    obs = census.run()
    assert json.loads(json.dumps(obs))==json.loads((HERE/'census.json').read_text())
    assert (obs['n_faces'],obs['n_carriers'],obs['n_face_pairs'])==(434,339,27749)
    assert [len(obs[k]) for k in ('runs','faces','carriers','triples')]==[32,45,14,2]
    assert [r['face'] for r in obs['runs'] if r['all'] and r['initial']!=[1,'']]==['HT95b']
    assert [k for k,v in obs['faces'].items() if any(
        x['constant'] and x['varying'] for x in v['full'])]==['HT85a|HT122a']
    assert all(not (x['constant'] and x['varying'])
               for v in obs['faces'].values() for x in v['lcs'])
    assert projected()==json.loads((HERE/'flows/9_alternatives.json').read_text())
    assert projected()[0]['implied']=='4' and projected()[0]['whole']==1
    assert sum([2,2,2,1,2,3]+[1]*10)==22
    print('C062 434 tablet records, 45 face matches, 32 direct runs, nominal assignments checked')
    flows.verify()


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        (HERE/'flows/9_alternatives.json').write_text(json.dumps(projected(),indent=1)+'\n')
    else:
        assert len(sys.argv)==1
        verify()
