#!/usr/bin/env python3
"""Run all local calculations. Python 3.10+, standard library only."""
from pathlib import Path
from copy import deepcopy
import json
from analysis.ht118_models import analyze
from analysis.ht34_state import interpret
from historical.derive_original_extracted import derive
ROOT=Path(__file__).resolve().parent

def write(name,obj):
    (ROOT/'results'/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def main():
    e=json.loads((ROOT/'data/evidence.json').read_text(encoding='utf-8'))
    result=analyze(e['ht118']); write('ht118.json',result)
    legacy={'ht34':deepcopy(e['ht34']),'ht118':{
        'ki_subtotal':{'components':[10,4,1],'written_total':15},
        'main_total':{'components':[15,6,4,10],'written_kuro':30},
        'participant_anchor':{'classification':'masculine personal name'}}}
    mutated=deepcopy(legacy); mutated['ht34']['critical_sequence'][3]['status']='written_current'
    baseline=derive(legacy); old_mutated=derive(mutated)
    fixed_base=interpret(e['ht34'],association='yes',shared_scope=True)
    fixed_mut=interpret(mutated['ht34'],association='yes',shared_scope=True)
    old_main_mut=deepcopy(legacy); old_main_mut['ht118']['main_total']['components'][0]=16
    state={
      'historical_function_access':'Function transcribed from retrieved text, not an authenticated raw script or complete historical test-suite rerun.',
      'old_baseline':baseline,'old_status_mutation':old_mutated,
      'old_status_mutation_is_identical':baseline==old_mutated,
      'old_main_quantity_mutation_is_identical':baseline==derive(old_main_mut),
      'replacement_erased_associated':fixed_base,'replacement_written_associated':fixed_mut,
      'replacement_written_unassociated':interpret(mutated['ht34'],association='no',shared_scope=True),
      'replacement_written_association_unknown':interpret(mutated['ht34'],shared_scope=True),
      'replacement_default_unconfirmed_scope':interpret(e['ht34'])}
    write('source_state_regression.json',state)
    c=next(x for x in e['same_hand_controls'] if x['document']=='HT 103')
    symbolic=[]
    for row in c['possible_subtrahends']:
        residual=[a-b for a,b in zip(c['symbolic_local_start'],row['value'])]
        symbolic.append({'subtracted_label':row['label'],'residual_coefficients':residual,
                         'matches_KI_RA':residual==c['symbolic_local_end']})
    write('same_hand_controls.json',{'other_objects_screened':3,'object_ids':['HT 26','HT 82','HT 103'],
          'assignment_status':'Inherited scribal classifications, not re-certified palaeography',
          'matching_complete_repeated_KI_KURO_templates_in_retrieved_text':0,
          'HT103_symbolic_local_candidates':symbolic,
          'limits':'No corpus-wide absence claim and no full HT103 account interpretation.'})
    summary={'main_sum':result['main_sum'],'written_KURO':e['ht118']['totals']['kuro'],
             'recorded_KI_sum':result['recorded_KI_sum'],'main_subset_matches':len(result['subset_search']['matches']),
             'signed_block_matches':result['signed_block_search']['matches'],
             'scope_matches':result['scope_search']['matches'],
             'one_cell_sensitivity_cases':len(result['single_cell_sensitivity']['admissible_changes']),
             'old_status_mutation_ignored':state['old_status_mutation_is_identical'],
             'new_status_mutation_changes_current_quantity':fixed_base['current_KI_RO_candidates']!=fixed_mut['current_KI_RO_candidates']}
    write('summary.json',summary)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':
    main()
