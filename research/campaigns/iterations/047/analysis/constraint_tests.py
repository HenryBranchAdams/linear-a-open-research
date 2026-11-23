#!/usr/bin/env python3
"""Exact arithmetic for omission rivals, not semantic translation.

All quantities are explicit or stated as variables. Empty selection's zero is
the modern additive identity, not an observed ancient numeral. The input data
contain source qualifications so source judgements remain distinct from math.
"""
from pathlib import Path
from fractions import Fraction
from itertools import product
import argparse, hashlib, json

def run(inp,out):
    data=json.loads(inp.read_text());out.mkdir(parents=True,exist_ok=True)
    h=data['HT89'];rows=h['entries'];target=Fraction(h['total_accepted_reading'])
    subsets=[]
    for mask in product([False,True],repeat=len(rows)):
        ids=[r['id'] for r,b in zip(rows,mask) if b]
        s=sum((Fraction(r['observed_quantity']) for r,b in zip(rows,mask) if b),Fraction())
        subsets.append({'included_entry_ids':ids,'excluded_entry_ids':[r['id'] for r,b in zip(rows,mask) if not b],
                        'sum':str(s),'equals_accepted_total':s==target})
    omitted=[r for r in rows if r['classifier_observation']=='not_written']
    total_all=sum(Fraction(r['observed_quantity']) for r in rows)
    exclusions=[]
    for mask in product([False,True],repeat=len(omitted)):
        exc=[r for r,b in zip(omitted,mask) if b]
        s=total_all-sum((Fraction(r['observed_quantity']) for r in exc),Fraction())
        exclusions.append({'exclude_because_classifier_unwritten':[r['id'] for r in exc],
                           'sum':str(s),'residual_to_accepted_total':str(target-s),'matches_total':s==target})
    # Each exclusion requires precisely the deleted amount as independently
    # established replacement content. No such added content is supplied.
    rival_rows=[
        {'model':'Shared classification carried by context; all five entries in same aggregate',
         'predicted_sum':str(total_all),'compatible_with_87':total_all==target,
         'limit':'Does not prove the same exact omitted classifier or what category/operation is meant.'},
        {'model':'Different local subclasses but all included in a broader aggregate',
         'predicted_sum':str(total_all),'compatible_with_87':total_all==target,
         'limit':'Same arithmetic as inheritance. Exact classifier content remains unselected.'},
        {'model':'Only classifier-written entries belong to this aggregate',
         'predicted_sum':str(total_all-sum(Fraction(r['observed_quantity']) for r in omitted)),
         'compatible_with_87':False,'limit':'Rejected only under accepted total, closed list and common counting scope.'},
    ]
    unit7=[x for x in subsets if Fraction(x['sum']).denominator==1 and int(Fraction(x['sum']))%10==7]
    omitted_ids={r['id'] for r in omitted}
    a=data['HT118'];known=sum(Fraction(x) for x in a['secondary_observed_values'])
    ht118={
        'known_secondary_sum':str(known),'unwritten_quantity_symbol':'q',
        'observed_closing_prefix':a['closing_prefix'],'source_closing_complete':False,
        'closed_shared_scope_equation':'q = T - 15',
        'branches':[
            {'assumptions':['Closing total exactly15 with no lost numerical contribution','All four designations contribute nonnegative quantities to the same closed secondary total'],
             'solution':'q = 0','solution_type':'inferred conditional value','observed_zero':False},
            {'assumptions':['Closing total T = 15 + r, r >= 0','Same closed secondary scope'],
             'solution':'q = r; any nonnegative r admitted by the reading and unit constraints remains possible',
             'solution_type':'parameterized nonidentifiability','witnesses':[{'r':'0','q':'0'},{'r':'1','q':'1'},{'r':'2','q':'2'}],
             'witnesses_are_mathematical_assignments_not_restorations':True},
            {'assumptions':['RI-RU-MA entry need not belong to closing KI scope'],
             'solution':'Closing15 may aggregate the three written KI amounts only; no equation determines a secondary q for RI-RU-MA',
             'solution_type':'scope alternative','q':None},
        ],
        'rival_observational_equivalence':['Zero-valued secondary item with KI and numeral suppressed','No secondary KI field applies to this entry','Different secondary scope','Unentered field whose value is not recoverable if closing amount or scope changes'],
        'administrative_meanings_not_selected':['zero due','zero delivered','no stock','exempt','fulfilled'],
        'next_discriminator':'A complete total and independent proof of identical secondary scope would constrain q; a separate semantic bridge must then identify what KI measures and the operation/direction.',
        'main_column_warning':'Visible primary amounts sum35 while written KU-RO30; this cautions against treating every column as an independently secure exhaustive total.'
    }
    result={'input_sha256':hashlib.sha256(inp.read_bytes()).hexdigest(),
            'HT89':{'all_subset_count':len(subsets),'sum_all':str(total_all),'matching_subsets':[x for x in subsets if x['equals_accepted_total']],
                    'classifier_omission_exclusion_trials':exclusions,'rival_models':rival_rows,
                    'source_conditions':h['source_conditions'],'units_only_source_check':h['units_only_source_check'],'reading_sensitivity':[
                        {'condition':'Total exactly87','result':'Unique subset match is all five listed entries; the two unclassified entries contribute29.'},
                        {'condition':'Only final units7 retained; do not select a restoration for the qualified tens digit',
                         'possible_subset_totals':sorted({x['sum'] for x in unit7},key=Fraction),
                         'admissible_subsets':unit7,
                         'every_admissible_subset_contains_an_unclassified_entry':all(bool(omitted_ids & set(x['included_entry_ids'])) for x in unit7),
                         'both_unclassified_entries_always_included':all(omitted_ids <= set(x['included_entry_ids']) for x in unit7),
                         'result':'All three omission-only exclusions63,82,58 fail to end in7. At least one unclassified entry must contribute within this closed-list model; both require the accepted87 reading.'},
                        {'condition':'No total reading constraint retained, or aggregate boundary not closed','result':'Numerical proof of inclusion is unavailable; do not turn the missing proof into exclusion.'}],
                    'independence':'One object and one total. Five entries and32 model subsets are not independent confirmations. Removing this object removes this aggregate-membership witness.',
                    'status_limit':'Aggregate membership is constrained; exact inherited classifier, administrative state and direction remain unidentified.'},
            'HT118':ht118,
            'zero_provenance':{'empty_subset_sum':'modern additive identity','conditional_q0':'inferred under explicit scope/reading assumptions','recorded_zero_numerals_in_input':0}}
    (out/'exact_constraint_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    (out/'HT89_all32_subsets.json').write_text(json.dumps(subsets,ensure_ascii=False,indent=2)+'\n')
    assert len(subsets)==32 and len(result['HT89']['matching_subsets'])==1
    assert result['HT89']['matching_subsets'][0]['sum']=='87'
    assert set(x['sum'] for x in exclusions)=={'87','63','82','58'}
    assert known==15
    print(json.dumps({'HT89_matching_subsets':result['HT89']['matching_subsets'],'HT89_exclusion_trials':exclusions,'HT118_closed_equation':ht118['closed_shared_scope_equation']},ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.input,a.output)
