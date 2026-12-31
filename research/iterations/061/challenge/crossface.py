"""C061 retrospective supplement. Replay or write Z3 and rational models."""
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '056'))
from cases import Study
from engine import ev, read

VARS = 'j e c x y t q f l a d r z m n h u v w'
DOMAIN = {
    'J': '(and (> j 0) (< j 1))',
    'E': '(and (> e 0) (< e 1))',
    'JE': '(and (> c 0) (< c 1))',
    'add_JE': '(= c (+ j e))',
    'x': '(and (> x 0) (< x 1))',
    'y': '(and (> y 0) (< y 1))',
    't': '(and (> t 0) (< t 1))',
    'q': '(or (= q 0) (= q 1) (= q 2) (= q 3))',
    'F': '(and (> f 0) (< f 1))',
    'L2': '(and (> l 0) (< l 1))',
    'A': '(and (> a 0) (< a 1))',
    'a9_extra': '(and (>= d 0) (<= d 1))',
    'b6_extra': '(and (>= r 0) (< r 1))',
    'b3': '(or (= z 0) (= z 10))',
    'b_gap': '(>= m 0)',
    'b1_tail': '(or (= n 0) (= n (+ j e)))',
    'H': '(and (> h 0) (< h 1))',
    'other_goods': '(>= w 0)',
    'front_error': '(= u (- (+ 6 d) (+ 1 x q y c c)))',
    'back_error': '(= v (- (+ 11 1 n 4 1 z j l a e f m) (+ 20 5 r)))',
}
CAL = dict(DOMAIN, HT104='(= (+ 45 j 20 j 29) 95)', E_value='(= e (/ 1 4))')
FULL = dict(CAL, point='(= z 10)', reverse='(= n (+ j e))')
SHORT = dict(FULL, reverse='(= n 0)')
DIVIDER = dict(FULL, point='(= z 0)', F_value='(= f (/ 1 8))',
               L_bound='(< l (/ 1 8))', A_bound='(< a (/ 1 2))')
LINK = {
    'copied': '(and (= x y) (= y t))',
    'goods_EJ': '(= (+ 8 e 8 e j 4 t 4 e w) (+ 25 h))',
    'no_extra_goods': '(= w 0)',
    'no_extra_b': '(= m 0)',
    'F_value': '(= f (/ 1 8))',
    'AL': '(= (+ a l) (/ 1 8))',
    'same_closing': '(= r h)',
    'HT93': '(<= (+ j h) 1)',
}
POOL = '(= u v)'
DIRECT = '(= u 0)'


def construct(q, x, skip=0, point=10, m=0, e=F(1,4), y=None, f=F(1,8),
              a=F(1,12), l=F(1,24), d=None, r=None):
    """Direct arithmetic from separate edited quantities. No solver assignments used."""
    j = F(1,2)
    if y is None:
        y = x
    h = sum([8+e, 8+e+j, 4+x, 4+e])-25
    if r is None:
        r = h
    front = [1+x, q+y, j+e, j+e]
    reverse = [11, 1+(0 if skip else j+e), 4, 1, point, j+l, a, e+f, m]
    v = sum(reverse)-20-5-r
    if d is None:
        d = v+sum(front)-6
    u = 6+d-sum(front)
    assert 0 <= d <= 1 and 0 <= r < 1
    assert 0 < x < 1 and 0 < y < 1 and q in (0,1,2,3)
    return dict(a_rows=front, b_rows=reverse, q=q, d=d, r=r, H_if_EJ=h, u=u, v=v)


def hand_checks():
    full = construct(0, F(1,12))
    short = construct(1, F(1,12), skip=1)
    direct = construct(3, F(1,4), d=0)
    assert full['d'] == F(1,12) and full['r'] == F(1,3) and full['u'] == full['v'] == F(41,12)
    assert short['d'] == F(1,3) and short['u'] == short['v'] == F(8,3)
    assert direct['u'] == 0 and direct['H_if_EJ'] == F(1,2)
    # A real interval reaches arbitrarily close to, but never reaches, the divider bound.
    constructed = {}
    for k in (100, 10000, 1000000):
        eps = F(1,k)
        case = construct(3, F(1,4)-eps/2, point=0, m=F(23,4)+2*eps,
                         l=F(1,8)-eps/2, a=F(1,2)-eps/2, d=0, r=0)
        assert case['u'] == case['v'] == eps
        constructed[str(k)] = case
    # q=2 survives if one JE-equivalent increment is removed on b.
    two = construct(2, F(1,16), skip=1, r=F(3,4))
    assert two['d'] == F(7,8) and two['u'] == two['v'] > 0
    # q=2 can also survive the full reading with a smaller E.
    smaller = construct(2, F(1,16), e=F(3,20), r=F(39,40))
    assert smaller['d'] == 1 and smaller['u'] == smaller['v'] > 0
    return dict(full=full, short=short, direct=direct, divider=constructed,
                two_short=two, two_full_small_E=smaller)


