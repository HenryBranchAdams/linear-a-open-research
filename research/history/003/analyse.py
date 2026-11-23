"""Reproduce deterministic, selected-data Linear A checks. No third-party modules."""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import factorial, log2
from pathlib import Path
import argparse
import json
from typing import Any
HERE=Path(__file__).resolve().parent

def preserved(record:dict[str,Any]) -> tuple[str,...]:
    if not record.get('signs'): raise ValueError('Empty sign group')
    for s in record['signs']:
        if s['status'] not in {'P','D','R','G'}: raise ValueError('Unknown evidence status')
        if s['status']!='P' or not isinstance(s.get('sign'),str): raise ValueError('Non-preserved reading')
    return tuple(s['sign'] for s in record['signs'])

def match(fragment:dict[str,Any], candidate:tuple[str,...], prefix_budget:int|None=None) -> dict[str,Any]|None:
    obs=preserved(fragment)
    if prefix_budget is not None and prefix_budget<0: raise ValueError('Negative prefix capacity')
    for start in range(max(0,len(candidate)-len(obs)+1)):
        end=start+len(obs)
        if candidate[start:end]!=obs: continue
        if fragment['left_complete'] and start!=0: continue
        if fragment['right_complete'] and end!=len(candidate): continue
        if prefix_budget is not None and start>prefix_budget: continue
        return {'candidate':list(candidate),'lost_prefix':list(candidate[:start]),'lost_suffix':list(candidate[end:]),'physical_fit_verified':False}
    return None

def source_alias(display:str, source:str) -> tuple[str,...]:
    """Specific Explorer display-to-sign alias. NOT an etymology or universal mapping."""
    if source!='EXPLORER': raise ValueError('No alias mapping authorized for this source')
    return tuple('*123' if x=='AROM' else x for x in display.split('-'))

def cyclic_directions(sequence:list[int], circle:list[int]) -> list[int]:
    """Order-only compatibility with a fixed circle, free start and either direction.
    Omissions are allowed. At most one circuit, including a final return to start.
    """
    if len(set(circle))!=len(circle) or not circle: raise ValueError('Invalid circle')
    if not sequence: return [1,-1]
    if any(x not in circle for x in sequence): raise ValueError('Unknown circle label')
    pos={x:i for i,x in enumerate(circle)}; n=len(circle); out=[]
    for direction in [1,-1]:
        steps=[((pos[b]-pos[a])*direction)%n for a,b in zip(sequence,sequence[1:])]
        if any(x==0 for x in steps): continue
        limit=n if len(sequence)>1 and sequence[-1]==sequence[0] else n-1
        if sum(steps)<=limit: out.append(direction)
    return out

def enumerate_orders(k:int) -> dict[str,Any]:
    if not 1<=k<=8: raise ValueError('Enumeration restricted to 1–8 distinct labels')
    circle=list(range(k))
    valid=sum(bool(cyclic_directions(list(p),circle)) for p in permutations(circle))
    total=factorial(k)
    frac=Fraction(valid,total)
    return {'k':k,'accepted_permutations':valid,'all_permutations':total,
            'accepted_fraction':str(frac),'order_information_bits':-log2(float(frac)),
            'is_empirical_p_value':False}

def totals(entries:list[dict[str,Any]]) -> Fraction:
    return sum((Fraction(e['quantity']) for e in entries),Fraction(0))

def reverse_edge(e:dict[str,Any]) -> dict[str,Any]:
    return {**e,'source_entity':e['recipient_entity'],'recipient_entity':e['source_entity']}

def erase_direction(e:dict[str,Any]) -> dict[str,Any]:
    return {'record':e['record'],'entities':sorted([e['source_entity'],e['recipient_entity']]),'commodity':e['commodity'],'quantity':e['quantity']}

