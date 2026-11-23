#!/usr/bin/env python3
"""Iteration 30: rerun post-selected difference discovery against explicit nulls.

This is a search calibration, NOT confirmatory hypothesis testing. Units,
scope, and ancient sampling probabilities are unknown. Two nulls show how
dependent the accidental-match rate is on exchangeability assumptions.
"""
import hashlib
import importlib.util
import json
import random
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path
from quantitative_events import ROOT, events_for

LEX=re.compile(r'[A-Z]+(?:[₂₃₄]|\d)?(?:-(?:[A-Z]+[₂₃₄]?|\*\d+[A-Za-z]?))+')
NAME_SHAPE=re.compile(r'(?:[A-Z]+[₂₃₄]?|\*\d+[A-Za-z]?)(?:-(?:[A-Z]+[₂₃₄]?|\*\d+[A-Za-z]?))+')
ACCOUNT_TERMS={'KU-RO','KI-RO','KI-RA','PO-TO-KU-RO'}

def scan(rows):
    hits=[]
    for ai,a in enumerate(rows):
        if not a['lexical']: continue
        for bi in range(ai+1,len(rows)):
            b=rows[bi]
            if a['label']!=b['label'] or a['value']<=b['value']:continue
            for c in rows[bi+1:]:
                if a['value']==b['value']+c['value']:
                    hits.append({'document':a['document'],'label':a['label'],
                     'A':str(a['value']),'B':str(b['value']),'term':c['label'],'C':str(c['value']),
                     'positions':[a['start'],b['start'],c['start']],
                     'source_flags':sorted(set(a['flags']+b['flags']+c['flags']))})
    return hits

def rotate_values(rows,rng,stratify):
    result=[dict(r) for r in rows]
    # Numerical values and quantity completeness were frozen before filtering.
    # Damaged rows remain in this exploratory search; the null cannot cure them.
    groups={}
    for i,r in enumerate(rows): groups.setdefault(r['lexical'] if stratify else 'all',[]).append(i)
    for inds in groups.values():
        vals=[rows[i]['value'] for i in inds];rng.shuffle(vals)
        for i,v in zip(inds,vals):result[i]['value']=v
    return result

def main():
    path=ROOT/'data/discovery_snapshot.json'; corpus=json.loads(path.read_text())
    docs={}
    for k,d in corpus.items():
        if d['support']!='Tablet':continue
        es=events_for(k,d)
        rs=[dict(e,value=Fraction(e['quantity']),lexical=bool(LEX.fullmatch(e['label'] or '')))
             for e in es if e['label'] and e['complete_editorial_quantity']]
        counts=Counter(r['label'] for r in rs if r['lexical'])
        if any(n>1 for n in counts.values()):docs[k]=rs
    hits=[h for rs in docs.values() for h in scan(rs)]
    name_docs={}
    for k,d in corpus.items():
        if d['support']!='Tablet':continue
        rs=[dict(e,value=Fraction(e['quantity']),lexical=bool(NAME_SHAPE.fullmatch(e['label'] or '')) and e['label'] not in ACCOUNT_TERMS)
          for e in events_for(k,d) if e['label'] and e['complete_editorial_quantity']]
        cc=Counter(r['label'] for r in rs if r['lexical'])
        if any(n>1 for n in cc.values()):name_docs[k]=rs
    rng=random.Random(20261015); reps=20000; nulls={}
    for stratify,name in [(False,'all_labels_within_face'),(True,'lexical_vs_other_within_face')]:
        counts=[]; target_counts=[]
        for _ in range(reps):
            hs=[h for rs in docs.values() for h in scan(rotate_values(rs,rng,stratify))]
            counts.append(len(hs));target_counts.append(sum(h['term'] in {'KI-RA','KI-RO'} for h in hs))
        ge=sum(n>=len(hits) for n in counts)
        target_obs=sum(h['term'] in {'KI-RA','KI-RO'} for h in hits)
        nulls[name]={'replicates':reps,'seed_stream':20261015,'histogram':dict(sorted(Counter(counts).items())),
          'mean_candidates':sum(counts)/reps,'observed_candidates':len(hits),
          'runs_at_least_observed':ge,'empirical_tail_frequency':ge/reps,
          'target_observed':target_obs,'target_histogram':dict(sorted(Counter(target_counts).items())),
          'target_empirical_tail_frequency':sum(n>=target_obs for n in target_counts)/reps}
    branches=[]
    for value in [Fraction(13,2),Fraction(17,2),Fraction(37,2)]:
        branch={k:[dict(r) for r in rs] for k,rs in docs.items()}
        for r in branch['HT103']:
            if r['label']=='DA-KU-SE-NE':r['value']=value;break
        hs=[h for rs in branch.values() for h in scan(rs)]
        branches.append({'HT103_first_quantity':str(value),'hits':hs,'count':len(hs)})
    result={'iteration':30,'corpus_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
      'repeated_lexical_record_count':len(docs),'records':list(docs),'observed_hits':hits,
      'lexical_filter_definition':'Editorial multi-sign shape, includes accounting terms, excludes initial star-number labels; not a semantic name classifier.',
      'name_shape_sensitivity':{'definition':'Allow initial star-number labels and exclude four accounting terms as repeated X labels; still not proven names.',
        'records':list(name_docs),'hits':[h for rs in name_docs.values() for h in scan(rs)]},
      'nulls':nulls,'HT103_published_branch_sensitivity':branches,
      'interpretation':'Exploratory numerical discovery is not evidence of a unique remainder meaning. Nulls do not model units, damaged alternatives, account scope or participant identity.',
      'postselection':'HT103 and its exact equation were known before this run. Tail frequencies are diagnostics, not confirmatory p-values.',
      'nonindependence':'Pairs share records and values; record-local shuffling preserves repeated-label clusters.',
      'semantic_symmetry':{
        'observed_equation':'A=B+C','whole_component_swap':['B=fulfilled,C=owed','B=owed,C=fulfilled'],
        'indistinguishable_on_arithmetic':True,
        'direction_reversal':['entity pays institution','institution pays entity'],
        'direction_observable_in_equation':False}}
    (ROOT/'results/iteration30.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
