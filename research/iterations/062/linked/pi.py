"""Zakros sign comparison with whole-carrier omission and copy controls."""
from collections import defaultdict,Counter
from pathlib import Path
import re
import json

from selection import WORD_INDEX

HERE=Path(__file__).resolve().parent


def controls():
    raw=json.loads(WORD_INDEX.read_text())
    for d in raw['documents']:
        f=d['document_face']
        if not f.startswith('ZA ') or 'Tablet' not in d['metadata_text'] or f.startswith('ZA 15'):
            continue
        for g in d['sequences']:
            for sign,c in zip(g['signs'],g['reading_classes'],strict=True):
                if c=='sure-reading':
                    yield f,sign


def validate():
    refs=json.loads((HERE/'pi_index.json').read_text())
    assert list(controls())==[(r['face'],r['sign']) for r in refs[:-1]]
    assert refs[-1]['face']=='ZA 15a' and refs[-1]['sign']=='?' and refs[-1]['n']==23
    assert len(refs)==322
    assert len({(r['face'],r['n']) for r in refs})==len(refs)
    assert all(re.fullmatch('[a-f0-9]{64}',r['sha256']) for r in refs)
    for r in refs:
        r['id']=r['face'][3:]+'#'+str(r['n'])
        r['carrier']=int(re.match('[0-9]+',r['face'][3:])[0])
    return refs


def trial(data,distance,copy,k):
    pool=[i for i,r in enumerate(data[:-1]) if copy or r['carrier'] not in (4,5)]
    byclass=Counter(data[i]['sign'] for i in pool)
    target=len(data)-1
    def classify(i):
        scores=defaultdict(list)
        for j in pool:
            if data[i]['carrier']==data[j]['carrier']:
                continue
            a,b=max(i,j),min(i,j)
            scores[data[j]['sign']].append((distance[a][b],data[j]['id']))
        ranked=[]
        for label,entries in scores.items():
            nearest=sorted(entries)[:k]
            if len(nearest)==k:
                ranked.append((sum(y for y,_ in nearest),label,[z for _,z in nearest]))
        ranking=sorted(ranked)
        calls={label for score,label,g in ranking if score==ranking[0][0]}
        guess=next(iter(calls)) if len(calls)==1 else 'tie'
        return guess,ranking
    target_guess,ranking=classify(target)
    contenders=[dict(label=s,d=x/(k*10**6),source=g,rank=i+1)
                for i,(x,s,g) in enumerate(ranking) if i<5 or s=='PI']
    hits,miss,false,outside=0,[],[],[]
    for i in pool:
        guess,ranks=classify(i)
        r=data[i]
        truth=r['sign']
        if guess==truth:
            hits+=1
        if not any(z[1]==truth for z in ranks):
            outside.append(r['id'])
        if truth=='PI' and guess!=truth:
            miss.append([r['id'],guess])
        if truth!='PI' and guess=='PI':
            false.append([r['id'],truth])
    return dict(include_donors=copy,k=k,n=len(pool),carriers=len({data[i]['carrier'] for i in pool}),
                classes=len(byclass),target_eligible_classes=len(ranking),pi=byclass['PI'],
                total_hits=hits,without_class=len(outside),missed_pi=miss,false_pi=false,
                guess=target_guess,closest=contenders)


def run():
    data=validate()
    matrix=json.loads((HERE/'pi_distances.json').read_text())
    rows=[]
    for k in ('square','preserve'):
        scores=matrix[k]
        assert len(scores)==len(data) and all(len(row)==i for i,row in enumerate(scores))
        for copy in (False,True):
            for n in (1,2):
                rows.append(dict(normalization=k,**trial(data,scores,copy,n)))
    return rows


if __name__=='__main__':
    print(json.dumps(run(),indent=1))
