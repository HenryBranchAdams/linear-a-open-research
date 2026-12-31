"""Exact arithmetic for the conditional HT 123a rounding test. No inputs or writes."""
from fractions import Fraction as F
from math import ceil, floor
import json

J, E, X, H = F(1, 2), F(1, 4), F(1, 12), F(1, 3)
rows = {
    'HT123a_OLIV': [31, 31+J, 16, 15],
    'HT123a_308': [8+E, 8+J+E, 4+X, 4+E],
    'HT123a_KI': [1+X, 2+X, J+E, J+E],
    'HT104': [45+J, 20+J, 29],
}
def scenarios(vals, n):
    def result(rule):
        amounts=[F(rule(n*value),n) for value in vals]
        return {'row_sum':str(sum(amounts)), 'round_total':str(F(rule(n*sum(vals)),n))}
    return {name:result(fn) for name,fn in {
        'floor':floor,
        'nearest_half_down':lambda x:ceil(x-J),
        'nearest_half_up':lambda x:floor(x+J),
        'nearest_half_even':round,
        'ceiling':ceil,
    }.items()}

def partitions(n):
    if n==0:
        yield ()
        return
    for groups in partitions(n-1):
        yield groups+((n-1,),)
        for idx,group in enumerate(groups):
            yield groups[:idx]+(group+(n-1,),)+groups[idx+1:]

def by_tail(vals):
    tails={v%1 for v in vals}
    return sum(ceil(sum(x for x in vals if x%1==t)) for t in tails)

def main():
    whole={k:scenarios(vals,1) for k,vals in rows.items()}
    half={k:scenarios(vals,2) for k,vals in rows.items()}
    O,M,K,C=rows.values()
    assert (sum(O),sum(M),sum(K),sum(C))==(93+J,25+H,F(14,3),95)
    assert 6-sum(K)==F(4,3)
    assert sum(K)+F(4,3)==6  # actual total displacement is strictly less for n >= 3
    assert {x['row_sum'] for x in whole['HT123a_KI'].values()}=={'3','5','7'}
    assert {x['round_total'] for x in whole['HT123a_KI'].values()}=={'4','5'}
    assert [k for k,x in half['HT123a_KI'].items() if F(x['row_sum'])>=6]==['ceiling']
    assert half['HT123a_308']['ceiling']['row_sum']=='53/2'
    assert whole['HT104']['ceiling']['row_sum']=='96'
    assert whole['HT104']['nearest_half_even']['row_sum']=='95'
    assert sum(K)==5+2*H-4*E
    assert O[3]+K[3]-4*M[3]==J-1-3*E<0
    grouped={}
    for partition in partitions(4):
        label='|'.join(''.join(str(i+1) for i in block) for block in partition)
        pieces=[sum(K[i] for i in block) for block in partition]
        grouped[label]=sum(map(ceil,pieces))
    assert len(grouped)==15 and grouped['12|34']==6
    assert [by_tail(r) for r in rows.values()]==[94,27,6,95]
    assert (sum(O)/3-sum(M))==F(35,6)
    print(json.dumps({
        'assumed_fractions':dict(J=str(J), E=str(E), X=str(X), H=str(H)),
        'exact':{k:{'rows':list(map(str,r)), 'sum':str(sum(r))} for k,r in rows.items()},
        'whole':whole, 'half':half,
        'strict_row_error_bound_for_n_at_least_3':'<4/n <= 4/3',
        'KI_ceiling_by_partition_of_rows':grouped,
        'ceil_by_shared_tail':{k:by_tail(v) for k,v in rows.items()},
        'OLIV_sum_over_3_minus_308_sum':str(sum(O)/3-sum(M)),
        'KI_gap_to_six':str(6-sum(K)),
        'DA_TU_OLIV_plus_KI_minus_4_times_308':str(O[3]+K[3]-4*M[3]),
    }, indent=2))
if __name__=='__main__':
    main()
