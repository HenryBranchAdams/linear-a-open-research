#!/usr/bin/env python3
"""Offline verification using independent DP and synthetic context controls.

A passing result concerns implementation and retained data, not linguistic truth.
"""
from __future__ import annotations
from pathlib import Path
from itertools import product
from math import comb
import argparse
import hashlib
import json
import subprocess
import sys
import analyze as a

ROOT=Path(__file__).resolve().parents[1]

def sha(path:Path)->str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(p:str):
    return json.loads((ROOT/p).read_text(encoding='utf-8'))

def independent_dp(x:tuple[str,...],y:tuple[str,...],costs:tuple[int,int,int])->tuple[int,int]:
    """Bottom-up edit distance plus optimal path count, no enumeration recursion."""
    sub,delete,insert=costs
    d=[[0]*(len(y)+1) for _ in range(len(x)+1)]
    c=[[0]*(len(y)+1) for _ in range(len(x)+1)]
    for i in range(len(x)+1): d[i][0]=i*delete;c[i][0]=1
    for j in range(len(y)+1): d[0][j]=j*insert;c[0][j]=1
    for i in range(1,len(x)+1):
        for j in range(1,len(y)+1):
            options=[(d[i-1][j-1]+(0 if x[i-1]==y[j-1] else sub),c[i-1][j-1]),
                     (d[i-1][j]+delete,c[i-1][j]),(d[i][j-1]+insert,c[i][j-1])]
            best=min(z[0] for z in options)
            d[i][j]=best;c[i][j]=sum(count for val,count in options if val==best)
    return d[-1][-1],c[-1][-1]

