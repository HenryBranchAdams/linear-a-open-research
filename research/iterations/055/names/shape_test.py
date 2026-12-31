"""One-sign constrained retrospective test. No A phonetic labels used for the search."""
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import csv

def read(name):
    with Path(__file__).with_name(name+'.tsv').open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def partition(x):
    seen={}
    return tuple(seen.setdefault(a,len(seen)) for a in x)
def anchor(x,y,i,j):
    return [p for p in range(len(x)) if p!=i and p!=i+1][0]
def docbase(k):
    return k.rstrip('ab')
def twice(docs):
    return len(set(map(docbase,docs)))>1
A=defaultdict(list)
data=read('shapes')
for r in data:A[r['glyphs']].append(r['id'])
B=sorted(tuple(r['name'].split('-')) for r in read('knossos'))
labels={r['glyph']:r['label'] for r in read('ab')}
ids={r['glyph']:r['id'] for r in read('ab')}
print('A broad index',len(data), 'tokens', len(A), 'types')
pairs=[]
for x,y in combinations(B,2):
    for i in range(len(x)-1):
        for j in range(len(y)-1):
            if x[i:i+2]==y[j:j+2][::-1]:
                pairs.append((x,y,i,j))
def show(s): return '-'.join(ids.get(q,q) for q in s)
def cast(s):return '-'.join(labels.get(q,q) for q in s)
for x,y,i,j in pairs:
    # Pattern includes repeated and non-repeated sign constraints.
    outline=partition(x+y)
    choices=[(a,b) for a in sorted(A) if len(a)==len(x) for b in sorted(A) if len(b)==len(y) and partition(a+b)==outline]
    p=anchor(x,y,i,j)
    first=[(a,b) for a,b in choices if labels.get(a[p])==x[p]]
    both=[(a,b) for a,b in first if twice(A[a])]
    print('B','-'.join(x),'-'.join(y),'anchor',x[p], 'shape candidates',len(choices),'repeat first',sum(twice(A[a]) for a,b in choices),'anchor alone',len(first),'repeat+anchor',len(both))
    for a,b in first:print(show(a),','.join(A[a]),show(b),','.join(A[b]))
    for a,b in both:print('cross-check',cast(a),cast(b))
    if x==('PA','I','TO'):
        with Path(__file__).with_name('crossings.tsv').open('w') as f:
            out=csv.writer(f,delimiter='\t')
            out.writerow(['triple','triple_ids','quad','quad_ids','triple_repeated','AB003_start'])
            for a,b in choices:out.writerow([show(a),','.join(A[a]),show(b),','.join(A[b]),int(twice(A[a])),int(labels.get(a[0])=='PA')])
        for idx,k in enumerate(x+y):
            candidates=[(a,b) for a,b in choices if labels.get((a+b)[idx])==k]
            print('single anchor',k,len(candidates),'plus repeated triple',sum(twice(A[a]) for a,b in candidates))
        for a,b in choices:
            if twice(A[a]):print('repeat-only',show(a),A[a],show(b),A[b])
print('Records to check')
for r in data:
    if r['id'] in ('HT120','HT97a','PRZa1','PHWa32','HTZb158b'):print(r['id'],r['hand'],r['signs'])
