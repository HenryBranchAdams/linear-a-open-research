"""C062 extra matches. Exhaustive face choices and signed HT 9 / 122 sensitivity."""
import json
import sys
from itertools import product, permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'056'))
from cases import Study


def formal(out):
    s = Study(out,'B Z J C E F X')
    def test(k,clauses,expect=True):
        s.test(k,clauses,'sat' if expect else 'unsat',core=not expect)
    positive = dict(B_unit='(> B 0)',Z_unit='(> Z 0)')
    same = dict(equal_B='(= B 1)',equal_Z='(= Z 1)')
    test('base',positive)
    # Preserve HT 10a DA-RI-DA 8 while varying selection of DA-RE.
    # J is positive and less than one. Unit one for HT 10, B for 85, Z for 122.
    def relation(row,i,fee='0'):
        other = ' '.join(t for j,t in enumerate(row) if j!=i)
        return f'(= {row[i]} (+ {other} {fee}))'
    diff = dict(J_pos='(> J 0)',J_upper='(< J 1)')
    half = dict(half='(= (* 2 J) 1)')
    for name,x,h in [('a','(+ 16 J)',2),('b','2',1),('both','(+ 18 J)',2)]:
        for i,whole in enumerate(('ten','eightyfive','one22')):
            prefix = 'dare_'+name+'_'+whole
            re = (x,'(* 4 B)','(* 2 Z)')
            ri = ('8','(* 12 B)','Z')
            def balance(e='0',f='0'):
                return dict(DA_RE=relation(re,i,e),DA_RI_DA=relation(ri,i,f))
            base = positive|diff
            test(prefix+'_equal',base|same|balance(),False)
            test(prefix+'_signed_common',base|same|balance('E','E'),False)
            test(prefix+'_separate_missing',base|same|balance('E','F')|
                 dict(nonneg1='(>= E 0)',nonneg2='(>= F 0)'),name=='b' and i==1)
            test(prefix+'_scales',base|balance(),i==h)
            bounded = dict(loB='(>= (* 2 B) 1)',hiB='(<= B 2)',
                           loZ='(>= (* 2 Z) 1)',hiZ='(<= Z 2)')
            test(prefix+'_each_near_ten',base|bounded|balance(),False)
            if h==i:
                test(prefix+'_half',base|half|balance())
                b,z = {'a':(Q(1,40),Q(83,10)),'b':(Q(7,10),Q(2,5)),
                       'both':(Q(1,8),Q(19,2))}[name]
                def pair(a,v):
                    return f'(= (* {a.denominator} {v}) {a.numerator})'
                test(prefix+'_other_half',base|half|balance()|
                     dict(other=f'(not (and {pair(b,"B")} {pair(z,"Z")}))'),False)
    # HT 9a, HT 9b and HT 122a. X is the value in HT 9a units of
    # the whole damaged HT 122a *306-TU quantity, not just its supplement.
    # For a model with Z>0, reconstruct the actual numeral as X/Z.
    base = positive|diff|dict(C_pos='(> C 0)',C_less='(< C 1)',at_least_one='(>= X Z)')
    test('wine_base',base)
    for i,whole in enumerate(('9a','9b','122')):
        prefix = 'wine_'+whole
        f = dict(PA_DE=relation(('(+ 5 C)','(* 3 B)','Z'),i),
                 DI_RA=relation(('(+ 2 J)','(* 2 B)','Z'),i),
                 TU=relation(('10','(* 8 B)','X'),i))
        test(prefix+'_independent',base|{'not_exhaustive':'(not (and '+' '.join(f.values())+'))'})
        test(prefix+'_at_par',base|same|f,False)
        test(prefix+'_unknown',base|f,i==1)
        test(prefix+'_exact_one',base|f|dict(one='(= X Z)'),False)
        test(prefix+'_scales_bounded',base|f|dict(hi_B='(<= B 2)'),False)
        if i==1:
            test(prefix+'_half',base|half|f)
            test(prefix+'_half_not_four',base|half|f|dict(other='(not (= X (* 4 Z)))'),False)
            test(prefix+'_four_other_J',base|f|dict(four='(= X (* 4 Z))',other='(not (= (* 2 J) 1))'),False)
            test(prefix+'_below_four',base|f|dict(under='(< X (* 4 Z))'))
            test(prefix+'_above_four',base|f|dict(over='(> X (* 4 Z))'))
            test(prefix+'_at_most_7over2',base|f|dict(lo='(<= (* 2 X) (* 7 Z))'),False)
            test(prefix+'_six',base|f|dict(hi='(>= X (* 6 Z))'),False)
            test(prefix+'_five',base|f|dict(five='(= X (* 5 Z))'))
            # Countermodel on rows shared by HT 9 but absent from HT 122a.
            test(prefix+'_full_exhaustion',base|f|dict(QE_PU='(= (* 2 B) 2)'),False)
            test(prefix+'_missing_QE_PU',base|half|f|dict(QE_PU='(= (* 2 B) (+ 2 E))',unknown='(> E 0)'))
            test(prefix+'_missing_QE_PU_integral',base|half|f|dict(
                 QE_PU='(= (* 2 B) (+ 2 E))',integer='(or (<= E Z) (>= E (* 2 Z)))'),False)
            test(prefix+'_closing',base|half|f|dict(whole='(= (* 24 B) (+ 31 C (* 31 Z)))'),False)
    s.save()


def choices():
    # Reassign the two labels in each other ledger independently.
    rows = []
    for label,a in [('a',Q(33,2)),('b',2),('both',Q(37,2))]:
        for b,z in product(permutations((4,12)),permutations((2,1))):
            vals = list(zip((a,8),b,z))
            errors = [[str(2*v[i]-sum(v)) for v in vals] for i in range(3)]
            # d*B + e*Z = (-a,-8) in signed units. The signs uniquely
            # determine which record can be the whole at positive scale.
            det = b[0]*z[1]-b[1]*z[0]
            B = Q(8*z[0]-a*z[1],det)
            Z = Q(a*b[1]-8*b[0],det)
            assert a+B*b[0]+Z*z[0] == 8+B*b[1]+Z*z[1] == 0
            whole = (0 if B<0 and Z<0 else 1 if B<0<Z else 2 if Z<0<B else None)
            rows.append(dict(ten=label,eightyfive=list(b),one22=list(z),
                             same_unit_deltas=errors,whole=whole,scale=[str(abs(B)),str(abs(Z))]))
    return rows


def verify():
    expected = HERE/'flows'
    assert json.loads((expected/'alternatives.json').read_text())==choices()
    with TemporaryDirectory() as t:
        out = Path(t)/'flows'
        formal(out)
        assert {p.name:p.read_bytes() for p in (out/'queries').glob('*')}=={
               p.name:p.read_bytes() for p in (expected/'queries').glob('*')}
        assert json.loads((out/'results.json').read_text())==json.loads((expected/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        formal(HERE/'flows')
        (HERE/'flows/alternatives.json').write_text(json.dumps(choices(),indent=1)+'\n')
    else:
        assert len(sys.argv)==1
        verify()
