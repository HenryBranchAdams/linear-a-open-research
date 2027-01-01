"""Labels, amounts and adjacent posting controls. No phonetic identifications."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import combinations,product
from pathlib import Path
import json
import runpy
import unicodedata
import re
from panels import whole as halving

HERE=Path(__file__).resolve().parent
ITER=HERE.parents[2]
m=runpy.run_path(str(ITER/'049/reader/read.py'))
SIG=ITER.parent/'base/corpus/sigla_sequences_2026-09-07.json'
def admissible(k):
    return not k.startswith(('KH105','KH79','KH89'))
D={k:v for k,v in m['d'].items() if admissible(k)}
def obj(k):
    if k[:-1]+'a' in D and k[-1] in 'abcd':return k[:-1]
    if k.startswith('GO2'):return 'GO2'
    if k.startswith('HTW231'):return 'HTW231'
    return k
G='𐝫'
NA='𐘅'
NI='𐘝'
PA3='𐘰'
DA='𐘀'
P=PA3+NI
L='𐘀𐘭𐘀'
J='𐝆'
KA='𐘾𐘂'
KRO='𐙂𐘁'
VIR='𐙇'
A574='𐛭'
GRA='𐙉'
OPS={KRO,'𐘸𐘁','𐘊𐘄𐙂𐘁'}
EXPOSED={'HT85','HT93','HT102','HT6'}
HEAD={'HT85','HT93','HT102','HT10','HT119','HT122'}
FAMILIES=set(D['HT85a']['words'][7:28:3])
assert len(FAMILIES)==7 and {P,L}<=FAMILIES
SIGN=m['sign']
INTEGER=m['whole']
FRAC=m['frac']
GRAINS={GRA,A574}|{chr(x) for x in range(0x106ec,0x106fa)}
GRAINS|={chr(x) for x in range(0x106a0,0x10740) if unicodedata.name(chr(x),"") in ("LINEAR A SIGN A517","LINEAR A SIGN A555")}
def read_amount(w,idx):
    if idx>=len(w):return
    r=w[idx]
    a=r.strip(G)
    if not INTEGER(a) and not FRAC(a):return
    n=m['num'](a) if INTEGER(a) else 0
    tail='' if INTEGER(a) else a
    cut=G in r
    idx+=1
    while idx<len(w) and FRAC(w[idx]):
        tail+=w[idx].strip(G)
        cut|=G in w[idx]
        idx+=1
    return dict(n=n,tail=tail,end=idx,cut_value=cut)


def sequence(k):
    rec=D[k]
    words=rec['words']
    seq=[i for i,v in enumerate(words) if not m['sep'](v)]
    w=[words[i] for i in seq]
    for j,i in enumerate(seq):
        raw=w[j]
        u=raw.strip(G)
        if not SIGN(u): continue
        alias=rec['transliteratedWords'][i] if len(rec['transliteratedWords'])==len(words) else None
        pos=j+1
        chain=[]
        while pos<len(seq) and SIGN(w[pos]):
            chain.append(w[pos])
            pos+=1
        v=read_amount(w,pos)
        slot=('direct' if not chain else 'item' if len(chain)==1 and len(chain[0])==1 else 'chain')
        row=dict(face=k,object=obj(k),site=m['fields'][k][0],hand=m['fields'][k][1],
               support=rec['support'],offset=i,start=j,word=u,name=alias,cut=raw!=u,
               final=bool(v and v['end']==len(w)),next=w[j+1] if j+1<len(w) else None,
               after_dot=bool(i and words[i-1]=='𐄁'),before_dot=words[i+1:i+2]==['𐄁'],
               chain=chain,state=slot if v and not v['cut_value'] else 'unknown',
               grain=any(x in GRAINS or A574 in x or GRA in x for x in chain))
        if v: row.update(v)
        yield row


def proper(r):
    return not r['cut'] and r['state']!='unknown' and len(r['word'])>=2 and r['word'] not in OPS


def marks(r):
    return (r['state']=='direct',r['state']=='direct' and not r['tail'],
            bool(r['tail']),r['state']=='direct' and bool(r['tail']),r['grain'])


def counts(rows):
    vals=[marks(r) for r in rows]
    return [len(vals)]+[sum(v[i] for v in vals) for i in range(5)]


def comparison(rows):
    result={}
    for label,keep in [('all',lambda r:True),('disjoint',lambda r:r['object'] not in EXPOSED),
                       ('HT',lambda r:r['face'].startswith('HT')),
                       ('HT_disjoint',lambda r:r['face'].startswith('HT') and r['object'] not in EXPOSED)]:
        pool=[r for r in rows if proper(r) and keep(r)]
        scores={}
        for char in [NA,NI]:
            key=[r for r in pool if r['word'].endswith(char)]
            others=[r for r in pool if not r['word'].endswith(char)]
            faces={r['face'] for r in key}
            strata={(r['face'],len(r['word'])) for r in key}
            peers=[r for r in others if r['face'] in faces]
            same=[r for r in peers if (r['face'],len(r['word'])) in strata]
            scores[char]=dict(main=counts(key),all=counts(others),same_face=counts(peers),
                   same_length=counts(same),types=len({r['word'] for r in key}),
                   carriers=len({r['object'] for r in key}))
        result[label]=scores
    return result


def short(row):
    return [row['face'],row['offset'],row['name'],row['state'],row.get('n'),row.get('tail')]


def extensions(rows,shortest=2,damage=False):
    words=defaultdict(list)
    for r in rows:
        if damage or not r['cut']:words[r['word']].append(r)
    pairs=[]
    for word in sorted(words):
        if len(word)<=shortest or word[:-1] not in words:continue
        for u,v in product(words[word[:-1]],words[word]):
            if u['object']==v['object']:continue
            pairs.append([word[-1],short(u),short(v)])
    return pairs

def neighbors(rows):
    # Adjacent complete named postings after erasing delimiters only.
    by={(r['face'],r['start']):r for r in rows}
    obs=[]
    for a in rows:
        if not proper(a) or a['state']!='direct' or a['tail']:continue
        b=by.get((a['face'],a['end']))
        if not b or not proper(b) or b['state']!='direct':continue
        even=a['n']==2*b['n'] and not b['tail']
        tail=a['n']==2*b['n']+1 and bool(b['tail'])
        obs.append(dict(face=a['face'],first=short(a),second=short(b),terminal=b['word'][-1],
                   even=even,possible=tail or even,nominal=even or tail and b['tail']==J,final=b['final']))
    scores={}
    for tag,group in [('all',obs),('disjoint',[r for r in obs if obj(r['face']) not in EXPOSED]),
                  ('HT',[r for r in obs if r['face'].startswith('HT')]),
                  ('last',[r for r in obs if r['final']]),
                  ('NA',[r for r in obs if r['terminal']==NA]),
                  ('NA_disjoint',[r for r in obs if r['terminal']==NA and obj(r['face']) not in EXPOSED]),
                  ('KA-PA',[r for r in obs if KA in D[r['face']]['words'] or
                       r['face'].endswith('b') and KA in D.get(r['face'][:-1]+'a',{}).get('words',[])])]:
        scores[tag]=[len(group),sum(r['even'] for r in group),sum(r['nominal'] for r in group),
                          sum(r['possible'] for r in group)]
    return dict(n=scores,rows=[r for r in obs if r['possible'] or r['terminal']==NA])


def sigla():
    signs=defaultdict(list)
    for d in json.loads(SIG.read_text())['documents']:
        k=d['document_face'].replace(' ','')
        if not admissible(k):continue
        for z in d['sequences']:
            u=tuple(z['signs'])
            if not u:continue
            cut=any(x in z['form'] for x in '[]?') or any(s!='sure-reading' for s in z['reading_classes'])
            signs[u].append([k,z['form'],cut])
    pairs=[]
    focus=[]
    for u,x in signs.items():
        if u[:2]==('*56','NI') or u[:3]==('DA','RI','DA'):focus+=x
        if u[-1]!='NA' or len(u)<3:continue
        for a,b in product(signs.get(u[:-1],[]),x):
            if obj(a[0])!=obj(b[0]):
                pairs.append([a,b])
    return dict(NA=pairs,focus=focus)


def repeats(rows):
    # Match register pairs by the same rule as C062 for intact
    # quantified labels. Do they include a longer/shorter NA pair?
    by=defaultdict(set)
    for r in rows:
        if not proper(r) or len(r['chain'])>1:continue
        by[r['face']].add(r['word'])
    paired=[]
    for a,b in combinations(sorted(by),2):
        if obj(a)==obj(b) or m['fields'][a][0]!=m['fields'][b][0]:continue
        names=by[a]&by[b]
        if len(names)<2:continue
        expanded=[u for u in by[a]|by[b] if u.endswith(NA) and
                  ((u[:-1] in by[a] and u in by[b]) or (u[:-1] in by[b] and u in by[a]))]
        paired.append([a,b,sorted(names),sorted(expanded)])
    return paired


def run():
    allrows=[r for k in D for r in sequence(k)]
    tablets=[r for r in allrows if r['support']=='Tablet']
    base=extensions(tablets)
    selected={}
    for k,v in [('tablet',tablets),('all',allrows)]:
        for cut in (False,True):
            for size in (2,1):
                pairs=extensions(v,size,cut)
                selected[f'{k}_{size}_{int(cut)}']=(
                    [p for p in pairs if p[0]==NA] if size==2 else
                    Counter((p[1][2] or "?")+" > "+(p[2][2] or "?") for p in pairs if p[0]==NA))
    keep=[r for r in allrows if (r['word'].endswith((NI,NA)) and len(r['word'])>=2)
              or r['word'] in (DA,NI,PA3,KA) or any(f in r['word'] for f in (P,L))]
    families=[short(r) for r in allrows if any(r['word'].startswith(w) for w in FAMILIES)]
    raw_ni=[r for r in tablets if r['word']==NI and not r['cut'] and r['state']!='unknown']
    return dict(comparisons=comparison(tablets),pairs=base,terminal_AB06=selected,
         side_by_side=neighbors(tablets),shared=repeats(tablets),
         sigla=sigla(),families=families,NI=counts(raw_ni),rows=keep)


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
