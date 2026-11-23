import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'code'))
import analyze as a
class AuditTests(unittest.TestCase):
    def test_edit_distance_tie(self):
        self.assertEqual(a.edit_distance(a.tokens('TA-NA-TE'),a.tokens('TA-NA-TO')),1)
        self.assertEqual(a.edit_distance(a.tokens('TA-NA-TI'),a.tokens('TA-NA-TO')),1)
    def test_exact_does_not_match(self):
        for word in ('TA-NA-TI','TA-NA-TE'):
            self.assertFalse(a.match(a.tokens(word),a.tokens('TA-NA-TO'),'exact'))
    def test_relaxed_matches_both(self):
        for word in ('TA-NA-TI','TA-NA-TE'):
            self.assertTrue(a.match(a.tokens(word),a.tokens('TA-NA-TO'),'final_vowel'))
    def test_prefix_requires_explicit_rule(self):
        self.assertFalse(a.match(a.tokens('A-TA-NA-TE'),a.tokens('TA-NA-TO'),'final_vowel'))
        self.assertTrue(a.match(a.tokens('A-TA-NA-TE'),a.tokens('TA-NA-TO'),'final_vowel_and_optional_A'))
    def test_nonmatching_and_unassigned_signs(self):
        self.assertFalse(a.final_vowel_match(a.tokens('DA-NA-TI'),a.tokens('TA-NA-TO')))
        self.assertFalse(a.final_vowel_match(a.tokens('TA-NA-*46'),a.tokens('TA-NA-TO')))
        self.assertFalse(a.final_vowel_match((),a.tokens('TA-NA-TO')))
    def test_signs_not_characters(self):
        self.assertEqual(a.edit_distance(a.tokens('I-*301'),a.tokens('I-*333')),1)
    def test_damaged_strings_not_searchable_as_complete(self):
        self.assertFalse(a.eligible('A-TA-NA-?'))
        self.assertFalse(a.eligible('TA-NA-TI['))
    def test_invalid_rule(self):
        with self.assertRaises(ValueError):a.match(('A',),('A',),'translate')
    def test_end_to_end_frozen_inputs(self):
        s=a.run()
        self.assertEqual(s['index_rows'],1019)
        self.assertEqual(s['eligible_distinct_index_strings'],946)
        self.assertTrue(s['TI_not_uniquely_selected_by_relaxed_name_matching'])
        self.assertFalse(s['original_sentence_goal_achieved'])
if __name__=='__main__':unittest.main()
