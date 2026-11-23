#!/usr/bin/env python3
"""Quantity coverage and scope audit; no translations or inferred missing values.

Numerical events are extracted independently of whether a label regex accepts
the preceding sign. Line boundaries separate events. Fractions not explicitly
valued by the inherited snapshot remain unknown; 'double mina' is not 2.
"""
import hashlib
import importlib.util
import json
import re
import unicodedata
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEP = {'\\n', '\n', '𐄁'}
MISSING = {'\\U0001076b', '𐝫'}
MARKERS = {'KU-RO', 'KI-RO', 'KI-RA', 'PO-TO-KU-RO'}

def exact(t):
    s=unicodedata.normalize('NFKC',t).replace('⁄','/')
    if re.fullmatch(r'\d+(?:/\d+)?',s):
        return Fraction(s)
    return None

def fraction_unknown(t):
    return ('≈' in t or t in {'.3','double mina'} or
            any(0x10740<=ord(c)<=0x10767 for c in t))

def damaged(t):
    return any(m in t for m in MISSING) or '[' in t or ']' in t or '?' in t

def label(t):
    return bool(re.fullmatch(r'[A-Z*][A-Za-z0-9₂₃₄*+?\[\]()-]*',t)) and t not in MISSING

def events_for(doc,d):
    ts=d['transliteratedWords']; raw=d['words']; aligned=len(ts)==len(raw)
    out=[]; i=0; last_end=0
    while i<len(ts):
        if exact(ts[i]) is None and not fraction_unknown(ts[i]):
            i+=1; continue
        start=i; vals=[]; unknown=[]
        while i<len(ts) and (exact(ts[i]) is not None or fraction_unknown(ts[i])):
            v=exact(ts[i])
            if v is None: unknown.append(ts[i])
            else: vals.append(v)
            i+=1
        j=start-1
        while j>=0 and ts[j] in SEP: j-=1
        nearest=ts[j] if j>=0 and label(ts[j]) else None
        flags=[]
        if unknown: flags.append('unknown_fraction_or_metrology')
        if i<len(ts) and (damaged(ts[i]) or ts[i].startswith('[[')):
            flags.append('following_uncertainty')
        if not aligned: flags.append('raw_alignment_unavailable')
        elif any(damaged(t) for t in raw[start:i]): flags.append('raw_quantity_damage')
        if aligned and j>=0 and damaged(raw[j]): flags.append('raw_label_damage')
        if nearest is None: flags.append('no_immediate_label')
        labels=[t for t in ts[last_end:start] if label(t)]
        marker_indices=[j for j in range(last_end,start) if ts[j] in MARKERS]
        markers=[]
        if marker_indices:
            mj=marker_indices[-1]
            # Never carry a stranded term across a section rule or lacuna.
            if not any(t=='—' or t in MISSING for t in ts[mj+1:start]):
                markers=[ts[mj]]
        out.append({'document':doc,'start':start,'end':i,'label':nearest,
          'labels_since_previous_quantity':labels,'marker':markers[-1] if markers else None,
          'quantity':str(sum(vals,Fraction())) if vals else None,
          'quantity_tokens':ts[start:i],'unknown_tokens':unknown,
          'raw_quantity':raw[start:i] if aligned else [],'flags':flags,
          'complete_editorial_quantity':bool(vals) and not unknown and 'following_uncertainty' not in flags,
          'raw_quantity_unflagged':aligned and not any(damaged(t) for t in raw[start:i])})
        last_end=i
    return out

def segment_result(es,target):
    valid=all(e['complete_editorial_quantity'] for e in es+[target])
    s=sum((Fraction(e['quantity']) for e in es if e['quantity'] is not None),Fraction())
    return {'n':len(es),'sum_known_parts':str(s),'target':target['quantity'],
            'complete':valid,'equal':valid and target['quantity'] is not None and s==Fraction(target['quantity']),
            'quantity_damage':any(not e['raw_quantity_unflagged'] for e in es+[target]),
            'indices':[e['start'] for e in es]}

def main():
    path=ROOT/'data/discovery_snapshot.json'; corpus=json.loads(path.read_text())
    spec=importlib.util.spec_from_file_location('legacy',ROOT/'history/Linear_A_Iteration_21/code/run_analysis.py')
    legacy=importlib.util.module_from_spec(spec);spec.loader.exec_module(legacy)
    all_events={k:events_for(k,v) for k,v in corpus.items() if v['support']=='Tablet'}
    coverage=[]; legacy_rows=0; repaired_rows=0
    for k,es in all_events.items():
        old=legacy.rows_for(k,corpus[k]);legacy_rows+=len(old)
        old_starts=set()
        for row in old:
            j=row['token_index']+1
            while j<len(corpus[k]['transliteratedWords']) and corpus[k]['transliteratedWords'][j] in SEP:j+=1
            old_starts.add(j)
        for e in es:
            if e['quantity'] is not None and e['start'] not in old_starts:
                coverage.append(e)
        repaired_rows+=sum(e['quantity'] is not None for e in es)
    totals=[]
    for k,es in all_events.items():
        ts=corpus[k]['transliteratedWords']; previous_total=-1
        for n,e in enumerate(es):
            if e['marker']!='KU-RO':continue
            explicit_indices=[i for i,t in enumerate(ts[:e['start']]) if t in {'KI-RO','—'}]
            marker=max(explicit_indices,default=-1)
            # A prior KU-RO amount also provides a machine boundary. No semantic
            # claim that these markers exhaust real ancient sections is made.
            start=max(previous_total,marker)
            selected=[v for v in es[:n] if v['start']>start]
            suffixes=[]
            for a in range(n-1):
                seg=segment_result(es[a:n],e)
                if seg['equal']:suffixes.append(seg)
            totals.append({'document':k,'target_start':e['start'],
              'full_prefix':segment_result(es[:n],e),
              'last_machine_boundary':segment_result(selected,e),
              'any_contiguous_preceding_suffix_min2':suffixes})
            previous_total=e['end']-1
    result={'iteration':28,'corpus_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
      'counts':{'tablet_records':len(all_events),'legacy_label_quantity_rows':legacy_rows,
                'all_quantity_events':sum(map(len,all_events.values())),
                'events_with_known_numeric_part':repaired_rows,'events_absent_from_legacy_rows':len(coverage),
                'KURO_quantity_events':len(totals)},
      'coverage_additions':coverage,'KURO_scope_tests':totals,
      'scope_summary':{p:dict(Counter(('equal' if t[p]['equal'] else 'unequal') if t[p]['complete'] else 'incomplete' for t in totals)) for p in ['full_prefix','last_machine_boundary']},
      'limits':['New events are discovery coverage, not new inscriptions or verified readings.',
       'All quantities remain in their source unit; cross-unit sums are only scope diagnostics.',
       'No translation follows from numerical closure.','A skipped unknown-only fraction is now an explicit event.']}
    (ROOT/'results/quantity_events.json').write_text(json.dumps(all_events,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'results/iteration28.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'counts':result['counts'],'scope_summary':result['scope_summary'],
      'new_labels':dict(Counter(e['label'] for e in coverage))},ensure_ascii=False,indent=2))

if __name__=='__main__': main()
