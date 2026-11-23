from __future__ import annotations
import copy
import json
from pathlib import Path
import unittest
from analyse import labels,fragment_match,exact_embedded_base,run

class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((Path(__file__).parent/'evidence.json').read_text())
        cls.result=run(cls.data)
    def test_unknown_boundary_admits_longer_word(self):
        r=self.data['fragments'][0]
        self.assertIsNotNone(fragment_match(r,('TA','I','*123')))
    def test_left_boundary_excludes_missing_prefix(self):
        r={**self.data['fragments'][0],'left_complete':True}
        self.assertIsNone(fragment_match(r,('TA','I','*123')))
    def test_standalone_sign_survives_both_boundary_cases(self):
        for left in (False,True):
            self.assertIsNotNone(fragment_match({**self.data['fragments'][0],'left_complete':left},('*123',)))
    def test_wrong_ending_rejected(self):
        self.assertIsNone(fragment_match(self.data['fragments'][0],('TA','I','*301')))
    def test_right_boundary_excludes_extra_suffix(self):
        self.assertIsNone(fragment_match(self.data['fragments'][0],('*123','JA')))
    def test_restored_observation_not_counted_as_preserved(self):
        r=copy.deepcopy(self.data['fragments'][0]);r['signs'][0]['status']='R'
        with self.assertRaises(ValueError): fragment_match(r,('*123',))
    def test_doubtful_occurrence_excluded(self):
        self.assertEqual(len(self.result['scope']['excluded_occurrences']),1)
    def test_AP2_four_preserved_signs_match(self):
        match=self.result['AP2_exact_base_match'][0]
        self.assertEqual(match['base'],['KU','PA3','NA','TU'])
        self.assertEqual([s['sign'] for s in match['following_visible_signs']],['NA','TE'])
        self.assertFalse(match['established_suffix'])
    def test_doubtful_inside_base_would_block_match(self):
        r=copy.deepcopy(self.data['fragments'][1]);r['signs'][1]['status']='D'
        self.assertEqual(exact_embedded_base(r,('KU','PA3','NA','TU')),[])
    def test_linearB_comparison_is_not_exact_identity(self):
        self.assertEqual(len(self.result['Linear_B_parallel_label_differences']),2)
    def test_roles_remain_underdetermined(self):
        self.assertEqual(len(self.result['semantic_countermodels']['surviving_models_under_grants']),4)
    def test_source_evidence_does_not_fix_exact_action(self):
        remaining=self.result['semantic_countermodels']['additional_evidence_sensitivity']['X_independently_identified_as_source']
        self.assertEqual(remaining,['GIVE','CONSECRATE'])
    def test_missing_provenance_rejected(self):
        d=copy.deepcopy(self.data);d['lexical_occurrences'][0]['source']='NONEXISTENT'
        with self.assertRaises(ValueError):run(d)
    def test_nonempty_sign_sequence_required(self):
        with self.assertRaises(ValueError):labels({'signs':[]})
    def test_actual_translation_not_claimed(self):
        self.assertFalse(self.result['verdict']['new_English_sentence_deciphered'])
        self.assertFalse(self.result['verdict']['restoration_established'])

if __name__=='__main__': unittest.main(verbosity=2)
