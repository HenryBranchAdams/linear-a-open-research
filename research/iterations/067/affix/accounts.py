"""Necessary conditions for the proposed transfer and its numerical competitors."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import json
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'056'))
from cases import Study


def formal(out):
    s=Study(out,'A B C U W D N F J E K P R T S X Y Z')
    def test(k,obs,ok=True):
        s.test(k,obs,'sat' if ok else 'unsat',core=not ok)

    # A = HT 29, B = HT 99b, C = ZA 20, U = any unobserved postings.
    # W = horizontal pitch, in normalized drawing units, if extending the last
    # tally on the same line into the break. N = relation of the opening six.
    base=dict(ht29_positive='(> A 0)',ht99b_visible='(>= B 1)',
              za20='(= C 3)',missed_nonnegative='(>= U 0)')
    test('RU_open',base)
    pitch=dict(if_extended='(=> (> B 1) (>= W 120))',even_five_pitches='(<= W 75)')
    thesis=dict(cross_sum='(= (+ A B) C)')
    copy=dict(same_as_99='(= B C)')
    head=dict(opening='(= (+ 2 1 B U) 6)')
    closed=dict(exhaustive='(= U 0)')
    for label,expr in [('sum',thesis),('copy',copy),('exhaustive',head|closed),
                       ('open_six',head),('independent',{})]:
        obs=base|expr
        test('RU_'+label,obs)
        if label in ('copy','exhaustive'):
            test('RU_'+label+'_regular',obs|pitch,False)
            test('RU_'+label+'_unbounded',obs|dict(if_extended=pitch['if_extended']))
            test('RU_'+label+'_ordinary_one',obs|dict(final='(= B 1)'),False)
        else:
            test('RU_'+label+'_regular',obs|pitch)
            test('RU_'+label+'_ordinary_one',obs|dict(final='(= B 1)'))
            test('RU_'+label+'_regular_extra',obs|pitch|dict(more='(> B 1)'),False)
    test('RU_3_both_ways',base|copy|thesis,False)
    test('RU_3_closed_six_and_sum',base|head|closed|thesis,False)
    test('RU_3_open_under_sum',base|head|pitch|thesis)
    test('RU_3_open_under_sum_other_29',base|head|pitch|thesis|dict(other='(not (= A 2))'),False)
    test('RU_more_than_two_on_29',base|thesis|dict(cont='(> A 2)'),False)
    test('RU_just_one_on_29',base|thesis|dict(low='(= A 1)'))
    test('RU_more_when_unlinked',base|pitch|dict(cont='(> A 2)'))
    test('RU_just_one_unlinked',base|pitch|dict(low='(= A 1)'))
    test('RU_opening_budget',base|head|pitch)
    test('RU_opening_two_missing',base|head|pitch|dict(missing='(= U 2)'))
    test('RU_opening_other_missing',base|head|pitch|dict(missing='(not (= U 2))'),False)
    for d in (-1,1):
        test('RU_direction_'+('in' if d==1 else 'out'),base|head|pitch|thesis|dict(role=f'(= D {d})'))

    # The same and extended PA-JA comparison. No value required for a positive F or DD.
    pj=dict(ht41='(= A (+ 2 K))',DD='(> K 0)',ht8='(= B (+ 1 F))',positive_F='(> F 0)',
            ht88='(= C 1)',ht29_pj='(> P 0)',za10='(= R 1)')
    test('PA_records',pj)
    for name,transfer,ok in [
            ('bare_to_extended','(= A R)',False),('ht8_copy','(= B R)',False),
            ('ht88_copy','(= C R)',True),('ht29_copy','(= P R)',True),
            ('sum','(= (+ B C P) R)',False),('same_all','(and (= B C) (= C P) (= P R))',False)]:
        test('PA_'+name,pj|dict(transfer=transfer),ok)
    test('PA_HT29_apparent_against_ZA',pj|dict(low='(>= P 2)',identity='(= P R)'),False)
    test('SA_MA_summary',dict(shares='(= (+ 35 4) S)',target='(= S 5)'),False)

    # T = TA posting at ZA 5b, S = SE posting at ZA 8. N = PK 1.
    maka=dict(za5b='(or (= T 2) (= T 3))',za8='(= S (+ 2 X))',pk1='(= N 1)')
    prop=dict(proper='(and (> X 0) (< X 1))')
    test('MA_open',maka)
    test('MA_proper',maka|prop)
    test('MA_unchanged',maka|prop|dict(copy='(= T S)'),False)
    test('MA_unchanged_open',maka|dict(copy='(= T S)'))
    test('MA_both_TA_same',maka|prop|dict(copy='(= T N)'),False)
    test('MA_SE_sum_TA',maka|prop|dict(summary='(= (+ T N) S)'),False)
    test('MA_SE_minus_PK',maka|prop|dict(reduced='(= (- T N) S)'),False)
    for t in (2,3):
        row=maka|prop|dict(choose=f'(= T {t})')
        test(f'MA_{t}_base',row)
        test(f'MA_{t}_same_whole',row|dict(floor='(and (<= T S) (< S (+ T 1)))'),t==2)
        test(f'MA_{t}_lower',row|dict(lower='(< S T)'),t==3)
        test(f'MA_{t}_higher',row|dict(higher='(> S T)'),t==2)
        test(f'MA_{t}_nominal',row|dict(EJ='(= (* 4 X) 3)'))
        test(f'MA_{t}_same_without_proper',maka|dict(choose=f'(= T {t})',equal='(= T S)'))

    # A shared suffix effect on the administrative row position. 1 represents
    # counted immediately or through one singleton. 0 represents a longer chain.
    slots=dict(za20_extended='(= X 1)',ht99b_base='(= Y 1)',ht21_extended='(= Z 0)')
    test('slot_observations',slots)
    test('slot_required_shift',slots|dict(different='(not (= X Y))'),False)
    test('slot_same_role',slots|dict(same='(= X Y)'))
    test('slot_general_se',slots|dict(always='(= X Z)'),False)
    test('slot_common_family',slots|dict(common='(= D 1)',same='(= X Y)'))
    test('slot_independent_names',slots|dict(independent='(= D 0)',same='(= X Y)'))
    s.save()


def verify():
    with TemporaryDirectory() as d:
        path=Path(d)/'accounts'
        formal(path)
        stored=HERE/'accounts'
        assert {p.name:p.read_bytes() for p in (path/'queries').glob('*')}=={
               p.name:p.read_bytes() for p in (stored/'queries').glob('*')}
        assert json.loads((path/'results.json').read_text())==json.loads((stored/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        formal(HERE/'accounts')
    else:
        assert len(sys.argv)==1
        verify()
