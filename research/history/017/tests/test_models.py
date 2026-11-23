from copy import deepcopy
from pathlib import Path
import json
import unittest
from analysis.ht118_models import analyze, blocks, scope_search, validate
from analysis.ht34_state import interpret
from historical.derive_original_extracted import derive
ROOT=Path(__file__).resolve().parents[1]

class HT118Tests(unittest.TestCase):
    def setUp(self):
        self.e=json.loads((ROOT/'data/evidence.json').read_text())
        self.h=self.e['ht118']; self.r=analyze(self.h)
    def test_main_total_includes_unpaired_row(self):
        self.assertEqual(self.r['main_sum'],35); self.assertEqual(self.r['main_minus_written_total'],5)
    def test_KI_sum_only_recorded_values(self):
        self.assertEqual(self.r['recorded_KI_sum'],15)
    def test_missing_KI_not_imputed(self):
        self.assertIsNone(self.h['rows'][3]['ki']); self.assertEqual(self.r['not_recorded_KI_labels'],['RI-RU-MA'])
    def test_break_preserved(self):
        self.assertEqual(self.r['edited_final_KI']['notation'],'15[')
        self.assertTrue(self.r['edited_final_KI']['trailing_break'])
        self.assertFalse(self.r['edited_final_KI']['numeric_completion_secure'])
    def test_all_sixteen_subsets_checked(self):
        self.assertEqual(self.r['subset_search']['case_count'],16)
        self.assertEqual(self.r['subset_search']['matches'],[])
    def test_all_27_signed_blocks_checked(self):
        s=self.r['signed_block_search']; self.assertEqual(s['case_count'],27)
        self.assertEqual([x['coefficients'] for x in s['matches']],[[1,1,-1]])
    def test_exactly_one_of_twelve_scope_models(self):
        s=self.r['scope_search']; self.assertEqual(s['case_count'],12)
        self.assertEqual([(x['alpha'],x['beta'],x['c']) for x in s['matches']],[(1,0,-1)])
    def test_scope_consistent_models_do_not_balance(self):
        cases=self.r['scope_search']['cases']
        self.assertFalse(any(x['all_constraints_satisfied'] for x in cases if x['alpha']==x['beta']))
    def test_outflow_KI_zero_is_derived_not_observed(self):
        self.assertEqual(self.r['scope_search']['matches'][0]['implied_KI_in_unpaired_flow'],0)
        self.assertIsNone(self.h['rows'][3]['ki'])
    def test_final_KI_16_breaks_restricted_model(self):
        self.assertEqual(self.r['hypothetical_final_KI_16']['matches'],[])
    def test_changed_main_quantity_changes_discrepancy(self):
        h=deepcopy(self.h); h['rows'][0]['main']=16
        self.assertEqual(analyze(h)['main_minus_written_total'],6)
    def test_changed_KI_changes_subtotal(self):
        h=deepcopy(self.h); h['rows'][2]['ki']=2
        self.assertFalse(analyze(h)['KI_sum_equals_edited_endpoint'])
    def test_four_single_cell_numeric_sensitivities(self):
        s=self.r['single_cell_sensitivity']['admissible_changes']
        self.assertEqual({(x['field'],x['new']) for x in s},
                         {('MA-DI.main',10),('QA-QA-RU.main',1),('RI-RU-MA.main',5),('KU-RO',35)})
    def test_negative_repair_excluded(self):
        self.assertFalse(any(x['new']<0 for x in self.r['single_cell_sensitivity']['admissible_changes']))
    def test_round_fives_survive_all_repairs(self):
        self.assertTrue(all(x['all_row_main_plus_KI_multiples_of_five'] for x in self.r['single_cell_sensitivity']['admissible_changes']))
    def test_inclusive_constraint_leaves_three_repairs(self):
        self.assertEqual(sum(x['KI_can_be_subset_of_row_main'] for x in self.r['single_cell_sensitivity']['admissible_changes']),3)
    def test_one_of_six_rearrangements_is_descriptive(self):
        p=self.r['permutation_diagnostic']; self.assertEqual((p['matches'],p['case_count']),(1,6))
    def test_relaxing_row_uniformity_produces_two_other_fits(self):
        a=self.r['heterogeneous_row_stress_test']
        self.assertEqual(a['case_count'],27)
        self.assertEqual([x['KI_coefficients'] for x in a['matches']],[[-1,1,1],[0,-1,-1]])
    def test_scope_consistent_with_hypothetical_other_endpoint_not_universally_excluded(self):
        a=scope_search(self.h,final_ki=20)
        self.assertEqual([(x['alpha'],x['beta'],x['c']) for x in a['matches']],[(1,1,1)])
        # 20 is only a synthetic stress input, NOT an epigraphic restoration.
    def test_base_data_not_changed_by_analysis(self):
        before=deepcopy(self.h); analyze(self.h); self.assertEqual(before,self.h)
    def test_renaming_labels_does_not_change_numeric_result(self):
        h=deepcopy(self.h)
        for i,row in enumerate(h['rows']): row['label']=f'NEUTRAL_{i}'
        s=analyze(h)
        self.assertEqual(s['signed_block_search']['matches'],self.r['signed_block_search']['matches'])
        self.assertEqual(s['scope_search']['matches'],self.r['scope_search']['matches'])
    def test_invalid_negative_quantity_rejected(self):
        h=deepcopy(self.h); h['rows'][0]['main']=-1
        with self.assertRaises(ValueError): analyze(h)
    def test_boolean_not_a_number(self):
        h=deepcopy(self.h); h['rows'][0]['main']=True
        with self.assertRaises(ValueError): analyze(h)
    def test_null_requires_explicit_state(self):
        h=deepcopy(self.h); h['rows'][3]['ki_record_state']='present'
        with self.assertRaises(ValueError): validate(h)
    def test_duplicate_labels_rejected(self):
        h=deepcopy(self.h); h['rows'][0]['label']=h['rows'][1]['label']
        with self.assertRaises(ValueError): analyze(h)
    def test_two_unpaired_rows_rejected_by_bounded_grammar(self):
        h=deepcopy(self.h); h['rows'][0]['ki']=None; h['rows'][0]['ki_record_state']='not_recorded'
        with self.assertRaises(ValueError): blocks(h)