def run(data:dict[str,Any]) -> dict[str,Any]:
    lex=defaultdict(list); excluded=[]
    for r in data['lexical_occurrences']:
        if r['source'] not in data['sources']: raise ValueError('Missing source')
        try:
            labels=preserved(r)
            if not(r['left_complete'] and r['right_complete']): raise ValueError('Incomplete group boundary')
            lex[labels].append(r['id'])
        except ValueError as err: excluded.append({'id':r['id'],'reason':str(err)})
    frag=data['io16_fragment']
    hits=[]
    for word,occurrences in sorted(lex.items()):
        if result:=match(frag,word): hits.append({**result,'occurrences':occurrences})
    candidates=[('*123',),('TE','*123'),('TA','I','*123')]
    capacities={str(n):['-'.join(c) for c in candidates if match(frag,c,n)] for n in [0,1,2]}
    with_divider=['-'.join(c) for c in candidates if match({**frag,'left_complete':True},c)]
    enum={k:enumerate_orders(k) for k in range(1,9)}
    order_rows=[]
    for r in data['cycle']['rows']:
        k=len(set(r['labels']))
        check=enum[k]
        # For the two simple A-B-A rows, both possible orders of distinct labels admit a circuit.
        repeated=len(r['labels'])!=k
        order_rows.append({'tablet':r['tablet'],'phase':r['phase'],'labels':r['labels'],'distinct_labels':k,'directions':cyclic_directions(r['labels'],list(range(1,20))),
            'order_discriminating_under_model':check['accepted_permutations']<check['all_permutations'],
            'accepted_fraction_for_distinct_labels':check['accepted_fraction'],
            'repeat_note':'Simple A-B-A closure adds no ordering restriction in this model.' if repeated else None})
    strict_b=[x['label'] for x in data['cycle']['HT9b_sensitivity']['selected_groups'] if x['status']=='P']
    shared=[]
    for r in data['accounts']['shared']:
        a,b=Fraction(r['ZA4']),Fraction(r['ZA15'])
        shared.append({**r,'difference_ZA15_minus_ZA4':str(b-a),'ZA15_no_more_than_ZA4':b<=a,'ZA4_no_more_than_ZA15':a<=b})
    strict=[r for r in shared if r['label_preserved_both']]
    a=data['accounts']['ZA15_entries']; closing=sum(map(Fraction,data['accounts']['ZA15_closing_totals']))
    # Formal symmetry demonstration, not asserted historical transfers.
    edges=[{'record':'ZA15:'+r['label'],'source_entity':r['label'],'recipient_entity':'UNSPECIFIED_ACCOUNT_CENTRE','commodity':'conventionally-VIN','quantity':r['ZA15']} for r in strict]
    flip=[reverse_edge(e) for e in edges]
    rd=defaultdict(set)
    for r in data['roundels']['records']: rd['-'.join(r['written_group'])].add(r['seal_id'])
    museum=data['roundels']['museum_control']
    return {
      'scope':{'selected_occurrences':len(data['lexical_occurrences']),'complete_preserved_occurrences':sum(map(len,lex.values())),'distinct_complete_groups':len(lex),'excluded':excluded,'full_corpus_run':False},
      'fragment':{'attested_multisign_completions':hits,'standalone_is_separate_control':True,'max_missing_prefix_capacity':capacities,'witnessed_left_divider_survivors':with_divider,'unknown_capacity_actual':True,'novel_reading_established':False},
      'aliases':[{'display':r['display'],'neutral':list(source_alias(r['display'],r['source'])),'semantic_gloss_added':False} for r in data['alias_audit']],
      'order_audit':{'enumeration':list(enum.values()),'published_reduced_rows':order_rows,'additional_rows_discriminating':sum(x['order_discriminating_under_model'] for x in order_rows if x['phase']=='additional'),'additional_rows_total':sum(x['phase']=='additional' for x in order_rows),'HT9b_full_preservation_sensitivity':{'retained_selected_groups':strict_b,'discrimination_survives':len(strict_b)>=4,'interpretation':'Conservative sensitivity analysis, NOT a verdict that the published readings are wrong.'},'is_blind_test':False,'no_combined_significance_claim':True},
      'accounts':{'shared_pairs':shared,'strict_pairs':len(strict),'simple_settlement_ZA15_against_ZA4_survives':all(r['ZA15_no_more_than_ZA4'] for r in strict),'simple_settlement_ZA4_against_ZA15_survives':all(r['ZA4_no_more_than_ZA15'] for r in strict),'ZA15_first_five_sum':str(totals(a[:5])),'ZA15_last_four_sum':str(totals(a[5:])),'ZA15_all_entries_sum':str(totals(a)),'ZA15_closing_sum':str(closing),'ZA15_residual':str(totals(a)-closing),'quantities_not_repaired':True,'direction_symmetry':{'hypothetical_forward_edges':edges,'hypothetical_reverse_edges':flip,'observations_identical_when_direction_unobserved':[erase_direction(e) for e in edges]==[erase_direction(e) for e in flip],'entire_corpus_impossibility_theorem':False}},
      'roundels':{'written_group_to_distinct_seal_designs':{k:sorted(v) for k,v in rd.items()},'one_written_group_one_seal_design_model_survives':all(len(v)==1 for v in rd.values()),'personal_name_ruled_out':False,'museum_impressions_match_written_quantity':museum['written_quantity']==museum['seal_impressions'],'written_name_of_seal_owner_identified':False,'source_or_recipient_lexically_identified':False},
      'verdict':{'TA_I_123_unique_completion':False,'new_English_sentence_deciphered':False,'new_testable_constraints':True,'publication_priority_established':False}
    }

def main()->None:
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--data',type=Path,default=HERE/'evidence.json'); p.add_argument('--out',type=Path,default=HERE/'results.json'); args=p.parse_args()
    try:
        result=run(json.loads(args.data.read_text())); args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    except (ValueError,KeyError,TypeError,OSError) as e: p.exit(2,f'Analysis failed: {e}\n')
    print(json.dumps({'scope':result['scope'],'fragment':result['fragment'],'roundels':result['roundels'],'verdict':result['verdict']},ensure_ascii=False,indent=2))
if __name__=='__main__': main()
