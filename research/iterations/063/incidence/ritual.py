"""Exact tablet strings in longer groups. Preserve incomplete edges."""
from collections import Counter,defaultdict
import csv
import json

from aline import C,HERE,ROOT,signs,label

I='𐘚'
TE='𐘃'
NATE='𐘅'+TE
GAP=C['GAP']
CORE='𐙂𐘰𐘅𐘹'


def candidates():
    vocab=defaultdict(set)
    with (ROOT/'055/names/shapes.tsv').open(encoding='utf8') as file:
        for r in csv.DictReader(file,delimiter='\t'):
            if r['object']=='Tablet':
                vocab[r['glyphs']].add(C['carrier'](r['id']))
    return vocab


def words(data):
    for key,record in data.items():
        for tok in record['tokens']:
            g=tok[1]
            clean=label(tok)
            if not clean:
                g=g.strip(GAP)
                if not g or not all(0x10600<=ord(c)<0x10740 for c in g):
                    continue
            if len(g)>=3:
                yield record['genre']=='Tablet',clean,key,tok[0],g,tok[1]


def scan(data):
    vocab=candidates()
    hits=[]
    nate=[]
    slots=Counter()
    inputs=Counter()
    for tablet,clean,key,n,g,raw in words(data):
        role=('tablet' if tablet else 'non_tablet')+('_clean' if clean else '_edge')
        obj=C['carrier'](key)
        inputs[role]+=1
        if not tablet and g.endswith(NATE):
            nate.append([key,n,raw,clean])
        for i in range(len(g)-2):
            for j in range(i+3,len(g)+1):
                if i==0 and j==len(g):
                    continue
                match=g[i:j]
                where=('internal' if i and j<len(g) else 'end' if i else 'start')
                slots[role,where,len(match)>=4]+=1
                if match not in vocab or not vocab[match]-{obj}:
                    continue
                a,b=g[:i],g[j:]
                hits.append(dict(corpus=role,where=where,core=signs(match),size=len(match),
                                 tablets=sorted(vocab[match]-{obj}),face=key,position=n,
                                 token=raw,prefix=a,suffix=b))
    by_source={}
    for role in sorted(inputs):
        part=[r for r in hits if r['corpus']==role]
        stats={}
        for minimum in [3,4]:
            tab={}
            for location in ['start','internal','end']:
                eligible=sum(c for (s,k,longer),c in slots.items()
                             if s==role and k==location and (minimum==3 or longer))
                chosen=[r for r in part if r['size']>=minimum and r['where']==location]
                tab[location]=dict(slots=eligible,hits=len(chosen),
                      carriers=len({C['carrier'](r['face']) for r in chosen}),
                      cores=len({r['core'] for r in chosen}))
            stats[str(minimum)]=tab
        by_source[role]=dict(tokens=inputs[role],summary=stats)
    def select(pred):
        return [[r['face'],r['position'],r['prefix'],r['core'],r['suffix']]
                for r in hits if not r['corpus'].startswith('tablet') and pred(r['prefix'],r['suffix'])]
    tests={'i_and_nate':select(lambda a,b:a==I and b==NATE),
           'i_and_te':select(lambda a,b:a==I and b==TE),
           'prefix_i':select(lambda a,b:a==I),
           'suffix_te':select(lambda a,b:b==TE),
           'suffix_nate':select(lambda a,b:b==NATE),
           'length_1_and_2':select(lambda a,b:len(a)==1 and len(b)==2)}
    AP=next(g for t,c,k,n,g,r in words(data) if k=='APZa2' and n==4)
    assert AP==I+CORE+NATE
    # Analyze the internal four signs with the optional trace suppressed.
    variants={}
    for prefix in [I,'','𐘇']:
        g=prefix+CORE+NATE
        variants[signs(prefix) or 'absent']={
          'incomplete_edges':True,'supports_exact_template':g==I+CORE+NATE,
          'longer_if_te_alone':sorted(vocab.get(CORE+'𐘅',set())),
          'other_cores':sorted([signs(m) for m in vocab if m in g and m!=CORE])}
    return dict(tablet_types=len(vocab),summary=by_source,non_tablet_NATE=nate,tests=tests,
                AP_edges=variants,hits=hits)


if __name__=='__main__':
    print(json.dumps(scan(C['reader']()),ensure_ascii=False,indent=1))
