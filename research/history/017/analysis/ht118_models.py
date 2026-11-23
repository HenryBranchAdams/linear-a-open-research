"""Bounded, exposed-data exploration; no linguistic meaning is inferred.
All quantities in a numeric experiment have the same unit by assumption.
A null KI field is retained as not recorded, never imputed as observed zero.
"""
from __future__ import annotations
from copy import deepcopy
from itertools import product, permutations
from typing import Any

def nonnegative_integer(value: Any, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{field} must be a nonnegative integer")
    return value

def validate(h: dict) -> None:
    labels = [r['label'] for r in h['rows']]
    if len(set(labels)) != len(labels):
        raise ValueError('Rows must have unique identifiers in this experiment')
    for r in h['rows']:
        nonnegative_integer(r['main'],r['label']+'.main')
        if r['ki'] is None:
            if r['ki_record_state'] != 'not_recorded':
                raise ValueError('Null KI must explicitly be marked not_recorded')
        else:
            nonnegative_integer(r['ki'],r['label']+'.ki')
            if r['ki_record_state'] != 'present':
                raise ValueError('An observed KI quantity must be marked present')
    nonnegative_integer(h['totals']['kuro'],'KU-RO')
    nonnegative_integer(h['totals']['ki']['value'],'final KI')
    if h['totals']['ki']['trailing_break'] and h['totals']['ki']['numeric_completion_secure']:
        raise ValueError('This fixture does not certify numeric completion at the break')

def blocks(h: dict) -> dict:
    validate(h)
    paired=[r for r in h['rows'] if r['ki'] is not None]
    unpaired=[r for r in h['rows'] if r['ki'] is None]
    if len(unpaired)!=1:
        raise ValueError('This bounded grammar requires exactly one unpaired row')
    return {'A':sum(r['main'] for r in paired), 'K':sum(r['ki'] for r in paired),
            'R':unpaired[0]['main'], 'T':h['totals']['kuro'],
            'F':h['totals']['ki']['value'], 'unpaired_label':unpaired[0]['label']}

def subset_search(h: dict) -> dict:
    validate(h)
    rows=h['rows']; target=h['totals']['kuro']
    cases=[]
    for mask in product((0,1),repeat=len(rows)):
        value=sum(r['main']*m for r,m in zip(rows,mask))
        cases.append({'included':[r['label'] for r,m in zip(rows,mask) if m],
                      'sum':value,'matches':value==target})
    return {'grammar':'Unweighted subsets of unchanged MAIN entries only',
            'case_count':len(cases),'matches':[c for c in cases if c['matches']], 'cases':cases}

def signed_block_search(h: dict) -> dict:
    b=blocks(h); cases=[]
    for a,k,r in product((-1,0,1),repeat=3):
        value=a*b['A']+k*b['K']+r*b['R']
        cases.append({'coefficients':[a,k,r],'value':value,'matches':value==b['T']})
    return {'grammar':'a*A+k*K+r*R=T; each coefficient belongs to {-1,0,1}',
            'case_count':len(cases),'matches':[x for x in cases if x['matches']], 'cases':cases,
            'limits':'Not exhaustive over all accounting models; post-exposure, not a preregistered or probabilistic test.'}

def scope_search(h: dict, final_ki: int | None=None) -> dict:
    """Twelve same-pool models; both gross and KI-category conservation.
    alpha=1: row KI additional to row main. alpha=0: row KI inside row main.
    beta=1: final KI additional to KU-RO. beta=0: final KI inside KU-RO.
    c=-1,0,+1: unpaired amount exits pool, is nonflow, or enters pool.
    No other unrecorded flows. Semantic labels do not enter this function.
    """
    b=blocks(h)
    if final_ki is not None:
        b['F']=nonnegative_integer(final_ki,'hypothetical final KI')
    cases=[]
    for alpha,beta,c in product((0,1),(0,1),(-1,0,1)):
        start=b['A']+alpha*b['K']
        end=b['T']+beta*b['F']
        gross_ok=start+c*b['R']==end
        row_subset_ok=bool(alpha) or all(r['ki']<=r['main'] for r in h['rows'] if r['ki'] is not None)
        final_subset_ok=bool(beta) or b['F']<=b['T']
        if c==0:
            flow_ki=None
            ki_ok=b['F']==b['K']
        else:
            flow_ki=(b['F']-b['K'])*c  # c is its own reciprocal
            ki_ok=0<=flow_ki<=b['R']
        consistent=bool(gross_ok and row_subset_ok and final_subset_ok and ki_ok)
        cases.append({'alpha':alpha,'beta':beta,'c':c,'start_gross':start,'end_gross':end,
                      'gross_residual':start+c*b['R']-end,'gross_balances':gross_ok,
                      'row_subset_valid':row_subset_ok,'final_subset_valid':final_subset_ok,
                      'implied_KI_in_unpaired_flow':flow_ki,'KI_conservation_feasible':ki_ok,
                      'all_constraints_satisfied':consistent})
    return {'conditional_final_KI':b['F'], 'case_count':len(cases),
            'equation':'A + alpha*K + c*R = T + beta*F',
            'matches':[x for x in cases if x['all_constraints_satisfied']], 'cases':cases,
            'conditions':['Edited numbers exact for the experiment','One shared unit and conserved pool',
                          'No hidden flows or conversions','KI consistently labels one category',
                          'Unpaired row is one inflow, one outflow, or nonflow']}

def single_cell_sensitivity(h: dict) -> dict:
    """Numerical repairs for model comparison, NOT proposed revised readings."""
    validate(h)
    main_sum=sum(r['main'] for r in h['rows']); target=h['totals']['kuro']
    delta=main_sum-target; changes=[]
    if delta==0:
        return {'discrepancy':0,'admissible_changes':[]}
    for r in h['rows']:
        new=r['main']-delta
        if new<0:
            continue
        changes.append({'field':r['label']+'.main','old':r['main'],'new':new})
    changes.append({'field':'KU-RO','old':target,'new':main_sum})
    for change in changes:
        trial=deepcopy(h)
        if change['field']=='KU-RO':
            trial['totals']['kuro']=change['new']
        else:
            label=change['field'].rsplit('.',1)[0]
            next(r for r in trial['rows'] if r['label']==label)['main']=change['new']
        paired=[r for r in trial['rows'] if r['ki'] is not None]
        change['main_sum_balances']=sum(r['main'] for r in trial['rows'])==trial['totals']['kuro']
        change['all_row_main_plus_KI_multiples_of_five']=all((r['main']+r['ki'])%5==0 for r in paired)
        change['KI_can_be_subset_of_row_main']=all(r['ki']<=r['main'] for r in paired)
    return {'discrepancy':delta,'admissible_changes':changes,
            'limits':'Only one number altered; nonnegative integers; excludes hidden rows, units, erasures, and scope changes. No change is adopted into evidence.'}

def small_permutation_diagnostic(h: dict) -> dict:
    p=[r for r in h['rows'] if r['ki'] is not None]
    outcomes=[]
    for perm in sorted(set(permutations([r['ki'] for r in p]))):
        sums=[r['main']+k for r,k in zip(p,perm)]
        outcomes.append({'KI_assignment':list(perm),'sums':sums,
                         'all_multiples_of_five':all(s%5==0 for s in sums)})
    return {'case_count':len(outcomes),'matches':sum(x['all_multiples_of_five'] for x in outcomes),
            'cases':outcomes,
            'inference':'Descriptive rearrangement diagnostic ONLY. This is not a valid significance test for a post-selected pattern.'}

def heterogeneous_row_stress_test(h: dict) -> dict:
    """Show how relaxing equal treatment of rows generates competing fits.
    T = sum(all main) + sum(d_i * KI_i), d_i in {-1,0,1}.
    These are arithmetic fits, not endorsed economic interpretations.
    """
    validate(h)
    paired=[r for r in h['rows'] if r['ki'] is not None]
    baseline=sum(r['main'] for r in h['rows'])
    cases=[]
    for ds in product((-1,0,1),repeat=len(paired)):
        value=baseline+sum(d*r['ki'] for d,r in zip(ds,paired))
        cases.append({'KI_coefficients':list(ds),'value':value,'matches':value==h['totals']['kuro']})
    return {'grammar':'T = sum(all main) + sum(d_i*KI_i); d_i in {-1,0,1}',
            'case_count':len(cases),'matches':[x for x in cases if x['matches']],
            'cases':cases,'limits':'Permits different interpretations of identically marked rows. No independent justification for these exceptions has been established.'}

def analyze(h: dict) -> dict:
    b=blocks(h)
    return {'blocks':b,
            'main_sum':b['A']+b['R'],'main_minus_written_total':b['A']+b['R']-b['T'],
            'recorded_KI_sum':b['K'],'edited_final_KI':deepcopy(h['totals']['ki']),
            'KI_sum_equals_edited_endpoint':b['K']==b['F'],
            'not_recorded_KI_labels':[r['label'] for r in h['rows'] if r['ki'] is None],
            'subset_search':subset_search(h),'signed_block_search':signed_block_search(h),
            'scope_search':scope_search(h),'single_cell_sensitivity':single_cell_sensitivity(h),
            'permutation_diagnostic':small_permutation_diagnostic(h),
            'heterogeneous_row_stress_test':heterogeneous_row_stress_test(h),
            'hypothetical_final_KI_16':scope_search(h,final_ki=16),
            'note_on_16':'A sensitivity endpoint discussed in prior art, NOT an accepted reading or restoration.'}