def main()->None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--rerun',action='store_true',help='Regenerate analysis and compare retained result bytes.')
    args=parser.parse_args()
    checks=[]
    def check(name:str,value:bool,detail:str='')->None:
        checks.append({'name':name,'passed':bool(value),'detail':detail})
        if not value: raise AssertionError(name+': '+detail)
    corpus=a.load_corpus()
    before=sha(ROOT/'data/discovery_snapshot.json')
    check('frozen_corpus_sha256',before==a.EXPECTED_SHA)
    check('corpus_record_count',len(corpus)==1721)
    check('transliterated_arrays_parallel',all(not r.get('transliteratedWords') or len(r['transliteratedWords'])==len(r.get('words') or []) for r in corpus.values()))
    check('raw_SYZa2_1_preserved',corpus['SYZa2']['transliteratedWords'][3]=='1' and corpus['SYZa2']['words'][3]=='𐄇')
    overlays=load('data/source_overlays.json')
    check('overlays_match_exact_raw_indices',all(corpus[x['record']]['transliteratedWords'][x['raw_index']]==x['raw_value'] for x in overlays))
    raw=a.lexical_view(corpus)
    v=a.lexical_view(corpus,True)
    expected_raw=sorted(rid for rid,r in corpus.items() if a.U in (r.get('transliteratedWords') or []))
    check('raw_exact_U_agrees_with_direct_array_membership',sorted(h['record'] for h in a.occurrences(raw,[a.U]))==expected_raw)
    check('raw_exact_U_four_records',len(expected_raw)==4)
    check('SYZa2_exact_U_added_only_by_named_split','SYZa2' not in expected_raw and any(h['record']=='SYZa2' for h in a.occurrences(v,[a.U])))
    check('PKZa27_restoration_not_eligible','PKZa27' not in [h['record'] for h in a.occurrences(v,[a.U],True)])
    check('TLZa1_not_completed','TLZa1' not in [h['record'] for h in a.occurrences(v,[a.U])])
    check('PKZa8_not_split_across_uncertainty','PKZa8' not in [h['record'] for h in a.occurrences(v,[a.U])])
    check('qualified_U_exact_records',sorted(h['record'] for h in a.occurrences(v,[a.U],True))==['KOZa1','SYZa2'])
    check('qualified_U_I_S_only_KO',[h['record'] for h in a.occurrences(v,[a.U,a.I,a.S],True)]==['KOZa1'])
    check('SYZa4_source_flag_kept',any(e['token']=='JA-I-NWA-ZA' and e['source_flags'] for e in v['SYZa4']))
    check('KO_uncertain_group_flag_does_not_erase_clear_local_tail',any(e['token']=='DU-*314-RE' and e['source_flags'] for e in v['KOZa1']) and len(a.occurrences(v,[a.U,a.I,a.S],True))==1)
    separate=a.lexical_view(corpus,True,aja_separate=True)
    check('AJA_spatial_branch_changes_right_flank',next(h for h in a.occurrences(v,['OLE']) if h['record']=='SYZa2')['right']=='A-JA' and next(h for h in a.occurrences(separate,['OLE']) if h['record']=='SYZa2')['right'] is None)
    check('no_real_two_flank_certificates',a.two_flank_pairs(v)==[] and a.two_flank_pairs(separate)==[])
    # Synthetic fixtures never enter research corpus or counts.
    synthetic={'CONTROL_SYLLABIC':{'transliteratedWords':[a.U,a.I,a.S],'words':['x','y','z']},
               'CONTROL_LOGOGRAM':{'transliteratedWords':[a.U,'OLE',a.S],'words':['x','o','z']}}
    sv=a.lexical_view(synthetic)
    check('positive_synthetic_two_flank_control',len(a.two_flank_pairs(sv))==1)
    sv['CONTROL_LOGOGRAM'][-1]['raw_damage']=True
    check('damaged_flank_rejects_synthetic_certificate',a.two_flank_pairs(sv)==[])
    endonly={'CONTROL_A':{'transliteratedWords':[a.U,a.I],'words':['x','y']},
             'CONTROL_B':{'transliteratedWords':[a.U,'OLE'],'words':['x','o']}}
    check('shared_unknown_ends_not_matching_flanks',a.two_flank_pairs(a.lexical_view(endonly))==[])
    check('no_synthetic_records_in_research_inputs',not any(k.startswith('CONTROL_') for k in corpus))
    # Delannoy closed form independently checks counts of ALL alignment paths.
    check('all_path_counts_match_closed_form',all(len(a.enumerate_alignments(['a']*m,['b']*n))==sum(comb(m,k)*comb(n,k)*2**k for k in range(min(m,n)+1)) for m in range(4) for n in range(4)))
    sequences=[p for n in range(4) for p in product(('x','y'),repeat=n)]
    costs=list(product((1,2,3),repeat=3))
    dp_cases=0
    for x in sequences:
        for y in sequences:
            paths=a.enumerate_alignments(x,y)
            for cost in costs:
                values=[a.alignment_cost(p,*cost) for p in paths]
                expected=(min(values),values.count(min(values)))
                if independent_dp(x,y,cost)!=expected:
                    raise AssertionError(f'DP disagrees for {x},{y},{cost}')
                dp_cases+=1
    check('independent_DP_matches_exhaustive_optima_and_counts',True,f'{dp_cases} sequence/cost cases; same agent, independently implemented algorithm.')
    align=load('results/alignment_sensitivity.json')
    check('serialized_has_13_paths_one_optimum',align['serialized']['all_alignment_count']==13 and align['serialized']['optimal_alignment_count']==1)
    check('serialized_optimum_also_equates_S_to_AJA',align['serialized']['optimal_alignments']==[[[a.I,'OLE'],[a.S,'A-JA']]])
    check('local_has_5_paths_two_optima',align['spatial_local']['all_alignment_count']==5 and align['spatial_local']['optimal_alignment_count']==2)
    check('local_ole_partner_set_is_I_or_S',align['spatial_local']['ole_partner_set']==[a.I,a.S])
    check('27_cost_cases_never_uniquely_select_I',len(align['positive_cost_grid_local'])==27 and all(x['ole_partner_set']!=[a.I] for x in align['positive_cost_grid_local']))
    branches=load('results/model_comparison.json')['branches']
    check('eight_unique_source_branches',len(branches)==8 and len({(x['first_sign_branch'],x['second_sign_branch'],x['AJA_branch']) for x in branches})==8)
    check('strict_substitution_prediction_fails_only_as_stipulated',all(not x['strict_prediction_matches'] for x in branches))
    summary=load('results/summary.json')
    check('source_informed_integer_quarantine_is_explicit',summary['SYZa2_raw_integer_count']==1 and summary['SYZa2_source_informed_integer_count']==0 and len(load('results/corpus_census.json')['SYZa2_numeric_raw'])==1)
    prior=load('history/prior_registers/claims.json')['claims']
    current=load('registry/claims.json')['claims']
    check('all_59_prior_claim_records_unchanged',len(prior)==59 and current[:59]==prior)
    check('three_new_claim_ids_unique',len(current)==62 and len({r['id'] for r in current})==62 and {x['id'] for x in current[59:]}=={'LA-032-001','LA-032-002','LA-032-003'})
    pexp=load('history/prior_registers/experiments.json');exp=load('registry/experiments.json')
    check('15_prior_experiments_unchanged_plus_R32',len(pexp)==15 and exp[:15]==pexp and len(exp)==16 and exp[-1]['id']=='R32')
    sources=load('registry/sources.json');psources=load('history/prior_registers/sources.json')
    check('prior_source_records_preserved',sources[:len(psources)]==psources and len({s['id'] for s in sources})==len(sources))
    check('new_claim_evidence_paths_exist',all((ROOT/r['evidence_path']).is_file() for r in current[59:]))
    check('failed_original_access_not_mislabeled_read',all(('NOT' in s['access'] or 'not' in s['access']) for s in load('sources/SOURCE_LEDGER.json') if s['id'] in ('R32-S4','R32-S5')))
    check('prior_archive_present',(ROOT/'history/Linear_A_Research_Iterations_22_31.zip').is_file())
    result_names=['corpus_census.json','two_flank_diagnostic.json','alignment_sensitivity.json','model_comparison.json','summary.json']
    saved={n:sha(ROOT/'results'/n) for n in result_names}
    if args.rerun:
        subprocess.run([sys.executable,str(ROOT/'code/analyze.py')],check=True,capture_output=True,text=True)
    check('analysis_results_exactly_reproduced',saved=={n:sha(ROOT/'results'/n) for n in result_names},'Fresh rerun performed.' if args.rerun else 'No rerun requested; retained bytes unchanged.')
    check('raw_corpus_unchanged_after_all_tests',sha(ROOT/'data/discovery_snapshot.json')==before)
    outcome={'iteration':32,'status':'passed','check_count':len(checks),'checks':checks,
             'independent_DP_cases':dp_cases,'scope':'Implementation, source-overlay handling, explicit model calculations and append-only provenance; not source-reading or decipherment certification.',
             'review_independence':'One research agent; the DP cross-check uses an independently implemented algorithm, not a second human/agent review.'}
    (ROOT/'results/validation.json').write_text(json.dumps(outcome,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in outcome.items() if k!='checks'},indent=2))
if __name__=='__main__':
    main()
