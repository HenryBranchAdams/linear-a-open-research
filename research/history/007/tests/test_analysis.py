import csv, importlib.util, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('analysis',ROOT/'code/analyze.py')
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
class Tests(unittest.TestCase):
    def test_filter_keeps_unknown_signs_but_not_commodity_names(self):
        self.assertTrue(a.eligible('KU-*79-NA'))
        self.assertFalse(a.eligible('GRA-KU'))
        self.assertFalse(a.eligible('SA-RO-QE['))
    def test_vowel_only_sign_is_not_parsed_as_consonant_vowel(self):
        self.assertIsNone(a.CV.fullmatch('AU'))
        self.assertIsNone(a.CV.fullmatch('*46'))
        self.assertEqual(a.CV.fullmatch('TI').groups(),('T','I'))
    def test_three_corner_and_missing_prediction(self):
        w={('TA','NA','TE'),('TA','NA','TI'),('A','TA','NA','TE')}
        out=a.three_corner_grids(w)
        self.assertEqual(len(out),1)
        self.assertEqual(out[0]['missing'],['A-TA-NA-TI'])
    def test_two_forms_do_not_make_three_corners(self):
        self.assertEqual(a.three_corner_grids({('TA','NA','TE'),('A','TA','NA','TI')}),[])
    def test_exact_sign_grid_needs_no_phonetic_readings(self):
        w={('X','Y','*11'),('X','Y','*22'),('P','X','Y','*11')}
        result=a.exact_square(w,('X','Y'),((),('P',)),('*11','*22'))
        self.assertEqual(result['missing'],['P-X-Y-*22'])
    def test_new_third_ending_is_not_missing_second_ending(self):
        w={('TA','NA','TE'),('TA','NA','TI'),('A','TA','NA','TE'),('A','TA','NA','*46')}
        result=a.exact_square(w,('TA','NA'),((),('A',)),('TE','TI','*46'))
        self.assertEqual(set(result['missing']),{'TA-NA-*46','A-TA-NA-TI'})
    def test_reading_uncertainty_and_prediction(self):
        self.assertEqual(a.admissible_last_signs(None,('TE','TI')),['TE','TI'])
        self.assertEqual(a.admissible_last_signs('TE',('TE','TI')),['TE'])
        self.assertNotIn('TI',a.admissible_last_signs('TE',('TE','TI')))
    def test_boundaries_exclude_face_segment(self):
        obs=json.loads((ROOT/'data/observations.json').read_text())
        d={o['id']:o for o in obs}
        self.assertFalse(a.strict(d['kn10_face_a']))
        self.assertTrue(a.strict(d['kn10_joined']))
        self.assertFalse(a.strict(d['kh16_utaisi']))
    def test_quantity_damage_does_not_make_clear_word_doubtful(self):
        d={o['id']:o for o in json.loads((ROOT/'data/observations.json').read_text())}
        self.assertTrue(d['ht29_rumata']['quantity_uncertain'])
        self.assertTrue(a.strict(d['ht29_rumata']))
    def test_frozen_index_regression(self):
        with (ROOT/'data/screening_index.csv').open(encoding='utf-8') as f:
            rows=list(csv.DictReader(f))
        words={tuple(r['label'].split('-')) for r in rows if a.eligible(r['label'])}
        self.assertEqual(len(words),946)
        self.assertEqual(len(a.final_cv_pairs(words)),7)
        self.assertEqual(len(a.three_corner_grids(words)),3)
        words.remove(tuple('JA-SA-SA-RA-MA'.split('-')))
        self.assertEqual(len(a.three_corner_grids(words)),1)
    def test_source_ids_and_uncertainty_positions(self):
        sources={s['id'] for s in json.loads((ROOT/'data/sources.json').read_text())}
        obs=json.loads((ROOT/'data/observations.json').read_text())
        self.assertEqual(len({o['id'] for o in obs}),len(obs))
        for o in obs:
            self.assertIn(o['source_id'],sources)
            self.assertTrue(all(0<=i<len(o['signs']) for i in o['doubtful_positions']+o['restored_positions']))
    def test_invalid_bounds(self):
        with self.assertRaises(ValueError):a.three_corner_grids(set(),0,1)
        with self.assertRaises(ValueError):a.final_cv_pairs(set(),-1)
if __name__=='__main__':unittest.main()
