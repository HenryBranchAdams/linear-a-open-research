"""Replay search, challenge counts and all two-sided Z3 cases in isolation."""
import json
from pathlib import Path
import incidence
import qe
import scales
import rate_checks

HERE=Path(__file__).resolve().parent


def verify():
    assert __debug__
    raw=incidence.run()
    checks=qe.run()
    for filename,obj in [('inventory',raw),('controls',checks)]:
        assert json.loads((HERE/(filename+'.json')).read_bytes())==json.loads(json.dumps(obj))
    assert raw['strict_rank']['HT28a@5'][0]==[4,3,[['HT101',1]]]
    assert raw['strict_rank']['HT28a@21'][0]==[3,3,[['HT28b',6]]]
    assert raw['broad_rank']['HT21@4'][0]==[4,5,[['HT14',4],['HT14',20]]]
    assert [raw['permutations'][k]['both'] for k in
        ['column_swap','labels_second','labels_free']]==[4,2,2]
    assert [checks[k]['mi'] for k in ('all_oils','keep_whole')]==[12,4]
    # With J = L = 1/2 the enlarged subtotal can reach ten. Smaller
    # L loses the fit. Two equal 1/2 values do not imply graphic identity.
    for j,l in [(1,1),(3,1),(2,2),(1,2)]:
        a,b=(v/4 for v in (j,l))
        assert 7+a+b<9
        assert ((9+a+b)==10)==(j+l==4)
        assert 17+a+b>2*8
    for n,d in [(1,4),(1,5),(7,4),(2,1),(1,1)]:
        a=[14*d,2*d,9*d]
        b=[8*n,8*n,13*n]
        assert all(x>=y for x,y in zip(a,b))==(4*n<=d)
        assert all(x<=y for x,y in zip(a,b))==(4*n>=7*d)
    print('Inventory, permutations, scale endpoints and quantity controls verified')
    scales.verify()
    rate_checks.verify()


if __name__=='__main__':
    verify()