def cases(study):
    def test(name, clauses, status):
        study.test(name, clauses, status, status == 'unsat')
    for label, base in [('raw',DOMAIN), ('full',FULL), ('short',SHORT), ('divider',DIVIDER)]:
        test(label+'_base', base, 'sat')
        test(label+'_direct', dict(base, rule=DIRECT), 'sat')
        test(label+'_nondirect', dict(base, rule='(not (= u 0))'), 'sat')
        test(label+'_pool', dict(base, rule=POOL), 'sat')
        test(label+'_nonpool', dict(base, rule='(not (= u v))'), 'sat')
    pooled = dict(FULL, rule=POOL)
    test('full_zero_strokes', dict(pooled, count='(= q 0)'), 'sat')
    test('full_one_stroke', dict(pooled, count='(= q 1)'), 'sat')
    test('full_two_or_more', dict(pooled, count='(>= q 2)'), 'unsat')
    test('full_bare_both', dict(pooled, ends='(and (= d 0) (= r 0))'), 'unsat')
    test('full_one_small_ends', dict(pooled, count='(= q 1)', ends='(<= (+ d r) 1)'), 'unsat')
    test('full_positive', dict(pooled, reverse_sign='(<= u 0)'), 'unsat')
    test('full_two_small_E', dict(pooled, E_value='(< e (/ 1 4))', count='(= q 2)'), 'sat')
    test('full_two_longer_b', dict(pooled, b6_extra='(and (>= r 1) (< r 2))', count='(= q 2)'), 'sat')
    test('full_two_different_unit', dict(pooled, rule='(= (* 3 u) v)', count='(= q 2)'), 'sat')
    test('short_two', dict(SHORT, rule=POOL, count='(= q 2)'), 'sat')
    test('short_three', dict(SHORT, rule=POOL, count='(= q 3)'), 'unsat')
    div = dict(DIVIDER, rule=POOL, positive='(> u 0)')
    test('divider_positive', div, 'sat')
    test('divider_positive_gap_bound', dict(div, gap='(<= m (/ 23 4))'), 'unsat')
    test('divider_positive_near', dict(div, gap='(< m 5.75001)'), 'sat')
    test('divider_any_sign_small_gap', dict(DIVIDER, rule=POOL, gap='(<= m (/ 17 4))'), 'unsat')
    test('divider_negative', dict(DIVIDER, rule=POOL, negative='(< u 0)'), 'sat')
    for mode, base, rule, claim in (
        ('direct', FULL, DIRECT, '(and (= q 3) (= d 0) (= x (/ 1 4)) (= h (/ 1 2)))'),
        ('offset', FULL, POOL, '(and (= q 0) (= d x))'),
        ('offset_short', SHORT, POOL, '(and (= q 1) (= d (+ x (/ 1 4))))'),
    ):
        linked = {**base, **LINK}
        test(mode+'_linked_base', linked, 'sat')
        test(mode+'_linked_no', dict(linked, rule=f'(not {rule})'), 'sat')
        group = dict(linked, rule=rule)
        test(mode+'_linked_yes', group, 'sat')
        test(mode+'_linked_prediction', dict(group, predicted=claim), 'sat')
        test(mode+'_linked_block', dict(group, block=f'(not {claim})'), 'unsat')
    linked = {**FULL, **LINK}
    test('offset_unlinked_one', dict(linked, copied='(= x y)', rule=POOL, count='(= q 1)'), 'sat')
    test('offset_extra_one', dict(linked, no_extra_goods='(> w 0)', rule=POOL, count='(= q 1)'), 'sat')
    test('direct_earlier_H', dict(linked, HT93='(< (+ j h) 1)', rule=DIRECT), 'unsat')
    test('direct_larger_H', dict(linked, HT93='(> (+ j h) 1)', rule=DIRECT), 'sat')
    test('direct_E_only_two', dict(linked, goods_EJ='(= (+ 24 (* 3 e) t w) (+ 25 h))',
                                  count='(= q 2)', rule=DIRECT), 'sat')


def run(dest):
    study = Study(dest, VARS)
    cases(study)
    study.save()
    data = json.dumps(hand_checks(), indent=2, default=str)+'\n'
    (dest / 'independent.json').write_text(data)


def replay(saved):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'offset'
        run(path)
        # Models may differ by Z3 version. Recheck the archived witnesses against
        # their own clauses, and compare generated declarations, inputs and status.
        original = json.loads((saved/'results.json').read_text())
        new = json.loads((path/'results.json').read_text())
        assert original['variables'] == new['variables'] == VARS
        assert original['cases'].keys() == new['cases'].keys()
        assert (saved/'independent.json').read_bytes() == (path/'independent.json').read_bytes()
        assert {p.name for p in (saved/'queries').glob('*.smt2')} == {n+'.smt2' for n in new['cases']}
        for name, answer in original['cases'].items():
            assert answer['status'] == new['cases'][name]['status']
            qf = 'queries/'+name+'.smt2'
            assert (saved/qf).read_bytes() == (path/qf).read_bytes()
            lines = (saved/qf).read_text().splitlines()
            clauses = {lines[i-1][2:]:read(t)[1] for i,t in enumerate(lines) if t.startswith('(assert ')}
            def validate(values, keys):
                numbers = {var:F(value) for var, value in values.items()}
                assert set(numbers) == set(VARS.split())
                for key in keys:
                    assert ev(clauses[key], numbers) is True, (name,key)
            if answer['status']=='sat':
                validate(answer['values'], clauses)
            else:
                assert answer['conflict'] == new['cases'][name]['conflict']
                assert set(answer['conflict']) == set(answer['delete_one'])
                for key, values in answer['delete_one'].items():
                    validate(values,set(answer['conflict'])-{key})


if __name__ == '__main__':
    if len(sys.argv) == 1:
        replay(HERE / 'offset')
    elif len(sys.argv) == 3 and sys.argv[1] == '--write':
        output = Path(sys.argv[2])
        output.mkdir(parents=True, exist_ok=False)
        run(output)
    else:
        raise SystemExit('Use no arguments to replay or --write NEW_DIRECTORY.')
