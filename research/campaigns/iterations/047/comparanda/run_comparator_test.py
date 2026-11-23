#!/usr/bin/env python3
"""Finite constraint and semantic-ablation test; standard library only.

No null in the source fixture is automatically interpreted as zero or one.
The two missing-entry-to-zero rules below are named model assumptions.
This is not a blind predictive evaluation: the analyst knows the literature.
"""
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / 'comparator_inputs.json'

def run():
    data = json.loads(INPUT.read_text())
    obs = data['observations']
    assessment = obs['line1_written_amounts']
    observed_delivery = obs['line2_written_amounts']
    exemption_observed = obs['line3_written_amounts']
    exemption = [0 if v is None else v for v in exemption_observed]
    # Explicit model rule: unlisted exemptions count zero only within this model.
    net = [a-e for a,e in zip(assessment, exemption)]
    outstanding_exhaustive_model = [2,0,0,0,0,0]
    reconstructed = [n-r for n,r in zip(net,outstanding_exhaustive_model)]
    assert reconstructed[0] == observed_delivery[0] == 21
    assert all(a == p+e+r for a,p,e,r in zip(assessment,reconstructed,exemption,outstanding_exhaustive_model))

    candidates = {}
    for policy,value in [('unwritten_is_zero',0),('unwritten_is_one',1),('recover_net_assessment',None)]:
        amounts = [x if x is not None else (net[i] if value is None else value)
                   for i,x in enumerate(observed_delivery)]
        residual = [a-e-x for a,e,x in zip(assessment,exemption,amounts)]
        candidates[policy] = {
          'line2_candidate_amounts': amounts,
          'implied_outstanding_amounts': residual,
          'nonnegative_accounting_feasible': all(r>=0 for r in residual),
          'fits_if_outstanding_entries_exhaustive': residual == outstanding_exhaustive_model
        }

    ranges = [{'commodity':data['columns'][i], 'line2_min':0, 'line2_max':net[i],
               'integer_assignments':net[i]+1}
              for i,x in enumerate(observed_delivery) if x is None]
    # One independent delivery/remaining split per commodity, conditional on
    # the shared-scope equation and exhaustive exemption-list assumption.
    assignments = math.prod(x['integer_assignments'] for x in ranges)

    semantic_models = [
      {'name':'delivery_after_exemption','line1':'gross assessment','line2':'delivered',
       'line3':'exempted','marker_o':'still owed','line2_values':reconstructed,
       'counterpart_values':outstanding_exhaustive_model},
      {'name':'allocation_after_reservation','line1':'available stock','line2':'allocated',
       'line3':'reserved','marker_o':'unallocated','line2_values':reconstructed,
       'counterpart_values':outstanding_exhaustive_model},
      {'name':'remaining_due_after_payment','line1':'gross assessment','line2':'still owed',
       'line3':'exempted','marker_o':'already delivered',
       'line2_values':[21,0,0,0,0,0],
       'counterpart_values':[2,23,7,10,5,490]}
    ]
    for model in semantic_models:
        x=model['line2_values']
        r=model['counterpart_values']
        model['fits_written_numerals']=(
            all(v is None or v==x[i] for i,v in enumerate(observed_delivery))
            and r[0]==obs['line2_additional_marker']['written_amount']
            and all(a==xx+ee+rr for a,xx,ee,rr in zip(assessment,x,exemption,r))
            and all(v>=0 for v in x+r)
        )
        # This comparison applies source-derived semantic labels, not a
        # statistical prediction or numerical inference of word meanings.
        model['survives_revealed_labels']=(
            model['line2']=='delivered' and model['line3']=='exempted'
            and model['marker_o']=='still owed'
        )
    assert all(m['fits_written_numerals'] for m in semantic_models)
    results = {
      'object':data['object'],
      'blinding_status':data['blinding_status'],
      'observed_nulls_preserved':obs,
      'standard_reconstruction':{
         'net_assessment':net,'line2_amounts':reconstructed,
         'unwritten_slot_amounts':reconstructed[1:],
         'outstanding':outstanding_exhaustive_model,
         'assumptions':data['assumptions_for_standard_reconstruction']},
      'universal_value_tests':candidates,
      'without_exhaustive_outstanding_assumption':{
         'ranges':ranges,'joint_integer_assignments':assignments,
         'all_zero_model_feasible':True,'all_one_model_feasible':True,
         'noninteger_units_note':'If quantities may vary continuously, the solution space is infinite; this integer count is specimen-specific.'},
      'with_semantic_labels_masked':semantic_models,
      'reveal_result':'Published lexical readings reject the allocation and remaining-due labelings; arithmetic alone does not.',
      'meaning_limit':'The positive values in unwritten delivery slots are compatible with zero remaining. They are not zero deliveries, and omission alone does not establish exemption or fulfillment.'
    }
    (ROOT/'results').mkdir(exist_ok=True)
    out=ROOT/'results'/'comparator_results.json'
    out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'output':str(out),'reconstructed_unwritten':reconstructed[1:],
                      'assignments_without_exhaustive_debt':assignments,
                      'masked_semantic_models':len(semantic_models)},indent=2))

if __name__ == '__main__': run()
