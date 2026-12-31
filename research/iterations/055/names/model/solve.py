"""Execute exact tests. Run from this directory with python3 -B solve.py."""
from core import *
M=Model(A)
S=M.solve(chosen)
print('446-type full system',summary(S))
print('Counts',Counter(len(g) for g in A),'glyphs',len(set(''.join(A))))
for solution in S:
    for t in chosen:
        w=mapped(solution,t)
        print(label(t),fmt(w),sorted(A[w]))
print('Conditional on first pair',summary(M.solve(chosen[2:],{s:glyph[s] for s in pa+se})))
print('Require three candidate personal names to be tablet-attested',summary(M.solve(chosen,require_three=True)))
print('Strict single site excluded filters')
for site in ('HT','ZA','PH','PR','LACH'):
    D=build(r for r in allrows if not r['id'].startswith(site))
    print(site,summary(Model(D).solve(chosen)))
print('Model perturbations')
for case,domain in [('PH reads RA',set(A)-{convert(su)}|{convert(name('SU-KI-RA-TA'))}),
                    ('remove Prassa',set(A)-{convert(se)}),
                    ('remove both damaged HT readings',set(A)-{convert(pa)}),
                    ('remove PH',set(A)-{convert(su)}),
                    ('shared glyph subset only',{g for g in A if all(i in syll for i in g)})]:
    print(case,summary(Model(domain).solve(chosen)))
print('Unfixed mark perturbations')
# Conservative uncertainty: master signs 1..5 other than HT PA-I-TO
# are not restored here. Allow any indexed sign at underdotted slots.
abc=sorted(set(''.join(A)))
for mode in ('HT97a alone','HT120 alone','both'):
    G=set(A)-{convert(pa)}
    if mode in ('HT97a alone','both'):G|={convert(pa[:2])+x for x in abc}
    if mode in ('HT120 alone','both'):G|={convert(pa[:1])+x+y for x in abc for y in abc}
    # A single ambiguous group may be used once. An ordinary string
    # also possible as wildcard has an independent intact occurrence.
    SS=Model(G).solve(chosen)
    def fits_slots(d):
        needs=[mapped(d,t) for t in chosen if mapped(d,t) not in A or mapped(d,t)==convert(pa)]
        if len(needs)<2:return True
        return mode=='both' and len(needs)==2 and any(g.startswith(convert(pa[:2])) for g in needs)
    SS=[d for d in SS if fits_slots(d)]
    print(mode,summary(SS))
print('Held out names and their complete objects. Reopen A only after fitting.')
records=[]
for x in chosen:
    T=[t for t in chosen if t!=x]
    D=build(r for r in allrows if base(r['id']) not in where(A,x))
    ss=Model(D).solve(T)
    f=forced(ss)
    # Project each surviving model onto all A words compatible with the target.
    choices={g for g in A if len(g)==len(x) and equalities(g)==equalities(x) and any(all((s in d and d[s]==v) or (s not in d and v not in d.values()) for s,v in zip(x,g)) for d in ss)}
    print(label(x),where(A,x),summary(ss),'pattern',[syll.get(f.get(s),'?') for s in x],'coherent outputs',len(choices),'contains expected',convert(x) in choices)
    records.append(dict(held=label(x),objects=where(A,x),remaining_types=len(D),fit=summary(ss),outputs=sorted(fmt(g) for g in choices)))
