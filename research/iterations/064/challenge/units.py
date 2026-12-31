"""C064 exact unit comparisons. Run without arguments to verify the archive."""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from units_enum import COUNTS, independent

BASE = Path(__file__).resolve().parent
ITERATIONS = BASE.parents[1]
sys.path.insert(0, str(ITERATIONS))
sys.path.insert(0, str(ITERATIONS/'056'))
from cases import Study
from check_056_060 import replay


def sm(q):
    q = F(q)
    return f'(/ {q.numerator} {q.denominator})'


def pool(n, amount, continuous=False):
    """Written count n, amount in physical units. A finite exact mixture by default."""
    if continuous:
        return f'(and (<= (* {n} u) {amount}) (<= {amount} (* {n} v)))'
    parts = [f'(= (+ (* {n-i} u) (* {i} v)) {amount})' for i in range(n+1)]
    return '(or ' + ' '.join(parts) + ')'


ORDER = {'positive_ordered':'(and (> u 0) (< u v))'}
CAP = {'twofold':'(<= v (* 2 u))'}


def model(n):
    # D = plain = 1. m is the physical measure of E, a that of K.
    # x is the unknown written amount of KH 22 multiplied by m.
    # This is reversible for m>0, by T=x/m. Test a specified T as x = T*m.
    return {
        **ORDER, **CAP,
        'positive_conversions':'(and (> m 0) (> a 0))',
        'X_D10_J':pool(10, sm('1/2')),
        'Y_D4_B':pool(4, sm('1/5')),
        'P_plain4_B':pool(4, sm('1/5')),
        'S_E3_KL':pool(3, '(* (/ 3 20) m)'),
        'T_K14_two':pool(14, '(* 2 a)'),
        'U_E7_unknown':pool(7, 'x'),
        'Z_last_'+str(n):pool(n, '(+ (/ 9 5) c)'),
        'closure':'(= c 0)',
    }


