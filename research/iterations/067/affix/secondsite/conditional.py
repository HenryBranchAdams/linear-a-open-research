"""J by the HT 104 arithmetic, E and F allowed to vary independently."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product
from fractions import Fraction as Q
import json
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/'056'))
from cases import Study


def exact():
    out=[]
    for d,w in product((0,1),repeat=2):
        vals=(10*d,3,10*w,5)
        for carry in product(*(range(2) if v else [0] for v in vals)):
            for t in [1060,1070]:
                z=66+sum(a*b for a,b in zip(vals,carry))
                p=976+sum(vals)+66-z
                q=Q(t-p,z)
                if q<=1:continue
                # Minimum high 93, with W = J+E and J = 1/2.
                room=Q(71,2)-Q(63,2)*q
                if room<=0:continue
                # Reconstruct F and E under 0<F<E<J. Choose one
                # third of the retained room for F, remaining for qE.
                f=room/3
                e=(room-f)/q
                assert 0<f<e<Q(1,2)
                assert Q(259,2)+f+(Q(63,2)+e)*q==165
                assert p+q*z==t
                out.append(dict(d=d,w=w,total=t,marked=z,carry=carry,
                   q=str(q),room=str(room),E=str(e),F=str(f)))
    return out


def model(path):
    s=Study(path,'R Y Z D W T F X J')
    def test(name,clauses,ok=True):
        s.test(name,clauses,'sat' if ok else 'unsat',core=not ok)
    # R = scale excess r−1, Y = extra conversion on other 93 rows,
    # X = rE, 0<X<r/2, F ordinary (any excess is included in Y).
    # HT 93 high with J=1/2, equal H, both twos retained gives
    # 159 + 4J + rE + F + (31+J)(r-1) + Y = 165.
    j=dict(sum104='(= (+ 45 J 20 J 29) 95)')
    test('calibrate',j)
    test('calibrate_other',j|dict(other='(not (= (* 2 J) 1))'),False)
    a=dict(greater='(> R 0)',proper='(and (> X 0) (< (* 2 X) (+ R 1)))',
           last='(and (> F 0) (< F 1))',more='(>= Y 0)',
           front='(= (+ (* 63 R) (* 2 X) (* 2 F) (* 2 Y)) 8)')
    b=dict(dots='(and (or (= D 0) (= D 1)) (or (= W 0) (= W 1)))',
           bound='(and (>= Z 0) (<= Z (* 28 R)))',
           neither='(=> (= (+ D W) 0) (<= Z (* 8 R)))',
           only_one='(=> (= (+ D W) 1) (<= Z (* 18 R)))',
           total='(or (= T 1060) (= T 1070))',
           second='(= (+ 1050 (* 10 D) (* 10 W) (* 66 R) Z) T)')
    base=a|b
    test('high93',a)
    test('high93_upper',a|dict(upper='(>= (* 63 R) 8)'),False)
    test('two_charges',b)
    test('joint',base)
    for t,d in product((1060,1070),range(3)):
        test(f'joint_{t}_{d}',base|dict(t=f'(= T {t})',d=f'(= (+ D W) {d})'),(t,d)==(1070,1))
    test('joint_small_rate',base|dict(smaller='(< (* 42 R) 5)'),False)
    test('joint_at_bound',base|dict(boundary='(= (* 42 R) 5)'))
    test('joint_no_margin',base|dict(larger='(> (* 4 (+ X F Y)) 1)'),False)
    test('quarter',base|dict(nominal_E='(>= (* 4 X) (+ R 1))'),False)
    test('E_cap',base|dict(large_E='(>= (* 94 X) (* 21 (+ R 1)))'),False)
    test('eighth',base|dict(large_F='(>= (* 8 F) 1)',order='(> X F)'),False)
    test('small_marked',base|dict(few='(<= (* 4 Z) (* 51 R))'),False)
    test('carry93',base|dict(many='(>= Y (* 3 R))'),False)
    test('carry93_two',base|dict(pair='(= Y (* 2 R))'))
    test('D_ten',base|dict(d='(= D 1)'))
    test('W_ten',base|dict(w='(= W 1)'))
    # Allow any proper tail after the hypothesized terminal integers.
    # The original unmarked weight on HT 93a never reaches 132 when
    # 3J=1.5, F and H proper, and the two explicit marked amounts stand.
    continuation=base|dict(budget='(<= Y (* 132 R))',
        total='(or (and (>= T 1060) (< T 1061)) (and (>= T 1070) (< T 1071)))')
    test('tail_open',continuation)
    test('tail_min_rate',continuation|dict(small='(<= (* 66 R) 1)'),False)
    test('tail_1060',continuation|dict(low='(< T 1061)'),False)
    test('tail_wrong_tens',continuation|dict(ne='(not (= (+ D W) 1))'),False)
    test('tail_cap',continuation|dict(above='(>= (* 3 T) 3212)'),False)
    test('tail_quarter',continuation|dict(atleast='(>= (* 4 X) (+ R 1))'),False)
    # Direct original-variable realization with terminal 1070 1/3.
    r=Q(1)+Q(31,252)
    room=Q(4)-Q(63,2)*(r-1)
    f=room/3
    e=(room-f)/r
    assert 0<f<e<Q(1,2) and Q(259,2)+f+(Q(63,2)+e)*r==165
    assert 976+84*r==1070+Q(1,3)
    test('tail_third',continuation|dict(t='(= (* 3 T) 3211)',allmarked='(= Z (* 18 R))',
         none='(= Y 0)',force='(= (* 2 F) X)'))
    # Existence and competing valuations are checked back in original variables.
    for i,r in enumerate(exact()):
        def eq(name,x):
            v=Q(x)
            return f'(= (* {v.denominator} {name}) {v.numerator})'
        rate=Q(r['q'])
        test(f'witness_{i}',base|dict(d=eq('D',r['d']),w=eq('W',r['w']),
                rate=eq('R',rate-1),f=eq('F',r['F']),e=eq('X',rate*Q(r['E'])),
                carried=eq('Z',(r['marked']-66)*(rate-1)),none='(= Y 0)'))
    s.save()


def verify():
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)/'joint'
        model(folder)
        stored=HERE/'joint'
        assert {p.name:p.read_bytes() for p in (folder/'queries').glob('*')}=={
            p.name:p.read_bytes() for p in (stored/'queries').glob('*')}
        assert json.loads((folder/'results.json').read_text())==json.loads((stored/'results.json').read_text())
        assert json.loads((HERE/'conditional.json').read_text())==json.loads(json.dumps(exact()))


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        model(HERE/'joint')
        (HERE/'conditional.json').write_text(json.dumps(exact(),indent=1)+'\n')
    else:
        assert len(sys.argv)==1
        verify()
