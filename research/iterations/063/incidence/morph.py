"""Retrospective four-word correspondence test under a fixed conventional chart."""
from collections import defaultdict
from itertools import product
import csv
import json
import re

from incidence import profiles,CREDIT
from evidence import GROUPS
from aline import ROOT,HERE,C
VOWELS='aeiou'
FOCAL=('u','a','u','o','a')
GLYPH={'₂':'2','₃':'3'}


def chart():
    with (ROOT/'055/names/ab.tsv').open(encoding='utf8') as file:
        return {r['glyph']:r['label'].lower().translate(str.maketrans(GLYPH))
                for r in csv.DictReader(file,delimiter='\t')}


def inventory(tablets):
    out=defaultdict(set)
    vocab=chart()
    skipped=[]
    with (ROOT/'055/names/shapes.tsv').open(encoding='utf8') as file:
        for r in csv.DictReader(file,delimiter='\t'):
            if tablets and r['object']!='Tablet':
                continue
            if not all(c in vocab for c in r['glyphs']):
                skipped.append(r['signs'])
                continue
            w=tuple(vocab[c] for c in r['glyphs'])
            out[w].add(C['carrier'](r['id']))
    return out,dict(excluded_tokens=len(skipped),excluded_types=len(set(skipped)))


def pairs(index):
    short=[w for w in index if len(w)==3]
    long=[w for w in index if len(w)==4]
    return sorted((a,b) for a,b in product(short,long) if a[:2]==b[:2]
                  and len(index[a]|index[b])>1)


def ok(x):
    return re.fullmatch('[a-z]*[aeiou]',x) is not None


def paired(x,y):
    (p,q,cu),(_,_,ca,du)=x
    (r,s,co),(_,_,cb,do)=y
    if q!=s or ca!=cb or not all(map(ok,(p,r,cu,ca,du,co,do))):
        return None
    if (p[:-1]!=r[:-1] or cu[:-1]!=ca[:-1] or co[:-1]!=cu[:-1]
            or du[:-1]!=do[:-1] or cu[-1]!=du[-1] or co[-1]!=do[-1]):
        return None
    return p[-1],r[-1],cu[-1],co[-1],ca[-1]


def apply(w,initial='u',start='a',last='u',end='o'):
    if not (ok(w[0]) and ok(w[-1]) and w[0][-1]==initial and w[-1][-1]==last):
        return None
    return (w[0][:-1]+start,)+w[1:-1]+(w[-1][:-1]+end,)


def spell(w):
    return '-'.join(w)


def singles(a,b):
    out={}
    for length in (3,4):
        eligible=[]
        hits=[]
        for w in sorted(a):
            if len(w)!=length:
                continue
            t=apply(w)
            if not t:
                continue
            eligible.append([spell(w),spell(t)])
            if t in b:
                hits.append([spell(w),spell(t),sorted(a[w]),sorted(b[t])])
        out[str(length)]=dict(eligible=eligible,matched=hits)
    return out


def score(a,b):
    pa,pb=pairs(a),pairs(b)
    patterns=defaultdict(list)
    any_tail=[]
    for x,y in product(pa,pb):
        v=paired(x,y)
        if v:
            patterns[v].append([spell(w) for w in x+y])
            pre,post,last,end,_=v
            assert all(apply(w,pre,post,last,end)==t for w,t in zip(x,y))
        p,q=x[0][:2]
        r,s=y[0][:2]
        if q==s and ok(p) and ok(r) and p[:-1]==r[:-1]:
            any_tail.append([spell(w) for w in x+y])
    assert FOCAL in patterns
    # Exhaustive second calculation: align all five independently chosen
    # vowels and test by direct lookup of translated sign sequences.
    old=set(pb)
    found=defaultdict(list)
    for x in pa:
        (p,q,cu),(_,_,ca,du)=x
        if (not all(map(ok,(p,cu,ca,du))) or cu[:-1]!=ca[:-1] or cu[-1]!=du[-1]):
            continue
        for r,o in product(VOWELS,repeat=2):
            v=(p[-1],r,cu[-1],o,ca[-1])
            y=tuple(apply(w,*v[:4]) for w in x)
            if y in old:
                found[v].append([spell(w) for w in x+y])
    assert {k:sorted(v) for k,v in found.items()}=={k:sorted(v) for k,v in patterns.items()}
    def cohort(vocabulary,part):
        return {spell(w):sorted(vocabulary[w]) for w in sorted(vocabulary) if w[:2]==(part,'*56')}
    def meta(words,ps):
        return dict(types=len(words),triples=sum(len(w)==3 for w in words),
                    quads=sum(len(w)==4 for w in words),pairs=len(ps),
                    beginnings=len({x[:2] for x,y in ps}))
    return dict(linear_a=meta(a,pa),linear_b=meta(b,pb),pair_products=len(pa)*len(pb),
                same_second_and_initial_consonant=any_tail,
                initial_u_to_a=[r for r in any_tail if r[0].split('-')[0].endswith('u') and
                                r[2].split('-')[0].endswith('a')],
                vowel_profiles={' '.join(k):v for k,v in sorted(patterns.items())},
                fixed_interior_trials=len(VOWELS)**4,all_trials=len(VOWELS)**5,
                single_test=singles(a,b),a_prefix=cohort(a,'ku'),b_prefix=cohort(b,'ka'))


def result(rows):
    flocks=profiles(rows,GROUPS)
    b={tuple(w.split('-')):{r[0] for r in hits} for w,hits in flocks.items() if w.count('-')>=2}
    out={'attribution':CREDIT,'roles':{w:flocks[w] for w in ('ka-*56-no','ka-*56-na-to')}}
    for tablets,key in ((True,'tablets'),(False,'all')):
        a,missing=inventory(tablets)
        out[key]={**missing,**score(a,b)}
    return out


if __name__=='__main__':
    rows=json.loads((HERE/'occurrences.json').read_bytes())['records']
    print(json.dumps(result(rows),ensure_ascii=False,indent=1))