def generate(out):
    study = Study(out, 'u v m a x k c')
    exact = independent()
    def test(name, clauses, ok=True):
        study.test(name, clauses, 'sat' if ok else 'unsat', core=not ok)
    def branch(name, clauses, claim, yes=True, no=True):
        test(name+'_base', clauses)
        test(name+'_yes', clauses | {'proposition':claim}, yes)
        test(name+'_no', clauses | {'opposite':f'(not {claim})'}, no)

    # KH 11 and 22 alone. Normalize the first total to one, x=ratio.
    same = ORDER | {'S_E3':pool(3,'1'), 'U_E7':pool(7,'x')}
    branch('SU_ratio', same | CAP, '(and (>= (* 6 x) 7) (<= (* 3 x) 14))', no=False)
    for label, q in [('min','7/6'),('max','14/3')]:
        test('SU_'+label, same | CAP | {label:f'(= x {sm(q)})'})
    branch('SU_copy', same, '(= x 1)')
    branch('SU_proportional', same | CAP, '(= (* 3 x) 7)')
    branch('SU_copy_capped', same | CAP, '(= x 1)', yes=False)

    # Normalize B to one in the two fours. m is D in plain units, here only.
    fours = ORDER | {'Y_D4':pool(4,'m'), 'P_plain4':pool(4,'1')}
    branch('D_conversion', fours | CAP, '(and (>= (* 2 m) 1) (<= m 2))', no=False)
    branch('D_sixth', fours | {'D_literal':'(= (* 6 m) 1)'}, '(>= v (* 6 u))', no=False)

    # D = 1, a = K-to-D multiplier, J=1/2. Test the sharp interval.
    sides = ORDER | CAP | {'X_D10':pool(10,sm('1/2')), 'T_K14':pool(14,'(* 2 a)')}
    branch('K_conversion',sides,'(and (>= (* 40 a) 7) (<= (* 10 a) 7))', no=False)
    for label,q in [('min','7/40'),('max','7/10')]:
        test('K_'+label,sides | {label:f'(= a {sm(q)})'})

    for name,row in exact['literal'].items():
        # Requirement that each modifier carries its putative fraction value.
        x, s, t = map(sm, row['physical'])
        fixed = {'D_times_J':f'(= x {x})', 'E_times_KL':f'(= m {s})', 'K_times_two':f'(= a {t})'}
        pairs = fixed | ORDER | {'X_D10':pool(10,'x'), 'S_E3':pool(3,'m')}
        branch(name+'_literal', pairs, pool(14,'a'), yes=False)
        test(name+'_continuous', fixed | ORDER | CAP |
             {'X_D10':pool(10,'x',True), 'S_E3':pool(3,'m',True), 'T_K14':pool(14,'a',True)})
        # Two rates from the extreme means are enough once each group can divide freely.
        means = row['means']
        assert max(means) <= 2*min(means)
    free_k = ORDER | CAP | {
        'L_less_K_less_F':'(and (> k (/ 1 20)) (< k (/ 1 8)))',
        'X_D10_J':pool(10,sm('1/12')),
        'Y_D4_B':pool(4,sm('1/30')),
        'S_E3_KL':pool(3,'(* (/ 1 4) (+ k (/ 1 20)))'),
        'T_K14_two':pool(14,'(* 2 k)'),
    }
    branch('release_K',free_k,'(= k (/ 1 10))',yes=False)
    branch('release_K_plain',free_k,pool(4,sm('1/5')),yes=False)
    for n in COUNTS:
        # Block all projected K values at once. The other direction is checked
        # for every value by a rational witness in units_enum.literal_K().
        ks = exact['free_K']['projections'][n]
        support = '(or '+' '.join(f'(= k {sm(q)})' for q in ks)+')'
        branch(f'K_projection_{n}',free_k | {f'Z_D{n}_closed':pool(n,sm('3/10'))},
               support,no=False)

    # Compare all possible scales against the same visible data. No T is read here.
    endpoint = {'U_min':'(= x (* (/ 7 40) m))'}
    fixed_reverse = {'a_common':'(= a (/ 7 20))'}
    reversal = []
    for n in COUNTS:
        block = model(n)
        branch(f'endpoint_{n}',block,'(= x (* (/ 7 40) m))')
        match = block | endpoint
        expected = [q for q in exact['unknown_E']['endpoint'] if q['n']==n]
        triples = [f"(and (= m {sm(q['M'])}) (= u {sm(q['u'])}) (= v {sm(q['v'])}))"
                   for q in expected]
        support = '(or '+' '.join(triples)+')'
        branch(f'endpoint_projection_{n}',match,support,no=False)
        for index,claim in enumerate(triples):
            test(f'endpoint_witness_{n}_{index}',match | fixed_reverse | {'full_projection':claim})
        branch(f'endpoint_D_equals_E_{n}',match | fixed_reverse,'(= m 1)',yes=n==38)
        branch(f'endpoint_E_double_{n}',match | fixed_reverse,'(= m 2)',yes=n!=38,no=n!=18)
        reversal.append(model(n) | fixed_reverse | endpoint)
        for T, label in [('7/36','7_36'),('7/24','7_24')]:
            available = exact['unknown_E']['examples'][T]
            test(f'example_{label}_{n}',block | fixed_reverse | {'conditional_T':f'(= x (* {sm(T)} m))'},n in available)
    open38 = reversal[2] | {'closure':'(>= c 0)', 'double':'(= m 2)'}
    branch('open38_min',open38,'(>= c (/ 1 10))',no=False)
    test('open38_at',open38 | {'at_minimum':'(= c (/ 1 10))'})
    branch('all18_rates',model(18),'(and (= u (/ 1 20)) (= v (/ 1 10)))',no=False)
    branch('all18_reverse',model(18),'(>= a (/ 7 20))',no=False)
    branch('endpoint38_equal_reverse',model(38) | endpoint | {'M_one':'(= m 1)'},
           '(<= a (/ 7 20))',no=False)
    # A new direct D amount per head could instead discriminate on either side.
    for n in (28,38):
        claim = '(>= u (/ 1 30))' if n==28 else '(<= v (/ 1 15))'
        branch('same_D_limit_'+str(n), model(n),claim,no=False)
    branch('KH6_exception',ORDER | {'X_D10':pool(10,sm('1/2')),
           'KH6_D1':pool(1,sm('1/2'))},'(>= v (* 10 u))',no=False)
    study.save()
    (out/'exact.json').write_text(json.dumps(exact,default=str,indent=2)+'\n')


def verify():
    saved = BASE/'units'
    with TemporaryDirectory() as scratch:
        tmp = Path(scratch)
        fresh = tmp/'units'
        generate(fresh)
        def queries(folder):
            return {p.name:p.read_bytes() for p in (folder/'queries').glob('*.smt2')}
        assert queries(saved) == queries(fresh)
        assert (saved/'exact.json').read_bytes() == (fresh/'exact.json').read_bytes()
        totals = Counter()
        for path in sorted((saved/'queries').glob('*.smt2')):
            replay(path,tmp/'audit.smt2',totals)
        assert set(json.loads((saved/'results.json').read_bytes())['cases']) == {
            Path(name).stem for name in queries(saved)}
        assert totals['unsat'] == totals['minimal_conflicts']
        print('PASS C064 modifier test',dict(totals))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Assertions must be enabled.')
    if len(sys.argv) == 3 and sys.argv[1] == '--out':
        folder = Path(sys.argv[2])
        folder.mkdir(exist_ok=False)
        generate(folder)
    elif len(sys.argv) == 1:
        verify()
    else:
        sys.exit('usage: python3 -B units.py [--out NEW_DIRECTORY]')
