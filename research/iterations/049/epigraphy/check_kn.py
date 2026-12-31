"""Conditional precomputed contrasts, not a reading of the Knossos handle."""
import json
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations,combinations_with_replacement, permutations
from math import comb, factorial
from collections import Counter
from hashlib import sha256
p=Path(__file__).resolve().parent
def run():
    assert sha256((p/'KNZG58_PROTOCOL.md').read_bytes()).hexdigest()==(p/'KNZG58_PROTOCOL.sha256').read_text().split()[0]
    f=dict(zip('J E B D F K L2 A L3 L4 L6'.split(),[Q(1,i) for i in (2,4,5,6,8,10,20,24,30,40,60)]))
    a,b=[dict(f,H=Q(1,i)) for i in (7,9)]
    for table in (a,b):
        ranking=sorted(table,key=table.get,reverse=True)
        assert abs(ranking.index('F')-ranking.index('H'))==1
    def value(table,group): return sum(table[k] for k in group)
    def passes(table,groups,collision=False):
        return all((v:=value(table,g))<1 and not(collision and v in table.values()) for g in groups)
    def tally(groups,collision=False):
        return ['neither','H_1_9_only','H_1_7_only','both'][2*passes(a,groups,collision)+passes(b,groups,collision)]
    counts={}; examples={}
    for size in (2,4,6):
        for use_collision in (False,True):
            key=f'n{size}'+('_collision' if use_collision else '_proper')
            counts[key]=Counter()
            examples[key]=[]
            for g in combinations(a,size):
                result=tally([g],use_collision)
                counts[key][result]+=1
                if result.endswith('_only'):
                    examples[key].append({'sign_set':list(g),'pass':result,'sum_if_1_7':str(value(a,g)),'sum_if_1_9':str(value(b,g))})
            assert sum(counts[key].values())==comb(12,size)
    for use_collision in (False,True):
        key='two_amounts'+('_collision' if use_collision else '_proper')
        counts[key]=Counter()
        for d in combinations(a,4):
            rem=tuple(k for k in a if k not in d)
            for e in combinations(rem,2):
                counts[key][tally([d,e],use_collision)]+=1
        assert sum(counts[key].values())==comb(12,6)*comb(6,2)
    # Derive rather than assign all six-sign strings for two internally ordered faces.
    orders=[s for s in permutations('abcdef') if list(s[:4])==sorted(s[:4]) and list(s[4:])==sorted(s[4:])]
    assert len(orders)==comb(6,2)
    # Every fixed 4+2 partition of descending sequences has 15 possible interleavings.
    assert sum(s[3]<s[4] for s in orders)==1
    return {'scope':'Conditional model space only. No ancient sign identifications or probabilities.', 'within_face_ordered_pairs':comb(4,2)+comb(2,2),'cross_face_pairs':4*2,'descending_ranks_compatible_with_separate_faces':len(orders),'counts':counts,'diagnostic_sets':examples}
if __name__=='__main__':
    result=run()
    (p/'KNZG58_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result['counts'], indent=2))
    print(result['diagnostic_sets']['n6_proper'])
