#!/usr/bin/env python3
"""Re-run the targeted Linear A checks using only Python's standard library.

No network access, learned language model, or hypothetical translations are used.
All results concern the deliberately selected excerpts in evidence.json.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Any
import json


def render(items: list[dict[str, Any]]) -> str:
    out=[]
    for item in items:
        sign=item['sign']; status=item['status']
        out.append('…' if status=='G' else '['+sign+']' if status=='R'
                   else sign+'?' if status=='D' else sign)
    return '-'.join(out)


def suffix_preserved(items: list[dict[str, Any]], tail: list[str]) -> bool:
    return len(items)>=len(tail) and all(
        item['status']=='P' and item['sign']==sign
        for item,sign in zip(items[-len(tail):],tail))


def word_if_preserved(items: list[dict[str, Any]]) -> tuple[str,...] | None:
    return tuple(item['sign'] for item in items) if all(x['status']=='P' for x in items) else None


def shared_frame(a: tuple[str,...], b: tuple[str,...]) -> dict[str,Any] | None:
    """Find maximum shared prefix and non-overlapping suffix, with changed centers.
    Minimum two signs at BOTH ends reduces, but does not eliminate, coincidence.
    This is candidate generation, not a significance test or proof of morphology.
    """
    p=0
    while p<min(len(a),len(b)) and a[p]==b[p]: p+=1
    s=0
    while s<min(len(a)-p,len(b)-p) and a[-1-s]==b[-1-s]: s+=1
    if p<2 or s<2 or p+s>=min(len(a),len(b)): return None
    return {'prefix':list(a[:p]),'suffix':list(a[len(a)-s:]),
            'middle_a':list(a[p:len(a)-s]),'middle_b':list(b[p:len(b)-s]),
            'shared_signs':p+s}


def edit_distance(a: list[str],b: list[str]) -> int:
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        new=[i]
        for j,y in enumerate(b,1):
            new.append(min(new[-1]+1,row[j]+1,row[j-1]+(x!=y)))
        row=new
    return row[-1]


def run(data: dict[str,Any]) -> dict[str,Any]:
    arithmetic=[]
    for c in data['arithmetic_cases']:
        computed=sum(map(Fraction,c['amounts']),Fraction(0))
        given=Fraction(c['written_total'])
        arithmetic.append({**c,'computed_total':str(computed),
                           'computed_minus_written':str(computed-given),
                           'matches_under_stated_readings':computed==given})
    features=[]
    for d in data['ritual_excerpts']:
        seq=d['sequences']; una=seq.get('una')
        if una is None: continue
        # Do not turn restored SI or a gap into an observed ending.
        ending=('JA-SI' if suffix_preserved(una,['JA','SI']) else
                'SI' if suffix_preserved(una,['SI']) else
                'TI' if suffix_preserved(una,['TI']) else None)
        ru=any(t['sign']=='RU' and t['status']=='P' for t in una)
        # Negative RU is only recorded where intact U-NA-KA prefix excludes it.
        ru_state=True if ru else False if (
            len(una)>=3 and all(t['status']=='P' for t in una[:3])
            and [t['sign'] for t in una[:3]]==['U','NA','KA']) else None
        opening=seq.get('opening',[])
        opening_ending=('WA-JA' if suffix_preserved(opening,['WA','JA']) else
                        'WA-E' if suffix_preserved(opening,['WA','E']) else None)
        sasara=seq.get('sasara',[])
        sasara_initial=(sasara[0]['sign'] if sasara and sasara[0]['status']=='P' else None)
        features.append({'id':d['id'],'source':d['source'],'una_reading':render(una),
                         'ru_preserved':ru_state,'una_ending_preserved':ending,
                         'opening_ending_preserved':opening_ending,
                         'sasara_initial_preserved':sasara_initial,
                         'una_fully_preserved':all(t['status']=='P' for t in una)})
    rules=[]
    for field,expected,statement in [
       ('una_ending_preserved','TI','RU in UNA always requires terminal TI'),
       ('opening_ending_preserved','WA-E','RU in UNA always requires opening WA-E'),
       ('sasara_initial_preserved','A','RU in UNA always requires SASARA to start A (not JA)')]:
        eligible=[x for x in features if x['ru_preserved'] is True and x[field] is not None]
        rules.append({'claim':statement,'checked':[x['id'] for x in eligible],
                      'counterexamples':[x['id'] for x in eligible if x[field]!=expected],
                      'note':'Tests only this strict co-occurrence rule; does not identify grammatical number, person, case, or tense.'})
    words={}
    for d in data['ritual_excerpts']:
        for field,seq in d['sequences'].items():
            word=word_if_preserved(seq)
            if word is not None and len(word)>=5:
                words.setdefault(word,[]).append(d['id']+':'+field)
    frames=[]
    for a,b in combinations(sorted(words),2):
        frame=shared_frame(a,b)
        if frame:
            frames.append({'a':'-'.join(a),'b':'-'.join(b),'a_sources':words[a],
                           'b_sources':words[b],**frame})
    account_differences=[]
    for doc in data['paired_accounts']:
        a=doc['values']['a']; b=doc['values']['b']
        common=sorted(set(a)&set(b))
        account_differences.append({'id':doc['id'],
             'a_minus_b_on_shared_labels':{k:str(Fraction(a[k])-Fraction(b[k])) for k in common},
             'a_only':sorted(set(a)-set(b)),'b_only':sorted(set(b)-set(a)),
             'caveat':doc['caveat'],
             'interpretation':'Differences only; direction of transfer and meaning of headings are not inferred.'})
    baseline=['U','NA','KA','NA','SI']
    distances=[{'a':'-'.join(baseline),'b':'U-NA-RU-KA-NA-TI',
                'distance':edit_distance(baseline,['U','NA','RU','KA','NA','TI']),
                'status':'Both complete sequences are preserved in consulted readings.'},
               {'a':'-'.join(baseline),'b':'U-NA-RU-KA-[NA]-JA-SI',
                'distance':edit_distance(baseline,['U','NA','RU','KA','NA','JA','SI']),
                'status':'Conditional on restoring NA in PK Za 12; not all signs survive.'}]
    return {'scope':{'ritual_or_vessel_records':len(data['ritual_excerpts']),
                     'arithmetic_cases_including_negative_control':len(arithmetic),
                     'preserved_unique_sequences_at_least_five_signs':len(words),
                     'all_pairs_searched_for_shared_frame':len(words)*(len(words)-1)//2,
                     'statistical_status':'Purposive sample; exploratory diagnostics, not blind held-out results or a p-value.'},
            'arithmetic':arithmetic,'ritual_features':features,'strict_rules':rules,
            'shared_frame_candidates':frames,'conditional_edit_distances':distances,
            'paired_account_differences':account_differences}


def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',type=Path,default=Path(__file__).with_name('evidence.json'))
    p.add_argument('--out',type=Path,default=Path(__file__).with_name('results.json'))
    args=p.parse_args()
    try:
        data=json.loads(args.data.read_text(encoding='utf-8'))
        result=run(data)
        args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    except (OSError,ValueError,KeyError,TypeError) as e:
        p.exit(1,f'Cannot complete analysis: {e}\n')
    print(json.dumps(result['scope'],indent=2))
    print('\nARITHMETIC:')
    for x in result['arithmetic']:
        print(f"{x['id']}: sum={x['computed_total']}; written={x['written_total']}; residual={x['computed_minus_written']} [{x['quality']}]")
    print('\nSTRICT CO-OCCURRENCE RULES:')
    for x in result['strict_rules']:
        print(x['claim'], '-> counterexamples:', ', '.join(x['counterexamples']) or '(none in selected data)')
    print('\nSHARED-FRAME CANDIDATES:')
    print(json.dumps(result['shared_frame_candidates'],ensure_ascii=False,indent=2))
    print('\nPAIRED-ACCOUNT DIFFERENCES:')
    print(json.dumps(result['paired_account_differences'],ensure_ascii=False,indent=2))
    print('\nOutput:',args.out)

if __name__=='__main__': main()
