"""Exhaustive controls across the B target family, both orientations."""
from itertools import permutations
from collections import defaultdict, Counter
import csv,re
from pathlib import Path

def read(name):
    with Path(__file__).with_name(name+'.tsv').open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def partition(x):
    seen={}
    return tuple(seen.setdefault(a,len(seen)) for a in x)
def base(x):
    return re.sub(r'(?<=\d)[a-z]$','',x)
def render(x):
    return '-'.join(labels.get(i,i) for i in x)
def verified(x,y,a,b):
    return all(labels.get(i)==j for i,j in zip(a+b,x+y))
A=defaultdict(set)
for r in read('shapes'):A[r['glyphs']].add(base(r['id']))
B=sorted(tuple(r['name'].split('-')) for r in read('knossos'))
labels={r['glyph']:r['label'] for r in read('ab')}
seen=defaultdict(list)
for a,b in permutations(A,2):
    if len(A[a])>=2 and len(A[a]|A[b])>=3:
        seen[len(a),len(b),partition(a+b)].append((a,b))
pairs=[]
for x,y in permutations(B,2):
    p=next((i for i,s in enumerate(x) if s not in y),None)
    shared=set(x)&set(y)
    if len(shared)<2:continue
    same=any((x[i],x[i+1]) in zip(y,y[1:]) for i in range(len(x)-1))
    rev=any((x[i+1],x[i]) in zip(y,y[1:]) for i in range(len(x)-1))
    options=seen[len(x),len(y),partition(x+y)]
    good=[(a,b) for a,b in options if p is not None and labels.get(a[p])==x[p]]
    yes=[(a,b) for a,b in good if verified(x,y,a,b)]
    pairs.append(dict(B1='-'.join(x),B2='-'.join(y),lengths=f'{len(x)}x{len(y)}',shared=len(shared),adjacent='same' if same else 'reversed' if rev else 'separated',anchor=x[p] if p is not None else '',repeat_pairs=len(options),anchored_pairs=len(good),verified=len(yes),proposed=' | '.join(render(a)+' '+render(b) for a,b in good)))
with Path(__file__).with_name('all_pairs.tsv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(pairs[0]),delimiter='\t')
    w.writeheader()
    w.writerows(pairs)
print('all',len(pairs),'ordered pairs sharing >=2 distinct signs, without anchor',sum(not p['anchor'] for p in pairs))
for key in ['all','same','reversed','separated','3x4']:
    keep=[p for p in pairs if p['anchor'] and key in ('all',p['lengths'],p['adjacent'])]
    print('class',key,'eligible',len(keep),'unique',sum(p['anchored_pairs']==1 for p in keep),'verify',sum(p['verified'] for p in keep))
for p in pairs:
    if p['anchored_pairs']==1: print('unique',p['B1'],p['B2'],p['anchor'],p['proposed'],p['verified'])
