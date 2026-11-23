import copy
import unittest
from analyse import analyse, incidence, load, one_insertion, path, single_seal_cuts

class TestEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.data=load();cls.result=analyse(cls.data)
    def test_scope(self):self.assertEqual(self.result['scope']['core_objects'],31)
    def test_insertion_not_pronunciation_guess(self):
        self.assertEqual(one_insertion('*333-DI-SU-KA','*333-DI-NA-SU-KA')['insertions'],[{'index':2,'sign':'NA'}])
        self.assertIsNone(one_insertion('PA-SE-JA','WA-DI-NI'))
    def test_uncertain_hand_not_silently_accepted(self):
        self.assertFalse(self.result['minimal_pair_search']['one_sign_insertion_pairs'][0]['secure_same_hand'])
    def test_strict_and_relaxed_hand_tests_differ(self):
        self.assertFalse(self.result['hand_tests']['strict']['violations'])
        self.assertIn('HT:109',self.result['hand_tests']['accept_doubtful_hands']['violations'])
    def test_actual_single_bridge(self):
        for label in ('*301','*74'):
            self.assertEqual(self.result['textile_connections'][label]['single_seal_cuts'],['seal:CMS V Supp.1A 169'])
    def test_synthetic_second_bridge_changes_cut(self):
        # Fabricated test fixture only, never added to archaeological evidence.
        g=incidence(self.data['records'],self.data['aggregate_edges'])
        n='seal:SYNTHETIC_TEST_ONLY'
        g[n]={'sign:*301','sign:*164'}
        for s in g[n]:g.setdefault(s,set()).add(n)
        self.assertEqual(single_seal_cuts(g,'sign:*301','sign:*164'),[])
    def test_allocation_conserved_in_both_directions(self):
        for model in self.result['allocation']['incoming_and_outgoing_models']:
            self.assertEqual(model['total_units'],5)
            self.assertEqual(sorted(model['allocated_units'].values()),[2,3])
    def test_different_seals_not_merged_by_motif(self):
        g=incidence(self.data['records'],self.data['aggregate_edges'])
        self.assertNotEqual(g['seal:CMS V Supp.1A 169'],g['seal:CMS V Supp.1A 170'])
    def test_duplicate_objects_rejected(self):
        d=copy.deepcopy(self.data);d['records'].append(d['records'][0])
        with self.assertRaises(ValueError):analyse(d)
    def test_unknown_seal_not_guessed(self):
        row=next(r for r in self.data['auxiliary'] if r['id']=='KHWc2045')
        self.assertIsNone(row['seal'])
    def test_fraction_count_not_quantity(self):
        row=next(r for r in self.data['records'] if r['id']=='HTWc3001')
        self.assertIn('J',row['faces']['b']);self.assertEqual(row['count'],3)
    def test_no_english_success_inferred(self):
        self.assertFalse(self.result['verdict']['independently_deciphered_sentence'])
if __name__=='__main__':unittest.main(verbosity=2)
