import json
from fractions import Fraction
from pathlib import Path
import unittest
import analyse as a
DATA=json.loads((Path(__file__).parent/'evidence.json').read_text())

class Boundaries(unittest.TestCase):
    def setUp(self): self.f=DATA['io16_fragment']
    def test_standalone(self): self.assertIsNotNone(a.match(self.f,('*123',)))
    def test_new_rival(self): self.assertEqual(a.match(self.f,('TE','*123'))['lost_prefix'],['TE'])
    def test_old_candidate(self): self.assertEqual(a.match(self.f,('TA','I','*123'))['lost_prefix'],['TA','I'])
    def test_internal_sign_cannot_match(self): self.assertIsNone(a.match(self.f,('A','*123','TE')))
    def test_second_internal_control(self): self.assertIsNone(a.match(self.f,('DU','*123','A')))
    def test_missing_preceding_divider_is_not_a_divider(self): self.assertIsNotNone(a.match(self.f,('TE','*123')))
    def test_observed_divider_rules_out_longer_word(self): self.assertIsNone(a.match({**self.f,'left_complete':True},('TE','*123')))
    def test_one_sign_capacity_rejects_two_sign_prefix(self): self.assertIsNone(a.match(self.f,('TA','I','*123'),1))
    def test_one_sign_capacity_allows_one_sign(self): self.assertIsNotNone(a.match(self.f,('TE','*123'),1))
    def test_doubtful_sign_not_promoted(self):
        with self.assertRaises(ValueError): a.preserved({'signs':[{'sign':'A','status':'D'}]})
    def test_restoration_not_promoted(self):
        with self.assertRaises(ValueError): a.preserved({'signs':[{'sign':'A','status':'R'}]})
    def test_unknown_status_rejected(self):
        with self.assertRaises(ValueError): a.preserved({'signs':[{'sign':'A','status':'X'}]})
    def test_source_specific_alias(self): self.assertEqual(a.source_alias('A-AROM-TE','EXPLORER'),('A','*123','TE'))
    def test_no_global_arom_alias(self):
        with self.assertRaises(ValueError): a.source_alias('AROM','OTHER')

class OrderAudit(unittest.TestCase):
    def test_all_three_label_orders_fit(self): self.assertEqual(a.enumerate_orders(3)['accepted_permutations'],6)
    def test_four_label_order_is_informative(self): self.assertEqual(a.enumerate_orders(4)['accepted_fraction'],'1/3')
    def test_five_label_order(self): self.assertEqual(a.enumerate_orders(5)['accepted_fraction'],'1/12')
    def test_both_directions(self):
        self.assertIn(1,a.cyclic_directions([2,4,6],list(range(1,8))))
        self.assertIn(-1,a.cyclic_directions([6,4,2],list(range(1,8))))
    def test_bad_four_label_permutation(self): self.assertFalse(a.cyclic_directions([0,2,1,3],[0,1,2,3]))
    def test_two_label_return(self): self.assertEqual(a.cyclic_directions([2,1,2],list(range(1,20))),[1,-1])
    def test_no_multiple_circuits(self): self.assertFalse(a.cyclic_directions([1,2,3,1,2],list(range(1,5))))
    def test_unknown_label(self):
        with self.assertRaises(ValueError): a.cyclic_directions([99],[1,2,3])

class AccountsAndIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=a.run(DATA)
    def test_two_complete_multisign_candidates(self): self.assertEqual(len(self.r['fragment']['attested_multisign_completions']),2)
    def test_strict_exclusions_retained(self): self.assertEqual(len(self.r['scope']['excluded']),2)
    def test_only_three_additional_order_rows_discriminate(self): self.assertEqual(self.r['order_audit']['additional_rows_discriminating'],3)
    def test_HT9b_uncertainty_changes_test(self): self.assertEqual(self.r['order_audit']['HT9b_full_preservation_sensitivity']['retained_selected_groups'],[])
    def test_fraction_not_erased(self): self.assertEqual(self.r['accounts']['ZA15_residual'],'1/2')
    def test_exact_last_group_total(self): self.assertEqual(self.r['accounts']['ZA15_last_four_sum'],'17')
    def test_simple_settlement_fails_both_directions(self):
        self.assertFalse(self.r['accounts']['simple_settlement_ZA15_against_ZA4_survives'])
        self.assertFalse(self.r['accounts']['simple_settlement_ZA4_against_ZA15_survives'])
    def test_symmetry_demonstrated(self): self.assertTrue(self.r['accounts']['direction_symmetry']['observations_identical_when_direction_unobserved'])
    def test_one_group_two_seals(self): self.assertFalse(self.r['roundels']['one_written_group_one_seal_design_model_survives'])
    def test_personal_name_not_falsified(self): self.assertFalse(self.r['roundels']['personal_name_ruled_out'])
    def test_impression_control(self): self.assertTrue(self.r['roundels']['museum_impressions_match_written_quantity'])
    def test_no_decipherment_claim(self): self.assertFalse(self.r['verdict']['new_English_sentence_deciphered'])
    def test_no_full_corpus_claim(self): self.assertFalse(self.r['scope']['full_corpus_run'])

if __name__=='__main__': unittest.main(verbosity=2)
