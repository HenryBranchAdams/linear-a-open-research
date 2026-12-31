"""All order-preserving groupings on the HT 95 spelling and boundary branches."""
from itertools import combinations,permutations
from collections import Counter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
KEY=dict(A='DA-ME',M='MI-NU-TE',S='SA-RU',K='KU-NI-SU',D='DI-DE-RU',
         E='QE-RA₂-U',Q='QA-RA₂-WA',Z='DA-ZA')
# GORILA I 135, 155. The point at issue on b is isolated below.
A=dict(zip('AMSKDE',[10,10,20,10,10,7],strict=True))
H=dict(zip('KSDQAM',[20,20,20,10,20,20],strict=True))


def subsequences(s):
    return {''.join(a) for i in range(len(s)+1) for a in combinations(s,i)}


def common(*strings):
    inter=set.intersection(*map(subsequences,strings))
    return sorted(x for x in inter if len(x)==max(map(len,inter)))


def scoring(seq,b,h):
    rows=''.join(q for q in seq if q in h and q in A and q in b)
    prediction={q:h[q]-A[q] for q in rows}
    error={q:b[q]-p for q,p in prediction.items() if b[q]!=p}
    unique=sorted(set(prediction.values()))
    return dict(sequence=seq,shared=rows,prediction=prediction,errors=error,
                n=len(rows),hits=len(rows)-len(error),different_predictions=unique)


def contrast(seq,a,b,h):
    return [scoring(s,b,h) for s in common(a,seq)]


def permutations_test(a,b):
    counts=Counter()
    for p in map(''.join,permutations(b)):
        choices=common(a,p)
        n=len(choices[0])
        counts['all']+=1
        counts['length_'+str(n)]+=1
        counts['match_or_longer']+=int(n>=len(common(a,b)[0]))
        counts['sole_move_S']+=int(choices==[a.replace('S','')])
        if 'AM' in p and 'KD' in p and p.endswith('E'):
            counts['two_pairs_last_fixed']+=1
            counts['paired_match_or_longer']+=int(n>=len(common(a,b)[0]))
            counts['paired_sole_move_S']+=int(choices==[a.replace('S','')])
    return dict(counts)


def run():
    rows=[]
    for variant,sa,sb in [
        ('ME_ten','AMSKDE','SAMKDE'),
        ('ZA_ten','AMSKDE','SZMKDE'),
        ('ME_stop_or_separate','AMSKDE','AMKDE'),
        ('ZA_stop_or_separate','AMSKDE','ZMKDE'),
        ('undotted_ME','ASDE','SAKDE'),
        ('undotted_exclude_disagreement','ASDE','SKDE'),
        ('undotted_exclude_disagreement_and_Sb','ASDE','KDE')]:
        for merger in (False,True):
            h={('E' if k=='Q' and merger else k):v for k,v in H.items()}
            b=dict.fromkeys(sb,10)
            # Selection uses only position and spelling. No quantities enter
            # the LCS routine or determine whether the 86 row participates.
            order=''.join(h)
            moved=order[-2:]+order[:-2]
            allrows=''.join(q for q in sa if q in sb)
            p=common(sa,sb)
            rows.append(dict(variant=variant,Q_as_E=merger,a=sa,b=sb,
                 all_shared=scoring(allrows,b,h),longest_95=[scoring(x,b,h) for x in p],
                 required_95=''.join(q for q in sa if all(q in x for x in p)),
                 three_in_order=common(sa,sb,order),three_ADU_first=common(sa,sb,moved),
                 ADU_only=common(sa,sb,'AM')))
    first,alt=rows[0],rows[2]
    assert first['required_95']=='AMKDE' and first['all_shared']['errors']=={'S':10}
    assert first['longest_95'][0]['prediction']==dict.fromkeys('AMKD',10)
    assert first['three_ADU_first']==['AMKD']
    assert alt['required_95']=='KDE'
    assert [o['sequence'] for o in alt['longest_95']]==['MKDE','SKDE']
    assert rows[1]['longest_95'][0]['errors']=={'E':7}
    # If the ten on b.1 states a rate, it forecasts all five b.2-5 quantities.
    # The transferred one-rate hypothesis is already risky on the other lists.
    tests=[]
    for name,groups in [('95b','SAMKDE'),('95a','AMSKDE'),('86a_upper','KSDQ'),('86a_lower','AM')]:
        source={'95b':dict.fromkeys('SAMKDE',10),'95a':A}.get(name,H)
        estimate=source[groups[0]]
        tests.append(dict(source=name,forecast=estimate,followers=groups[1:],
                          misses={q:source[q] for q in groups[1:] if source[q]!=estimate}))
    return dict(key=KEY,rows=rows,permutations=permutations_test('AMSKDE','SAMKDE'),initial_rate=tests)


if __name__=='__main__':
    print(json.dumps(run(),indent=1,ensure_ascii=False))
