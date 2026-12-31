"""Exact finite-domain sign matching on chosen ancient name candidates.
No phonetic anchors enter the search. Run with Python 3.11+ from any directory.
"""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations, product
import csv, json, re
ROOT=Path(__file__).resolve().parent
def read(name):
    with (ROOT.parent/(name+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))
allrows=read('shapes')
name=lambda s:tuple(s.split('-'))
label='-'.join
syll={r['glyph']:r['label'] for r in read('ab')}
glyph={s:g for g,s in syll.items()}
convert=lambda t:''.join(glyph[s] for s in t)
fmt=lambda g:'-'.join(syll.get(v,v) for v in g)
base=lambda k:re.sub(r'(?<=\d)[a-z]$','',k)
chosen=tuple(map(name,'PA-I-TO SE-TO-I-JA DA-I-PI-TA I-TA-JA SU-KI-RI-TA KI-DA-RO'.split()))
pa,se,da,it,su,ki=chosen
B=sorted(name(r['name']) for r in read('knossos'))
def build(R):
    d=defaultdict(set)
    for r in R:d[r['glyphs']].add(base(r['id']))
    return d
A=build(allrows)
def equalities(t):
    seen={}
    return tuple(seen.setdefault(i,len(seen)) for i in t)
class Model:
    def __init__(self,domain):
        self.domain=domain
        self.ix=defaultdict(list)
        for g in sorted(domain):
            if 3<=len(g)<=4:
                for mask in product((0,1),repeat=len(g)):
                    self.ix[tuple(v if m else None for m,v in zip(mask,g))].append(g)
    def solve(self,targets,init=None,one_hit=False,require_three=False):
        # Choose most constrained remaining word by available matches.
        def visit(left,d,used):
            if not left:
                yield d
                return
            def matches(t):return self.ix[tuple(d.get(i) for i in t)]
            t=min(left,key=lambda w:len(matches(w)))
            for g in matches(t):
                if equalities(t)!=equalities(g): continue
                if any(s not in d and i in used for s,i in zip(t,g)):continue
                if require_three and t in [da,it,ki] and g not in tablets:continue
                yield from visit([w for w in left if w!=t],d|dict(zip(t,g)),used|set(g))
        iters=visit(targets,init or {},set((init or {}).values()))
        if one_hit:return next(iters,None)
        return list(iters)
def forced(solutions):
    if not solutions:return {}
    return {s:solutions[0][s] for s in sorted(solutions[0]) if all(d[s]==solutions[0][s] for d in solutions)}
def show(d):return {s:syll.get(g,g) for s,g in sorted(d.items())}
def mapped(d,t):return ''.join(d[s] for s in t)
def summary(sols):
    f=forced(sols)
    return {'models':len(sols),'forced':show(f),'chart_disagreements':dict(sorted(Counter(sum(syll.get(g)!=s for s,g in d.items()) for d in sols).items()))}
def where(domain,t):return sorted(domain.get(convert(t),set()))
tablets={r['glyphs'] for r in allrows if r['object']=='Tablet'}
