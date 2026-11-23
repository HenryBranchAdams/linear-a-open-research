#!/usr/bin/env python3
"""Offline, exact-arithmetic replication of Linear A iteration 19.

No network, external dependencies, automatic sign readings, or semantic translation.
Input fractions are explicit conventions. Source uncertainty is never converted to zero.
Run: python analysis/run_analysis.py
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
F = Fraction

def total(values: Iterable[str | Fraction]) -> Fraction:
    return sum((F(v) for v in values), F(0))

def conditional_permutation(a: list[Fraction], b: list[Fraction]) -> dict[str, Any]:
    """Uniform remapping of labeled b tokens, preserving both quantity marginals.

    Identical-valued tokens remain labeled; every unique numerical assignment has
    the same multiplicity, so the labeled and unique-assignment fractions agree.
    This is a conditional reference model, not a corpus-wide significance claim.
    """
    if len(a) != len(b) or not a:
        raise ValueError('Nonempty vectors must have equal lengths.')
    if len(a) > 8:
        raise ValueError('Exact enumeration bounded at eight entries.')
    violation_hist: Counter[int] = Counter()
    n = accepted = ties_at_least_observed = 0
    unique, accepted_unique = set(), set()
    observed_ties = sum(x == y for x, y in zip(a, b))
    abs_observed = sum((abs(x-y) for x,y in zip(a,b)), F(0))
    abs_at_most_observed = 0
    for perm in permutations(b):
        n += 1
        k = sum(y > x for x, y in zip(a, perm))
        violation_hist[k] += 1
        unique.add(perm)
        if k == 0:
            accepted += 1
            accepted_unique.add(perm)
        ties_at_least_observed += sum(x == y for x,y in zip(a,perm)) >= observed_ties
        abs_at_most_observed += sum((abs(x-y) for x,y in zip(a,perm)),F(0)) <= abs_observed
    return {
        'labeled_permutations':n,'nonincrease_assignments':accepted,
        'conditional_fraction':str(F(accepted,n)),
        'distinct_quantity_assignments':len(unique),
        'distinct_nonincrease_assignments':len(accepted_unique),
        'violation_histogram':{str(k):v for k,v in sorted(violation_hist.items())},
        'observed_ties':observed_ties,'observed_absolute_difference_sum':str(abs_observed),
        'absolute_difference_as_small_or_smaller':abs_at_most_observed,
        'ties_as_many_or_more':ties_at_least_observed,
        'inference_status':'exploratory_conditional_remapping_not_semantic_probability',
    }

def current_quantity(base: str, extra: str, state: str, associated: bool | None) -> Fraction | None:
    if state not in {'erased','written','unknown'}:
        raise ValueError('Unrecognized source state.')
    if state == 'erased' or associated is False:
        return F(base)
    if state == 'written' and associated is True:
        return F(base) + F(extra)
    return None

def closure(reference: str, p: str, k: Fraction | None) -> Fraction | None:
    return None if k is None else F(reference)-F(p)-k

def comparison_screen(*, reference: str | None, candidate: str | None,
                      reference_origin: str, scope: str, same_commodity: bool | None,
                      standalone: bool | None, exact_candidate: bool = True,
                      exposure: str = 'already_exposed') -> dict[str, Any]:
    blockers=[]
    if reference is None: blockers.append('missing_independent_reference')
    if candidate is None: blockers.append('missing_exact_candidate_quantity')
    if reference_origin != 'separately_written': blockers.append('reference_not_independently_recorded')
    if scope != 'same_account_supported': blockers.append('scope_not_established')
    if same_commodity is not True: blockers.append('commodity_identity_not_established')
    if standalone is not True: blockers.append('standalone_marker_not_established')
    if not exact_candidate: blockers.append('candidate_quantity_not_exact')
    if blockers:
        return {'eligible':False,'candidate_le_reference':None,'blockers':blockers,
                'new_independent_confirmation':False}
    le = F(candidate) <= F(reference)
    return {'eligible':True,'candidate_le_reference':le,'blockers':[],
            'new_independent_confirmation':le and exposure == 'reserved_unexposed',
            'semantic_identification':False}

def request_matches(requested: str, resolved: str) -> bool:
    """Conservative equality after percent-decoding; never ignore query fragments."""
    a,b=urlsplit(unquote(requested)),urlsplit(unquote(resolved))
    return (a.scheme,a.netloc,a.path,a.query,a.fragment)==(b.scheme,b.netloc,b.path,b.query,b.fragment)

def ht8_identity(h: dict[str, Any], segmentation: str) -> dict[str, Any]:
    downstream=total(h['downstream_flat_quantities'])
    if segmentation == 'separate_marker':
        upstream=F(h['leading_quantity'])+F(h['separate_pa3_quantity'])
        return {'left':str(upstream),'right':str(downstream),'residual':str(upstream-downstream),
                'status':'conditional_on_disputed_segmentation_and_flat_same_account_model'}
    if segmentation == 'word_group':
        return {'left':None,'right':str(downstream),'residual':None,
                'status':'no_separately_licensed_pa3_quantity'}
    raise ValueError('Unknown segmentation.')

def analyze(root: Path = ROOT) -> dict[str, Any]:
    e=json.loads((root/'inputs/evidence.json').read_text())
    simple=json.loads((root/'inputs/census_simple_ab56.json').read_text())
    comp=json.loads((root/'inputs/census_composite_ab56.json').read_text())
    access=json.loads((root/'inputs/access_events.json').read_text())
    h=e['ht9']; rows=h['paired_entries']
    a=[F(r['front']) for r in rows]; b=[F(r['back']) for r in rows]
    af=total(a);bt=total(b)
    front=af+F(h['front_unmatched']['quantity'])
    back=bt+F(h['back_unmatched']['quantity'])
    loo=[]
    for i,r in enumerate(rows):
        p=conditional_permutation(a[:i]+a[i+1:],b[:i]+b[i+1:])
        loo.append({'omitted_label':r['label'],**p})
    ratio=[y/x for x,y in zip(a,b)]
    reduction=[x-y for x,y in zip(a,b)]
    ht9={
      'paired_rows':[{'label':r['label'],'front':str(x),'back':str(y),
                      'reduction':str(x-y),'back_front_ratio':str(y/x)} for r,x,y in zip(rows,a,b)],
      'declines':sum(y<x for x,y in zip(a,b)), 'ties':sum(y==x for x,y in zip(a,b)),
      'increases':sum(y>x for x,y in zip(a,b)),
      'front_paired_sum':str(af),'back_paired_sum':str(bt),'paired_reduction':str(af-bt),
      'front_entry_sum':str(front),'back_entry_sum':str(back),
      'front_written_total':h['written_total_front'],'back_written_total':h['written_total_back'],
      'front_total_minus_entries':str(F(h['written_total_front'])-front),
      'back_total_minus_entries':str(F(h['written_total_back'])-back),
      'entry_sum_difference':str(front-back),
      'written_total_difference':str(F(h['written_total_front'])-F(h['written_total_back'])),
      'uniform_scale_exists':len(set(ratio))==1,
      'constant_deduction_exists':len(set(reduction))==1,
      'permutation':conditional_permutation(a,b),
      'leave_one_pair_out':loo,
      'alternative_A_SI_as_A_RU':conditional_permutation(a+[F(h['front_unmatched']['quantity'])],b+[F(h['back_unmatched']['quantity'])]),
      'correction_candidates':[{'candidate':q,'subtraction_residual':str(F(h['written_total_front'])-F(q)-front),
                                 'addition_residual':str(F(h['written_total_front'])+F(q)-front)} for q in h['correction_quantity_candidates']],
      'prior_independent_sign_fraction':'1/16',
      'pa3_semantic_support':'unresolved_scope_and_observationally_equivalent_interpretations',
      'independent_object_count':1
    }
    h34=e['ht34']; states=[]
    for state,association in [('erased',None),('written',True),('written',False),('written',None),('unknown',True)]:
        k=current_quantity(h34['kiro_base_quantity'],h34['extra_strokes_quantity'],state,association)
        resid=closure(h34['reference'],h34['pa3_quantity'],k)
        states.append({'state':state,'associated_with_kiro':association,'kiro_quantity':None if k is None else str(k),
                       'closure_residual':None if resid is None else str(resid)})
    models=[]
    for label,p_meaning,k_meaning in [('fulfillment','fulfilled','unfulfilled'),('cancellation','canceled','still_open'),('allocation','allocated','unallocated')]:
        models.append({'hypothesis':label,'P_interpretation':p_meaning,'K_interpretation':k_meaning,
                       'numerical_predictions':{'partition':F(h34['reference'])==F(h34['pa3_quantity'])+F(h34['kiro_base_quantity']),
                                                'P_le_reference':F(h34['pa3_quantity'])<=F(h34['reference'])},
                       'lexical_meaning_established':False})
    h103=e['ht103']; all103=total(h103[k] for k in ('displayed_pa3_dakusene_quantity','other_188_quantity','dakuna_quantity','dakusene_quantity','kira_quantity'))
    screens={
      'HT34':comparison_screen(reference='100',candidate='70',reference_origin='separately_written',scope='same_account_supported',same_commodity=True,standalone=True),
      'HT9':comparison_screen(reference=None,candidate=None,reference_origin='separately_written',scope='unresolved',same_commodity=None,standalone=True),
      'HT8b_Younger_separate':comparison_screen(reference=None,candidate='1',reference_origin='missing',scope='unresolved',same_commodity=None,standalone=None),
      'HT8b_SigLA_word':comparison_screen(reference=None,candidate=None,reference_origin='missing',scope='unresolved',same_commodity=None,standalone=False),
      'HT103':comparison_screen(reference='40',candidate='13/2',reference_origin='separately_written',scope='unresolved',same_commodity=None,standalone=None,exact_candidate=False),
      'HT132':comparison_screen(reference='27',candidate=None,reference_origin='separately_written',scope='unresolved',same_commodity=False,standalone=True,exact_candidate=False),
      'ARKH1b':comparison_screen(reference=None,candidate=None,reference_origin='missing',scope='unresolved',same_commodity=None,standalone=None),
    }
    sr=simple['rows'];cr=comp['rows']
    docs={r['document_record'] for r in sr};all_docs=docs|{r['document_record'] for r in cr}
    return {
      'schema_version':'1.0','iteration':19,'input_representation':'normalized_tool_observations_not_raw_source_snapshots',
      'census':{'simple_occurrences':len(sr),'simple_document_records':len(docs),
                'simple_site_counts':dict(sorted(Counter(r['site'] for r in sr).items())),
                'composite_occurrences':len(cr),'combined_occurrences':len(sr)+len(cr),
                'combined_document_records':len(all_docs),
                'all_functions_audited':False,'all_physical_objects_collated':False},
      'HT9':ht9,
      'HT34':{'state_sensitivity':states,'countermodels':models,'screen':screens['HT34']},
      'HT8':{'separate_marker':ht8_identity(e['ht8'],'separate_marker'),'word_group':ht8_identity(e['ht8'],'word_group')},
      'HT103':{'candidate_subtraction_residual':str(F(h103['displayed_pa3_dakusene_quantity'])-F(h103['dakusene_quantity'])-F(h103['kira_quantity'])),
               'all_post_heading_entries_sum':str(all103),'heading_minus_flat_entries':str(F(h103['fic_heading_quantity'])-all103),
               'KIRA_equals_KIRO_sign_sequence':h103['sigla_sequences'][-1]==h103['kiro_signs'],
               'structural_similarity_is_not_referent_identity':True},
      'KI_RA':{'encoded_occurrences':e['kira_crosscheck']['displayed_occurrence_count'],'positions':{r['document_record']:r['position'] for r in e['kira_crosscheck']['occurrences']},
               'strict_postposed_only_rule_survives':False,'residual_semantics_disproved':False},
      'comparison_screens':screens,
      'new_independent_confirmations_in_focused_audit':sum(s['new_independent_confirmation'] for s in screens.values()),
      'cache_check':{'mismatched_cached_response_accepted':request_matches(access['query_cache_event']['requested_url'],access['query_cache_event']['resolved_url'])},
      'limitations':['Not a full contextual audit of all 41 simple occurrences.','HT9 and HT34 are exposed discovery material.','No donor/recipient direction or translated action established.','No repaired legacy-code claim: original iteration 18 ZIP/code unavailable.']
    }

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--output',type=Path,default=None)
    args=parser.parse_args()
    result=analyze(args.root)
    out=args.output or args.root/'results/results.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False,sort_keys=True)+'\n',encoding='utf-8')
    p=result['HT9']['permutation']
    print(f"HT9: {p['nonincrease_assignments']}/{p['labeled_permutations']} assignments = {p['conditional_fraction']}; not a semantic probability.")
    print(f"Census: {result['census']['simple_occurrences']} simple occurrences; {result['census']['simple_document_records']} document records; 2 composite occurrences.")
    print('New independent confirmations in the focused audit:',result['new_independent_confirmations_in_focused_audit'])
    print('Wrote',out)

if __name__=='__main__':
    main()
