"""Validate a lower-branch test against non-HT sure readings."""
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import quote

from selection import TARGETS, WORD_INDEX, check

HERE = Path(__file__).resolve().parent


def external():
    for d in json.loads(WORD_INDEX.read_text())['documents']:
        if d['document_face'].startswith('HT '):
            continue
        for group in d['sequences']:
            for i,(sign,certainty) in enumerate(zip(group['signs'], group['reading_classes'], strict=True)):
                if sign in ('ZA','ME') and certainty == 'sure-reading':
                    yield dict(face=d['document_face'],word=group['form'],position=i+1,sign=sign)


def selection():
    locked = json.loads((HERE/'external.json').read_text())
    assert len(locked) == 30
    for r,known in zip(locked,external(),strict=True):
        assert all(r[k]==v for k,v in known.items())
        face = quote(r['face'])
        assert r['url']==f'https://sigla.phis.me/document/{face}/{face}_{r["index"]-1}.png'
    return locked


def upper(index):
    return re.sub('[ab]$', '', index.split('#')[0])


def features(d):
    assert len(d['separations'])==len(d['rows'])
    assert d['width']>=d['spread']>0
    def mark(ok):
        return 'ME' if ok else 'ZA'
    def limbs(thresh):
        return mark(sum(x*100 >= thresh*2*d['width'] for x in d['separations'])>=2)
    return dict(lower=limbs(25),narrow=limbs(20),wide=limbs(30),
                spread=mark(d['spread']*100>40*d['width']))


def run():
    local = [{**r,'face':'HT '+r['face']} for r in check()]
    foreign = selection()
    data = json.loads((HERE/'limbs.json').read_text())
    known = {i:v['sign'] for i,v in enumerate(local) if v['face'][3:] not in TARGETS}
    assert len(known)==20
    cases=[]
    for i,(r,d) in enumerate(zip(local+foreign,data,strict=True)):
        assert d['id']==f'{r["face"]}#{r["index"]}'
        cohort='holdout' if i>=len(local) else 'trained' if i in known else 'target'
        predictions=features(d)
        if cohort=='holdout':
            a=[[d['symmetric'][j] for j,s in known.items() if s==z] for z in ('ME','ZA')]
            for k,key in ((1,'nearest'),(3,'three')):
                x,y=[sum(sorted(g)[:k])/k for g in a]
                predictions[key]='ME' if x<y else 'ZA' if x>y else 'tie'
        cases.append(dict(id=d['id'],entry=r['sign'],cohort=cohort,**predictions))
    for cohort in ('trained','target','holdout'):
        rows=[r for r in cases if r['cohort']==cohort]
        c=Counter(r['entry'] for r in rows)
        docs={upper(r['id']) for r in rows}
        errors={}
        for k in sorted(set(rows[0])-{'id','entry','cohort'}):
            bad=[r['id'] for r in rows if r[k]!=r['entry']]
            errors[k]=dict(signs=bad,carriers=sorted(set(map(upper,bad))))
        yield dict(cohort=cohort,counts=c,carriers=len(docs),errors=errors,cases=rows)


if __name__=='__main__':
    print(json.dumps(list(run()),indent=1))