(ROOT/'holdouts.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print('Dropping one B target, without removing the A record')
omitted=[]
for x in chosen:
    T=[t for t in chosen if t!=x]
    ss=M.solve(T)
    omitted+=ss
    print(label(x),summary(ss))
print('forced in union of leave-one-out fits', {s:syll.get(g) for s,g in forced([{x:d[x] for x in set.intersection(*(set(e) for e in omitted))} for d in omitted]).items()})
print('Controls, replacing each individual target by another 3/4-sign B place-name')
def controls(x):
    T=[t for t in chosen if t!=x]
    ss=M.solve(T)
    for y in B:
        if len(y)!=len(x) or y in chosen:continue
        fits=[ex for d in ss for ex in M.solve([y],init=d)]
        yield dict(excluded=label(x),control=label(y),matches=len(fits),distinct_substitute_outputs=len({mapped(d,y) for d in fits}),min_mismatches=min([sum(s!=syll.get(g) for s,g in d.items()) for d in fits],default=''))
ctl=[]
for t in chosen:
    subset=list(controls(t));ctl+=subset
    print(label(t),len(subset),'satisfiable',sum(r['matches']>0 for r in subset),'exactly one',sum(r['matches']==1 for r in subset),'one or two',sum(0<r['matches']<=2 for r in subset))
with (ROOT/'controls.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=ctl[0],delimiter='\t')
    out.writeheader();out.writerows(ctl)
print('Additional exploratory extension')
for extra in ('I-JA-TE','PA-RA-NE','I-JA-TE PA-RA-NE'):
    print(extra,summary(M.solve(chosen+tuple(map(name,extra.split())))))
print('Allow one pair of B signs to share an A sign, preserving distinct targets')
collided=[]
choices=[]
for x,y in combinations(sorted(set(sum(chosen,()))),2):
    ts=tuple(tuple(x if s==y else s for s in t) for t in chosen)
    assert len(set(ts))==6
    ss=M.solve(ts)
    collided.extend(d|{y:d[x]} for d in ss)
    choices.append({'first':x,'second':y,'solutions':len(ss)})
print('single mergers',len(choices),'feasible',sum(e['solutions']>0 for e in choices),'total merged maps',len(collided),'with original forced',show(forced(S+collided)))
with (ROOT/'mergers.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=choices[0],delimiter='\t')
    out.writeheader();out.writerows(choices)
assert len(S)==2 and len(forced(S))==8
assert len(ctl)==126 and sum(bool(r['matches']) for r in ctl)==106
assert len(records)==6 and records[0]['outputs']==['PA-I-TO']
# A single corrupted sign can transcribe to any observed glyph. Match
# intact words first, then ignore just that position for the damaged one.
cases=[]
relaxed=[]
for wi,t in enumerate(chosen):
    fits=M.solve([v for v in chosen if v!=t])
    for pos in range(len(t)):
        kept={}
        for d in fits:
            for g in sorted(A):
                if len(g)!=len(t):continue
                e=d.copy()
                for j,(sign,mark) in enumerate(zip(t,g)):
                    if j==pos:continue
                    if (sign in e and e[sign]!=mark) or (sign not in e and mark in e.values()):break
                    e[sign]=mark
                else:kept[tuple(sorted(e.items()))]=e
        sols=list(kept.values())
        relaxed.extend(sols)
        cases.append(dict(word=label(t),slot=pos+1,hidden=t[pos],projected_models=len(sols),forced=' '.join(show(forced(sols)).keys())))
shared=set.intersection(*(set(e) for e in relaxed))
print('Unknown damaged slot',len(cases),'cases. Forced across allowed single omissions',show(forced([{s:d[s] for s in shared} for d in relaxed])))
with (ROOT/'slots.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=cases[0],delimiter='\t')
    out.writeheader();out.writerows(cases)
print('Focused four-name comparison')
four=chosen[:4]
assert len(M.solve(four))==1
print('original four',summary(M.solve(four)))
fctl=[]
for x in four:
    T=[t for t in four if t!=x]
    ss=M.solve(T)
    print('dropping',label(x),summary(ss))
    for y in B:
        if len(y)!=len(x) or y in four:continue
        fits=[ex for d in ss for ex in M.solve([y],init=d)]
        fctl.append(dict(excluded=label(x),control=label(y),matches=len(fits),min_mismatches=min([sum(s!=syll.get(g) for s,g in d.items()) for d in fits],default='')))
print('replacements in four',len(fctl),'any fit',sum(e['matches']>0 for e in fctl),'unique',sum(e['matches']==1 for e in fctl))
with (ROOT/'four_controls.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=fctl[0],delimiter='\t')
    out.writeheader();out.writerows(fctl)
tri=(se,da,it)
print('three without HT97/HT120',summary(Model(build(r for r in allrows if base(r['id']) not in ['HT97','HT120'])).solve(tri)))
tri_ctl=[]
for x in tri:
    for y in B:
        if len(y)!=len(x) or y in tri:continue
        fits=M.solve([w for w in tri if w!=x]+[y])
        tri_ctl.append(dict(excluded=label(x),control=label(y),matches=len(fits),min_mismatches=min([sum(s!=syll.get(g) for s,g in d.items()) for d in fits],default='')))
print('replacements in three',len(tri_ctl),'any fit',sum(e['matches']>0 for e in tri_ctl),'unique',sum(e['matches']==1 for e in tri_ctl))
with (ROOT/'three_controls.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=tri_ctl[0],delimiter='\t')
    out.writeheader();out.writerows(tri_ctl)
