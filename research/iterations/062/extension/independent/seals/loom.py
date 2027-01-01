"""Wc 3019. Test stamp and subtotal hypotheses over exposed textile candidates."""
from itertools import product
from fractions import Fraction
from kh import R,HERE
from paseja import write
from stampcheck import Tests,replay


def run(out):
    s=Tests(out,'B E U')
    keys=[('HT16',7),('HT20',17),('HT38',17),('HT38',20),('HTWc3019',0)]
    assert sorted((k,i) for k,d in R.items() if k.startswith('HT')
                  for i,t,*_ in d['tokens'] if t in {'𐘮','𐛎','𐛏'})==keys
    assert 'HTWc3019,33,3,Roundel,' in (HERE/'die112/catalogue.csv').read_text()
    obs=[]
    for k,i in keys:
        d=R[k]
        t=d['tokens']
        obs.append([k,i,d['hand_index'],t[i][1],t[i][2],t[i+1][1]])
    assert [r[-1] for r in obs]==['𐝁','𐝃','𐄈','𐄇','𐝃']
    write(out,'rows','id i hand glyph label following',obs)
    proper={'b':'(and (> B 0) (< B 1))','e':'(and (> E 0) (< E 1))'}
    s.check('proper',proper)
    s.pair('single',proper,'(= B E)')
    s.pair('distinct',proper|{'distinct_values':'(not (= E B))'},'(= B E)',False,True)
    s.pair('untyped',{},'(= B (+ 2 E))')
    s.pair('missing_after_e',proper|{'posting':'(= (+ U E) (+ 2 E))'},'(= U 2)',True,False)
    # A common numerical reading used only for this finite sensitivity table.
    b,e=Fraction(1,3),Fraction(1,4)
    fixed={'B_third':'(= (* 3 B) 1)','E_quarter':'(= (* 4 E) 1)'}
    s.check('fixed',fixed)
    cases=[]
    for bits in product((0,1),repeat=4):
        key=''.join(map(str,bits))
        row='(+ 0 '+' '.join(v if f else '0' for v,f in zip(('B','E','2','1'),bits))+')'
        total=sum(f*n for f,n in zip(bits,(b,e,2,1)))
        for name,term,value in [('three','3',3),('oneE','E',e),
                                ('replace','(+ 2 E)',2+e),('add','(+ 3 E)',3+e)]:
            s.pair('v'+key+'_'+name,fixed,f'(= {row} {term})',total==value,total!=value)
            cases.append([key,name,total,value,int(total==value)])
    write(out,'subsets','mask target total expected fit',cases)
    for name,target,possible in [('three','3',False),('oneE','E',True),
                                 ('replace','(+ 2 E)',False),('add','(+ 3 E)',False)]:
        s.pair('plain_'+name,proper,
               f'(or (= B {target}) (= E {target}) (= (+ B E) {target}))',possible,not possible)
    s.save()


if __name__=='__main__':
    replay('loom',run)
