"""Implementation and evidence-retention checks; not tests of a decipherment."""
import csv
import json
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code'))
from analyze import eligible,insertion_alignments,screen,complete_unqualified,mixed_edge_cores,kumina_audit,ht104_models

class AnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT/'data/screening_index.csv').open(encoding='utf-8') as f:
            cls.rows=list(csv.DictReader(f))
        cls.rec={r['id']:r for r in json.loads((ROOT/'data/critical_records.json').read_text())}
        cls.lookup,cls.pairs=screen(cls.rows)
    def test_index_ids(self):
        self.assertEqual([int(r['id']) for r in self.rows],list(range(1,1020)))
    def test_label_uniqueness(self):
        self.assertEqual(len(self.rows),len({r['label'] for r in self.rows}))
    def test_logogram_and_placeholder_filter(self):
        for label in ['GRA','TA-I-AROM','VIR+[?]-I','EXCLUDED_102','62','||||']:
            self.assertFalse(eligible(label))
        self.assertTrue(eligible('*333-DI-SU-KA'))
    def test_known_na_insertion(self):
        self.assertEqual(insertion_alignments(('*333','DI','SU','KA'),('*333','DI','NA','SU','KA')),
                         [dict(inserted='NA',position=2,kind='internal')])
    def test_swapping_is_not_insertion(self):
        self.assertEqual(insertion_alignments(('A','B'),('B','A')),[])
    def test_repeated_sign_keeps_both_alignments(self):
        self.assertEqual(len(insertion_alignments(('TA','TI'),('TA','TA','TI'))),2)
    def test_screen_counts(self):
        self.assertEqual((len(self.lookup),len(self.pairs)),(946,297))
        self.assertEqual(len({(p['short'],p['long']) for p in self.pairs}),289)
    def test_na_replication_threshold(self):
        p=[p for p in self.pairs if p['inserted']=='NA' and p['kind']=='internal' and p['short_length']>=3]
        self.assertEqual(len(p),1)
        self.assertEqual(p[0]['short'],'*333-DI-SU-KA')
    def test_damage_disqualifies_apparent_words(self):
        for rid in ['pk20','tl1','ht54','ht103_open']:
            self.assertFalse(complete_unqualified(self.rec[rid]))
    def test_doubtful_signs_not_erased(self):
        self.assertEqual(self.rec['tl1']['uncertain_positions'],[3])
        self.assertEqual(self.rec['ht104c']['uncertain_positions'],[0,1,2,3])
    def test_boundary_doubt_separate_from_quantity(self):
        self.assertTrue(complete_unqualified(self.rec['ht103_closed']))
        self.assertFalse(complete_unqualified(self.rec['ht104b']))
        self.assertTrue(self.rec['ht104b']['quantity_uncertain'])
    def test_mixed_edge_candidates(self):
        self.assertEqual([x['core'] for x in mixed_edge_cores(self.lookup)],['KU-MI-NA','SA-SA-RA'])
    def test_core_extensions_need_both_sides(self):
        lookup={tuple(x.split('-')):i for i,x in enumerate(['A-KU-MI-NA','DU-KU-MI-NA','TA-KU-MI-NA'])}
        self.assertEqual(mixed_edge_cores(lookup),[])
    def test_bare_core_does_not_inflate_extensions(self):
        lookup={tuple(x.split('-')):i for i,x in enumerate(['KU-MI-NA','A-KU-MI-NA','KU-MI-NA-QE'])}
        self.assertEqual(mixed_edge_cores(lookup),[])
    def test_kumina_three_complete_forms_not_four(self):
        audit=kumina_audit(self.rec)
        self.assertEqual(audit['complete_form_count'],3)
        self.assertEqual(len(audit['rows']),4)
        self.assertIsNone(audit['claimed_English_meaning'])
    def test_quantity_channels_not_conflated(self):
        self.assertEqual(self.rec['wc14']['quantity_kind'],'seal_impressions')
        self.assertEqual(self.rec['za10_akumina']['quantity_kind'],'entry_quantity')
    def test_predictions_not_attested_labels(self):
        for word in kumina_audit(self.rec)['conditional_predictions']:
            self.assertNotIn(tuple(word.split('-')),self.lookup)
    def test_ti_segmentation_same_stream(self):
        result=ht104_models(self.rec)
        self.assertTrue(all(r['same_sign_sequence'] for r in result['rows']))
        self.assertEqual(result['suffix_model_total'],result['separate_sign_model_total'])
    def test_fraction_equation_conditional(self):
        result=ht104_models(self.rec)
        self.assertEqual(result['conditional_J'],'1/2')
        self.assertEqual(result['total_if_readings_accepted'],'95')
    def test_all_records_have_sources(self):
        sources=json.loads((ROOT/'data/sources.json').read_text())
        self.assertTrue(all(r['source'] in sources for r in self.rec.values()))

if __name__=='__main__':
    unittest.main()
