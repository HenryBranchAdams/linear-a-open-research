"""Exact prefix and insertion audit on the C047/C049 derivative."""
import json
import runpy
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations

HERE = Path(__file__).resolve().parent
m = runpy.run_path(str(HERE.parents[1]/'049/reader/read.py'))
D = {k:v for k,v in m['d'].items() if k!='KH105'}
A,DU = '𐘇','𐘬'
ADU = A+DU
GAP = '𐝫'


def collect():
    entries = defaultdict(list)
    for k,v in D.items():
        seq = [(i,x,t) for i,(x,t) in enumerate(zip(v['words'],v['transliteratedWords']))
               if not m['sep'](x)]
        for p,(i,x,t) in enumerate(seq):
            y = x.strip(GAP)
            if not m['sign'](y) or len(y)<2:
                continue
            num = None
            broken = False
            if p+1<len(seq):
                n = seq[p+1][1].strip(GAP)
                if m['whole'](n) or m['frac'](n):
                    num = n
                    broken = GAP in seq[p+1][1]
                    q = p+2
                    while q<len(seq) and m['frac'](seq[q][1]):
                        broken |= GAP in seq[q][1]
                        num += seq[q][1].strip(GAP)
                        q += 1
            entries[y].append(dict(face=k,support=v['support'],site=m['fields'][k][0],word=x,
                                   label=t,index=i,group_cut=x!=y,numeric=num,amount_cut=broken))
    return entries


def all_pairs(keys):
    for x in sorted(keys):
        if len(x)>=3:
            if x[1:] in keys: yield ('prefix',x[0],x[1:],x)
            if x[0]+x[2:] in keys and len(x)>=4: yield ('insert',x[:2],x[0]+x[2:],x)
            if len(x)>=4 and x[2:] in keys: yield ('double',x[:2],x[2:],x)


def comparisons():
    entries = collect()
    targets = {x for x in entries if ADU in x}
    targets |= {s for x in targets for s in (x[2:],x[0]+x[2:]) if x.startswith(ADU) and len(s)>=2}
    # Compare all types, even when the shorter form is not a standalone word.
    exact = {x:[r for r in v if not r['group_cut']] for x,v in entries.items()
             if any(not r['group_cut'] for r in v)}
    audit = {x:entries.get(x,[]) for x in sorted(targets)}
    def relations(pool):
        out = []
        for kind,mark,short,long in all_pairs(pool):
            a,b = pool[short],pool[long]
            out.append(dict(test=kind,mark=mark,short=short,long=long,
                            short_name=a[0]['label'],long_name=b[0]['label'],
                            same_site=sorted({u['site'] for u in a}&{u['site'] for u in b}),
                            same_face=sorted({u['face'] for u in a}&{u['face'] for u in b}),
                            short_ids=[u['face'] for u in a],long_ids=[u['face'] for u in b]))
        return out
    forms = relations(exact)
    supplemental = [r for r in relations(entries) if r['long'] not in exact or r['short'] not in exact]
    labels = defaultdict(lambda:defaultdict(list))
    for x,rows in exact.items():
        for r in rows:
            if r['numeric'] and not r['amount_cut'] and r['support']=='Tablet' and r['label'] not in (
                    'KU-RO','PO-TO-KU-RO','KI-RO'):
                labels[r['face']][x].append(r)
    numbered = []
    for k,v in sorted(labels.items()):
        if len(v)<4:
            continue
        matches = []
        for short,long in combinations(sorted(v,key=lambda x:(len(x),x)),2):
            if len(long)!=len(short)+1:
                continue
            locations = [p for p in range(len(long)) if long[:p]+long[p+1:]==short]
            if not locations:
                continue
            for a in v[short]:
                for b in v[long]:
                    matches.append(dict(short=a,long=b,locations=locations,equal=a['numeric']==b['numeric']))
        numbered.append(dict(face=k,count=len(v),matches=matches))
    nested = []
    for r in numbered:
        for first in r['matches']:
            if 0 not in first['locations']: continue
            for second in r['matches']:
                if 1 not in second['locations'] or len(second['long']['word'])<4: continue
                if first['long']['word'][0]!=second['long']['word'][0]: continue
                if first['long']['word']==second['long']['word']: continue
                nested.append([r['face'],first['long']['word'],second['long']['word']])
    return dict(qualified=audit,inventory=len(entries),intact=len(exact),pairs=forms,
                broken_only=supplemental,numbered=numbered,nested=nested)


if __name__=='__main__':
    print(json.dumps(comparisons(),separators=(',',':'),ensure_ascii=False))
