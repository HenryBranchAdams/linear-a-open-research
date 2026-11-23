import csv,json,sys,unittest
from pathlib import Path
from copy import deepcopy
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code'))
from analyze import (eligible,words_from_index,strict_observation,rectangles,
    cells_have_rectangle,minimum_rectangle_completions,suffix_pairs)

class AnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obs={o['id']:o for o in json.loads((ROOT/'data/observations.json').read_text())}
        with (ROOT/'data/screening_index.csv').open() as f:cls.rows=list(csv.DictReader(f))
        cls.words=words_from_index(cls.rows)
    def test_index_size(self):self.assertEqual((len(self.rows),len(self.words)),(1019,946))
    def test_complete_word(self):self.assertTrue(strict_observation(self.obs['za10_akumina']))
    def test_right_fracture_rejected(self):self.assertFalse(strict_observation(self.obs['pk4_asasara']))
    def test_face_continuation_rejected(self):self.assertFalse(strict_observation(self.obs['io16_face_a']))
    def test_joined_preserved_text_accepted(self):self.assertTrue(strict_observation(self.obs['io16_joined']))
    def test_doubtful_sign_rejected(self):self.assertFalse(strict_observation(self.obs['wc3024_aratume']))
    def test_uncertain_quantity_does_not_erase_clear_word(self):self.assertTrue(strict_observation(self.obs['ht29_rumata']))
    def test_restoration_rejected(self):
        o=deepcopy(self.obs['io6_jasasara']);o['restored_positions']=[4]
        self.assertFalse(strict_observation(o))
    def test_disputed_segmentation_not_proof_of_affix(self):self.assertFalse(strict_observation(self.obs['wc3014']))
    def test_nonwords_excluded(self):
        for s in ('217','EXCLUDED_1','GRA','KU-GRA',''):
            self.assertFalse(eligible(s))
    def test_unknown_sign_identifier_allowed(self):self.assertTrue(eligible('TA-NA-I-*301-TI'))
    def test_grid_count(self):self.assertEqual(len(rectangles(self.words)),5)
    def test_deduplicated_grid_count(self):
        self.assertEqual(len({tuple(sorted(r['forms'])) for r in rectangles(self.words)}),3)
    def test_boundary_mask(self):
        bad={tuple(s.split('-')) for s in ('A-SA-SA-RA','JA-SA-SA-RA','SA-RA-ME')}
        self.assertEqual(rectangles(self.words-bad),[])
    def test_triangle_not_rectangle(self):self.assertFalse(cells_have_rectangle({('A',''),('B',''),('A','ME')}))
    def test_full_rectangle(self):self.assertTrue(cells_have_rectangle({('A',''),('B',''),('A','ME'),('B','ME')}))
    def test_kumina_requires_two_new_cells(self):
        r=minimum_rectangle_completions({('A',''),('A-DU',''),('','QE')},['','A','A-DU'],['','QE'])
        self.assertEqual(r['minimum_additional_cells'],2);self.assertEqual(len(r['completions']),3)
    def test_synthetic_fragment_null(self):
        full={tuple(s.split('-')) for s in ('A-SA-SA-RA-ME','JA-SA-SA-RA-ME')}
        self.assertEqual(rectangles(full),[])
        truncated={w[:-1] for w in full}
        self.assertTrue(rectangles(full|truncated))
    def test_join_has_no_restoration(self):
        self.assertEqual(self.obs['io16_face_a']['signs']+['ME'],self.obs['io16_joined']['signs'])
    def test_qe_pairs(self):self.assertEqual(len(suffix_pairs(self.words,'QE',2)),2)
    def test_me_pairs(self):self.assertEqual(len(suffix_pairs(self.words,'ME',3)),4)
    def test_old_id_not_new_attestation(self):
        r=json.loads((ROOT/'data/reading_variants.json').read_text())[0]
        self.assertFalse(r['identifier_equivalence_verified'])
    def test_no_unearned_translation(self):
        for o in self.obs.values():
            self.assertIsNone(o['independent_action']);self.assertIsNone(o['independent_participant_role'])
    def test_invalid_bounds(self):
        with self.assertRaises(ValueError):rectangles(self.words,min_core=0)

if __name__=='__main__':unittest.main(verbosity=2)