class HT34Tests(unittest.TestCase):
    def setUp(self):
        self.e=json.loads((ROOT/'data/evidence.json').read_text()); self.h=self.e['ht34']
    def written(self):
        h=deepcopy(self.h); next(x for x in h['critical_sequence'] if x['token']=='7')['status']='written_current'; return h
    def test_erased_associated_30_closes_conditionally(self):
        r=interpret(self.h,association='yes',shared_scope=True)
        self.assertEqual(r['current_KI_RO_candidates'],[30]); self.assertTrue(r['current_closes'])
    def test_status_mutation_now_affects_quantity_and_closure(self):
        r=interpret(self.written(),association='yes',shared_scope=True)
        self.assertEqual(r['current_KI_RO_candidates'],[37]); self.assertFalse(r['current_closes'])
    def test_written_unassociated_not_added(self):
        r=interpret(self.written(),association='no',shared_scope=True)
        self.assertEqual(r['current_KI_RO_candidates'],[30]); self.assertTrue(r['current_closes'])
    def test_written_unknown_association_is_unresolved(self):
        r=interpret(self.written(),shared_scope=True)
        self.assertEqual(r['current_KI_RO_candidates'],[30,37]); self.assertIsNone(r['current_closes'])
    def test_scope_unconfirmed_not_certified(self):
        r=interpret(self.h); self.assertIsNone(r['current_closes'])
        self.assertEqual(r['closure_verdict'],'conditional_on_unconfirmed_common_scope')
    def test_disjoint_scope_not_a_closure(self):
        self.assertEqual(interpret(self.h,shared_scope=False)['closure_verdict'],'not_applicable_without_common_scope')
    def test_unknown_status_retains_both_candidates(self):
        h=deepcopy(self.h); h['critical_sequence'][3]['status']='unknown'
        self.assertEqual(interpret(h,association='yes',shared_scope=True)['current_KI_RO_candidates'],[30,37])
    def test_invalid_status_rejected(self):
        h=deepcopy(self.h); h['critical_sequence'][3]['status']='guess'
        with self.assertRaises(ValueError): interpret(h)
    def test_token_order_does_not_drive_replacement(self):
        h=deepcopy(self.h); h['critical_sequence'].reverse()
        self.assertEqual(interpret(h),interpret(self.h))
    def test_changed_base_quantity_breaks_closure(self):
        h=deepcopy(self.h); h['critical_sequence'][2]['quantity']=31
        self.assertFalse(interpret(h,shared_scope=True)['current_closes'])
    def test_invalid_association_rejected(self):
        with self.assertRaises(ValueError): interpret(self.h,association='probable')
    def test_original_defect_reproduced(self):
        fixture={'ht34':deepcopy(self.h),'ht118':{'ki_subtotal':{'components':[10,4,1],'written_total':15},'participant_anchor':{'classification':'masculine personal name'}}}
        changed=deepcopy(fixture); changed['ht34']=self.written()
        self.assertEqual(derive(fixture),derive(changed))

class ControlTests(unittest.TestCase):
    def test_two_distinct_one_entries_satisfy_same_symbolic_equation(self):
        e=json.loads((ROOT/'data/evidence.json').read_text())
        c=next(x for x in e['same_hand_controls'] if x['document']=='HT 103')
        matches=[]
        for row in c['possible_subtrahends']:
            residual=[a-b for a,b in zip(c['symbolic_local_start'],row['value'])]
            if residual==c['symbolic_local_end']: matches.append(row['label'])
        self.assertEqual(matches,['DA-KU-NA','DA-KU-SE-NE'])

if __name__=='__main__': unittest.main()
