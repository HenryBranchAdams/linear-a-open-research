"""Software checks, not validation that a proposed ancient translation is correct."""
import json
import unittest
from pathlib import Path
from analyse import run, shared_frame, edit_distance

class TestAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=run(json.loads(Path(__file__).with_name('evidence.json').read_text()))
    def test_residuals_kept(self):
        d={x['id']:x for x in self.result['arithmetic']}
        self.assertEqual(d['HT94a_mixed_personnel_categories']['computed_minus_written'],'1')
        self.assertEqual(d['HT13_literal_damaged_reading']['computed_minus_written'],'1/2')
    def test_scope(self):
        d={x['id']:x for x in self.result['arithmetic']}
        self.assertTrue(d['HT122_include_postsubtotal_entry']['matches_under_stated_readings'])
        self.assertFalse(d['HT122_omit_postsubtotal_entry']['matches_under_stated_readings'])
    def test_restorations_not_preservation(self):
        d={x['id']:x for x in self.result['ritual_features']}
        self.assertFalse(d['IO Za 2']['una_fully_preserved'])
        self.assertIsNone(d['IO Za 2']['ru_preserved'])
        self.assertIsNone(d['TL Za 1']['una_ending_preserved'])
        self.assertIsNone(d['IO Za 16']['una_ending_preserved'])
    def test_pk12_endpoint_independent_of_gap(self):
        d={x['id']:x for x in self.result['ritual_features']}
        self.assertTrue(d['PK Za 12']['ru_preserved'])
        self.assertEqual(d['PK Za 12']['una_ending_preserved'],'JA-SI')
    def test_strict_rules_rejected(self):
        rules=self.result['strict_rules']
        self.assertEqual(rules[0]['counterexamples'],['PK Za 12'])
        self.assertEqual(rules[1]['counterexamples'],['PK Za 12'])
        self.assertEqual(rules[2]['counterexamples'],['IO Za 16'])
    def test_common_frame(self):
        frames=self.result['shared_frame_candidates']
        self.assertEqual(len(frames),1)
        self.assertEqual(frames[0]['prefix'],['TA','NA'])
        self.assertEqual(frames[0]['suffix'],['U','TI','NU'])
        self.assertEqual(frames[0]['shared_signs'],5)
    def test_labels_not_phonetics(self):
        a=('TA','NA','I','*301','U','TI','NU')
        b=('TA','NA','RA','TE','U','TI','NU')
        mapping={s:f'SIGN_{i}' for i,s in enumerate(sorted(set(a+b)))}
        renamed=shared_frame(tuple(mapping[s] for s in a),tuple(mapping[s] for s in b))
        self.assertEqual(renamed['shared_signs'],shared_frame(a,b)['shared_signs'])
    def test_paired_directions_not_assumed(self):
        doc=next(x for x in self.result['paired_account_differences'] if x['id']=='HT95')
        self.assertEqual(doc['a_minus_b_on_shared_labels']['SA-RU'],'10')
        self.assertEqual(doc['a_minus_b_on_shared_labels']['QE-RA2-U'],'-3')
    def test_edit_distance(self):
        self.assertEqual(edit_distance(['U','NA','KA','NA','SI'],['U','NA','RU','KA','NA','TI']),2)

if __name__=='__main__': unittest.main()
