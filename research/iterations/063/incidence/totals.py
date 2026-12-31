"""Scope controls for Dn. A blank animal amount is never entered as zero."""
from collections import Counter,defaultdict
import json

from incidence import BASE,CENSUS,DMG,FOCI,profiles,left_right,CREDIT


def summary(rec):
    """Only clean local pairs. Completeness is stricter than a nonzero subtotal."""
    pairs=rec['animals']
    c=[0,0,0]
    n=0
    for i,line,item,mod,number,reasons in pairs:
        if reasons or number is None:
            continue
        n+=1
        c[0]+=number
        if mod!='o':
            c[1]+=number
        if not mod and item=='OVIS:m':
            c[2]+=number
    return dict(head=rec['head'],complete=bool(n and n==len(pairs) and not rec['broken']),
                extra=rec['first'][-1],clear=c if n else None)


def headings(rows):
    index=defaultdict(list)
    for r in rows:
        if r['reg']!='Dn':
            continue
        for i,line,x,w,f,first,*_ in r['words']:
            if not first or f:
                continue
            entries=[a for a in r['animals'] if a[0]==i]
            if len(entries)!=1:
                continue
            val=entries[0][4]
            index[w].append([r['head'],line,val,entries[0][5]])
    return dict(sorted(index.items()))


def result(rows):
    data=headings(rows)
    support=defaultdict(list)
    slots=defaultdict(Counter)
    for rec in rows:
        if rec['reg'] not in CENSUS+DMG:
            continue
        before,after=left_right(rec)
        if before:
            slots[before[2]]['left']+=1
        if after:
            w=after[2]
            slots[w]['right']+=1
            support[w].append(summary(rec))
    by_name={}
    for w,records in data.items():
        assert len(records)==1
        h,line,n,reasons=records[0]
        tiers={}
        for rule in ('all','exclude_upper'):
            accepted=[r for r in support[w] if rule=='all' or not r['extra']]
            some=[r['clear'] for r in accepted if r['clear'] is not None]
            closed=[r['clear'] for r in accepted if r['complete']]
            low=[sum(col) for col in zip(*some)] if some else None
            clean=[sum(col) for col in zip(*closed)] if closed else None
            distance=None if reasons or not low else [n-c for c in low]
            tiers[rule]=dict(objects=len(accepted),with_counts=len(some),intact=len(closed),
                             subtotal=low,whole_objects=clean,difference=distance)
        by_name[w]=dict(summary=records[0],left=slots[w]['left'],right=slots[w]['right'],
                        records=support[w],**tiers)
    return dict(attribution=CREDIT,names=by_name)


if __name__=='__main__':
    rows=json.loads((BASE/'occurrences.json').read_bytes())['records']
    print(json.dumps(result(rows),ensure_ascii=False,separators=(',',':')))
