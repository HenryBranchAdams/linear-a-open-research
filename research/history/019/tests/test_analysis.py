from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'analysis'))
from run_analysis import analyze, current_quantity, closure, comparison_screen, request_matches, ht8_identity, conditional_permutation

class Iteration19Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=analyze(ROOT)
        cls.e=json.loads((ROOT/'inputs/evidence.json').read_text())
        cls.a=json.loads((ROOT/'inputs/access_events.json').read_text())
    def test_01_census_simple_count(self): self.assertEqual(self.r['census']['simple_occurrences'],41)
    def test_02_census_document_count(self): self.assertEqual(self.r['census']['simple_document_records'],33)
    def test_03_composites_separate(self):
        self.assertEqual(self.r['census']['composite_occurrences'],2)
        self.assertEqual(self.r['census']['combined_document_records'],34)
    def test_04_site_counts(self): self.assertEqual(self.r['census']['simple_site_counts'],{'Haghia Triada':32,'Phaistos':5,'Knossos':2,'Arkhanes':1,'Syme':1})
    def test_05_occurrence_keys_unique(self):
        rows=json.loads((ROOT/'inputs/census_simple_ab56.json').read_text())['rows']
        self.assertEqual(len({(r['document_record'],r['occurrence_id']) for r in rows}),41)
    def test_06_incomplete_function_audit_not_complete(self): self.assertFalse(self.r['census']['all_functions_audited'])
    def test_07_ht9_declines_ties(self):
        self.assertEqual(self.r['HT9']['declines'],4);self.assertEqual(self.r['HT9']['ties'],2);self.assertEqual(self.r['HT9']['increases'],0)
    def test_08_ht9_totals(self):
        self.assertEqual(self.r['HT9']['front_entry_sum'],'31');self.assertEqual(self.r['HT9']['back_entry_sum'],'24')
    def test_09_front_total_discrepancy_preserved(self): self.assertEqual(self.r['HT9']['front_total_minus_entries'],'3/4')
    def test_10_entry_and_written_differences_not_conflated(self):
        self.assertEqual(self.r['HT9']['entry_sum_difference'],'7');self.assertEqual(self.r['HT9']['written_total_difference'],'31/4')
    def test_11_exact_permutation(self):
        p=self.r['HT9']['permutation'];self.assertEqual((p['nonincrease_assignments'],p['labeled_permutations'],p['conditional_fraction']),(12,720,'1/60'))
    def test_12_duplicates_do_not_change_fraction(self):
        p=self.r['HT9']['permutation'];self.assertEqual(F(p['distinct_nonincrease_assignments'],p['distinct_quantity_assignments']),F(1,60))
    def test_13_violation_histogram(self): self.assertEqual(self.r['HT9']['permutation']['violation_histogram'],{'0':12,'1':204,'2':396,'3':108})
    def test_14_all_leave_one_out_runs(self):
        self.assertEqual([r['conditional_fraction'] for r in self.r['HT9']['leave_one_pair_out']],['1/20','1/10','1/30','1/30','1/30','1/20'])
    def test_15_reading_variant_separate(self):
        p=self.r['HT9']['alternative_A_SI_as_A_RU'];self.assertEqual((p['nonincrease_assignments'],p['labeled_permutations'],p['conditional_fraction']),(36,5040,'1/140'))
    def test_16_uniform_scale_rejected(self): self.assertFalse(self.r['HT9']['uniform_scale_exists'])
    def test_17_constant_deduction_rejected(self): self.assertFalse(self.r['HT9']['constant_deduction_exists'])
    def test_18_correction_quantity_actually_matters(self):
        c=self.r['HT9']['correction_candidates'];self.assertEqual(c[0]['subtraction_residual'],'0');self.assertEqual(c[1]['subtraction_residual'],'-1/2')
    def test_19_erased_strokes_excluded(self): self.assertEqual(current_quantity('30','7','erased',None),F(30))
    def test_20_active_associated_strokes_change_arithmetic(self):
        k=current_quantity('30','7','written',True);self.assertEqual(k,F(37));self.assertEqual(closure('100','70',k),F(-7))
    def test_21_unassociated_strokes_not_forced_into_total(self): self.assertEqual(current_quantity('30','7','written',False),F(30))
    def test_22_unknown_association_is_indeterminate(self): self.assertIsNone(current_quantity('30','7','written',None))
    def test_23_unknown_erasure_is_indeterminate(self): self.assertIsNone(current_quantity('30','7','unknown',True))
    def test_24_indeterminate_not_zero_closure(self): self.assertIsNone(closure('100','70',None))
    def test_25_bad_source_state_rejected(self):
        with self.assertRaises(ValueError):current_quantity('30','7','invented',True)
    def screen(self,**overrides):
        d=dict(reference='100',candidate='70',reference_origin='separately_written',scope='same_account_supported',same_commodity=True,standalone=True)
        d.update(overrides);return comparison_screen(**d)
    def test_26_circular_reference_excluded(self): self.assertFalse(self.screen(reference_origin='computed_from_candidate_plus_residual')['eligible'])
    def test_27_scope_switch_changes_eligibility(self):
        self.assertTrue(self.screen()['eligible']);self.assertFalse(self.screen(scope='unresolved')['eligible'])
    def test_28_commodity_switch_changes_eligibility(self): self.assertFalse(self.screen(same_commodity=False)['eligible'])
    def test_29_missing_quantity_not_zero(self):
        r=self.screen(candidate=None);self.assertFalse(r['eligible']);self.assertIsNone(r['candidate_le_reference'])
    def test_30_broken_quantity_excluded(self):self.assertFalse(self.screen(exact_candidate=False)['eligible'])
    def test_31_word_internal_not_operator(self):self.assertFalse(self.screen(standalone=False)['eligible'])
    def test_32_exposed_case_not_new_confirmation(self):self.assertFalse(self.screen()['new_independent_confirmation'])
    def test_33_genuine_numeric_violation_detected(self):
        r=self.screen(candidate='101');self.assertTrue(r['eligible']);self.assertFalse(r['candidate_le_reference'])
    def test_34_segmentation_changes_ht8_result(self):
        self.assertEqual(ht8_identity(self.e['ht8'],'separate_marker')['residual'],'0');self.assertIsNone(ht8_identity(self.e['ht8'],'word_group')['residual'])
    def test_35_ht103_preserves_unselected_rows(self):
        self.assertEqual(self.r['HT103']['all_post_heading_entries_sum'],'27');self.assertEqual(self.r['HT103']['heading_minus_flat_entries'],'13')
    def test_36_kira_not_kiro(self):self.assertFalse(self.r['HT103']['KIRA_equals_KIRO_sign_sequence'])
    def test_37_kira_position_is_not_semantics(self):
        self.assertFalse(self.r['KI_RA']['strict_postposed_only_rule_survives']);self.assertFalse(self.r['KI_RA']['residual_semantics_disproved'])
    def test_38_countermodels_observationally_equivalent(self):
        predictions=[m['numerical_predictions'] for m in self.r['HT34']['countermodels']];self.assertTrue(all(p==predictions[0] for p in predictions))
    def test_39_query_cache_mismatch_rejected(self):
        x=self.a['query_cache_event'];self.assertFalse(request_matches(x['requested_url'],x['resolved_url']))
    def test_40_identical_query_accepted(self):
        x=self.a['query_cache_event']['requested_url'];self.assertTrue(request_matches(x,x))
    def test_41_new_confirmation_count(self):self.assertEqual(self.r['new_independent_confirmations_in_focused_audit'],0)
    def test_42_permutation_input_guard(self):
        with self.assertRaises(ValueError):conditional_permutation([F(1)],[])
    def test_43_deterministic_analysis(self):self.assertEqual(analyze(ROOT),self.r)

if __name__=='__main__':unittest.main()
