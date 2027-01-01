"""Duhoux's onset families with alternating qualifications and Khania audit."""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations
import json
from openings import T, m, carrier
from switch import collect, ADU, GAP, D

HERE=Path(__file__).resolve().parent
SIGLA=HERE.parents[2]/'base/corpus/sigla_sequences_2026-09-07.json'
REZA='𐘙𐘍'
DU='𐘬'
SE='𐘈'
A='𐘇'


def pairs(k):
    w=T[k]['words']
    seq=[i for i,x in enumerate(w) if not m['sep'](x)]
    for a,i in enumerate(seq):
        p=a
        items=[]
        for _ in range(2):
            if p+1>=len(seq): break
            j,h=seq[p:p+2]
            y=w[j].strip(GAP)
            q=w[h].strip(GAP)
            if not m['sign'](y) or not (m['whole'](q) or m['frac'](q)): break
            p+=2
            broken=GAP in w[j]+w[h]
            while p<len(seq) and m['frac'](w[seq[p]]):
                broken |= GAP in w[seq[p]]
                q += w[seq[p]].strip(GAP)
                p+=1
            items.append([j,y,q,broken])
        if len(items)==2:
            yield dict(face=k,index=i,hand=m['fields'][k][1],items=items,
                       caption=T[k]['transliteratedWords'][i],cut=any(s[3] for s in items))


def form_lists():
    words=collect()
    cases={x:rows for x,rows in words.items() if REZA in x}
    # Lift the separate interrupted opening even though the derivative split it.
    starts={k:[T[k]['words'][j] for j in range(3)] for k in ('KH4','KH11','KH23')}
    sig={x['document_face']:[r['form'] for r in x['sequences'] if any(seq in ('RE-ZA','A-DU')
                for seq in ('-'.join(r['signs'][j:j+2]) for j in range(len(r['signs'])-1)))] for x in json.loads(SIGLA.read_text())['documents']
         if x['document_face'].replace(' ','')!='KH105'}
    sig={k:v for k,v in sig.items() if v}
    ext=[]
    for x in sorted(words):
        if x+SE in words:
            ext.append(dict(x=x,short=words[x],long=words[x+SE]))
    wordtypes={x for x,v in words.items() if any(not r['group_cut'] for r in v)}
    # Duhoux section 8. C047 Unicode sequences without printed qualification only.
    suffixes={}
    prefixes={}
    for w in sorted(wordtypes):
        if len(w)<5: continue
        if w[1:] in wordtypes: prefixes[w]=w[1:]
        if w[:-1] in wordtypes: suffixes[w]=w[:-1]
    clips=[]
    for x in sorted(wordtypes):
        if len(x)==4 and x[0]==A and x[1:]+SE in wordtypes:
            clips.append([x,x[1:]+SE])
    return dict(terms=cases,alternatives=starts,sigla=sig,SE=ext,
                left=prefixes,right=suffixes,paired_A_SE=clips)


def run():
    kh={k for k in T if k.startswith('KH')}
    rows=[u for k in T if k in kh for u in pairs(k)]
    repeated={}
    for kind in ('exact','same_signs','same_counts','singletons'):
        groups=defaultdict(list)
        for r in rows:
            if kind=='singletons' and any(len(y)!=1 for i,y,q,cut in r['items']):continue
            h=tuple((y if kind!='same_counts' else '',q if kind!='same_signs' else '')
                    for i,y,q,cut in r['items'])
            groups[h].append([r['face'],r['index'],r['cut']])
        repeated[kind]=[[list(h),v] for h,v in groups.items() if len({carrier(a[0]) for a in v})>1]
    return dict(n_kh=len(kh),rows=rows,repeated=repeated,**form_lists())


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
