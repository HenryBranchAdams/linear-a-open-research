"""Unquantified introductions and transfer across tablet-coded records."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations
import json
import sys
from switch import m, D, ADU, GAP

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'062/linked'))
from census import carrier
T={k:v for k,v in D.items() if v['support']=='Tablet'}
TE='𐘃'
FAMILY=('GRA','OLE','VIN','VIR','CYP','OLIV')


def bucket(y):
    return next((f for f in FAMILY if y.startswith(f)),'other')


def all_groups():
    for k,v in T.items():
        seq=[(i,x,t) for i,(x,t) in enumerate(zip(v['words'],v['transliteratedWords']))
             if not m['sep'](x)]
        for p,(i,x,t) in enumerate(seq):
            if len(x)<2 or not m['sign'](x): continue
            a=p-1
            if p and seq[p-1][1]!='—' and len(seq[p-1][1])==1 and m['sign'](seq[p-1][1]):
                a-=1
            initial=a<0 or seq[a][1]=='—'
            pre=seq[p-1][1] if p-a==2 and initial else None
            stop=next((q for q in range(p+1,len(seq)) if seq[q][1]=='—'),len(seq))
            rest=seq[p+1:stop]
            # TE immediately on the right is treated as a possible adjunct.
            right=bool(rest and rest[0][1]==TE)
            rest=rest[int(right):]
            chain=[]
            hit=False
            direct=False
            amount=None
            cut=False
            for f,z,name in rest:
                tail=z.strip(GAP)
                if m['whole'](tail) or m['frac'](tail):
                    hit=True
                    amount=z
                    cut=GAP in z
                    direct=not chain and not right
                    break
                if not m['sign'](z):
                    break
                chain.append([z,name])
            label = 'unknown'
            if hit:
                if not chain: label='zero'
                elif len(chain)>1: label='chain'
                elif len(chain[0][0])==1: label='singleton'
                else: label='label'
            products=[(u,n) for u,n in chain if bucket(n)!='other']
            product=products[0] if products else None
            pos='first' if not p else ('after_rule' if seq[p-1][1]=='—' else 'later')
            yield dict(face=k,site=m['fields'][k][0],hand=m['fields'][k][1],object=carrier(k),
                       group=x,name=t,i=i,position=pos,initial=initial,pre=pre,post_te=right,
                       TE=pre==TE or right,direct=direct,divider=(i+1<len(v['words']) and
                       v['words'][i+1]=='𐄁'),chain=chain,shape=label,amount=amount,cut=cut,
                       product=product[0] if product else None,
                       family=bucket(product[1]) if product else None)


def predict(v,field):
    c=Counter(r[field] for r in v if r[field] not in (None,'unknown'))
    return next((key for key in c if c[key]==max(c.values()) and
                 list(c.values()).count(c[key])==1),None)


def run():
    rows=list(all_groups())
    hits=defaultdict(list)
    for r in rows:
        if r['initial'] and r['face']!='HT86b':
            hits[r['group']].append(r)
    kept={x:v for x,v in hits.items() if len({r['object'] for r in v})>=2}
    predictions=[]
    for group,v in kept.items():
        for row in v:
            for scope in ('others','site','neighbor','another_site'):
                peers=[r for r in v if r['object']!=row['object']]
                if scope=='site': peers=[r for r in peers if r['site']==row['site']]
                if scope=='another_site': peers=[r for r in peers if r['site']!=row['site']]
                if scope=='neighbor': peers=[r for r in peers if r['TE']==row['TE']]
                # Pool neighboring-category predictions only over the exact same heading
                # and same presence or absence of TE. The feature is known at prediction.
                for field in ('direct','shape','product','family'):
                    y=row[field] if row['shape']!='unknown' else None
                    pred=predict([r for r in peers if r['shape']!='unknown'],field)
                    if y in (None,'unknown'): state='unscored'
                    elif pred is None: state='abstain'
                    else: state='hit' if pred==y else 'miss'
                    predictions.append([row['face'],row['i'],row['name'],scope,field,pred,y,state])
    totals=defaultdict(Counter)
    for k,i,n,scope,field,p,y,z in predictions:
        totals[('A-DU' if n=='A-DU' else 'other')+'|'+scope+'|'+field][z]+=1
    census={}
    for x,v in kept.items():
        matches=[r for r in rows if r['group']==x and r['face']!='HT86b']
        census[v[0]['name']]=dict(n=len(matches),faces=len({r['face'] for r in matches}),
              carriers=len({r['object'] for r in matches}),openings=len(v),
              hands=sorted({r['hand'] for r in v if r['hand']}),
              numbered=[r['face'] for r in matches if r['direct']],
              divides=sum(r['divider'] for r in v),sources=matches)
    # All other openings containing freestanding TE, even if not repeated.
    te=[r for r in rows if r['initial'] and r['TE'] and r['group']!=ADU]
    multiple=Counter(r['group'] for r in rows if r['face']!='HT86b')
    common={x:[r for r in rows if r['group']==x and r['face']!='HT86b']
            for x,n in multiple.items() if n>=7}
    return dict(opening_count=sum(map(len,hits.values())),opening_forms=len(hits),
                distinct_recurrent=len(kept),census=census,predictions=predictions,
                totals=totals,te_others=te,common=common)


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
