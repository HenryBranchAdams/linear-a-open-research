"""Independent forward intersection by brute-force tuple equality.
Does not open ab.tsv, use label values, or import the main solver.
"""
from pathlib import Path
import csv,collections
ROOT=Path(__file__).resolve().parent
with (ROOT.parent/'shapes.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
ids={g:q for r in rows for g,q in zip(r['glyphs'],r['signs'].split())}
# a=PA b=I c=TO d=SE e=JA f=DA g=PI h=TA i=SU j=KI k=RI l=RO
patterns=['abc','dcbe','fbgh','bhe','ijkh','jfl']
words=sorted(set(r['glyphs'] for r in rows if len(r['glyphs']) in (3,4)))
partial={''}
for pat in patterns:
    result=set()
    for key in sorted(partial):
        for raw in words:
            if len(raw)!=len(pat):continue
            expr=collections.defaultdict(set)
            for var,sign in zip('abcdefghijkl',key):expr[var].add(sign)
            for var,sign in zip(pat,raw):expr[var].add(sign)
            if any(len(v)>1 for v in expr.values()):continue
            key2=''.join(next(iter(expr[k])) for k in sorted(expr))
            if len(set(key2))==len(key2):result.add(key2)
    partial=result
    print('joined',pat,'surviving assignments',len(partial))
for key in sorted(partial):print(' '.join(ids[g] for g in key))
assert len(partial)==2 and sum(len(set(g))==1 for g in zip(*partial))==8
