#!/usr/bin/env python3
"""C045 exploratory structural checks; source overlays are explicit, never edits.

The frozen index is a discovery snapshot, not a critical edition. Arithmetic
uses the manually inspected source observations recorded below. No semantic
translation, historical-person identity, or held-out validation is asserted.
"""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json

OUT = Path(__file__).resolve().parent
DEFAULT_CORPUS = OUT.parents[1] / 'linear-a-open-research/research/campaigns/corpus/discovery_snapshot.json'

def dihedral_orders(seq):
    return [s[i:] + s[:i] for s in (seq, list(reversed(seq))) for i in range(len(seq))]

def run(corpus_path):
    raw = corpus_path.read_bytes()
    corpus = json.loads(raw)
    te_rows = []
    for document, row in corpus.items():
        tokens = row['transliteratedWords']
        if row['support'] == 'Tablet' and 'TE' in tokens:
            te_rows.append({'index_record':document, 'te_token_indices':[
                i for i,t in enumerate(tokens) if t == 'TE'], 'frozen_tokens':tokens})
    # Conventional sound values are only identifiers for the inspected graphs.
    # GORILA I pp35,37; GORILA V p71 does not amend these quantities.
    overlay = {
        'HT17': {
            'critical_edition':'GORILA I p35; GORILA V p71',
            'header':'AB60-AB164-AB37 / AB04 / AB131a',
            'first_amount_1976':'38', 'frozen_first_amount':'37',
            'later_entries':[{'label':'SA-RO','quantity':'10'},
                             {'label':'SI-DA-RE','quantity':'5'}],
            'notes':['GORILA V HT17.2 corrects RO, not the numeral.',
                     'No decision between 37 and 38 is needed for the scope test.']},
        'HT19': {
            'critical_edition':'GORILA I p37; GORILA V p71',
            'header':'AB60-AB164-AB37 / AB04 / AB131a',
            'first_amount':'30',
            'later_entries':[{'label':'SA-RO','quantity':'5+J'},
                             {'label':'DU-ME-DI','quantity':'43+J'}],
            'notes':['GORILA V adds a line3 sign-erasure observation, not a numeral change.',
                     'The amount comparison assumes a common unit and commodity scope.']}
    }
    # The symbolic lower bound is decisive without choosing a fraction value:
    # (5+J)+(43+J)-30 = 18+2J > 0 for J>0.
    te_tests = {
        'HT17_later_total':'15',
        'HT17_first_is_exact_later_total':{'37_branch':False,'38_branch':False},
        'HT17_first_bounds_later_total':{'37_branch':True,'38_branch':True},
        'HT19_later_total_symbolic':'48+2J',
        'HT19_later_minus_first_symbolic':'18+2J',
        'HT19_lower_bound_if_J_positive':'later total > 48 > 30',
        'HT19_later_total_if_J_half':str(Fraction(5)+Fraction(1,2)+Fraction(43)+Fraction(1,2)),
        'HT19_first_is_exact_later_total_for_positive_J':False,
        'HT19_first_bounds_later_total_for_positive_J':False,
    }
    # A four-label restriction from the HT9a/b roster. The 2020 published
    # 19-label selection omits DI-NA-U and QE-PU. This checks extending the
    # fixed-circle model, not the already audited three-label statistic.
    # Crucially, recovered round3 source control marks PA and DE doubtful on
    # HT9b, and TU doubtful in *306-TU. Avoiding *324 does not make this a
    # no-doubt quartet. Preserve exclusion sensitivities explicitly below.
    quartet = ['PA-DE','*306-TU','DI-NA-U','QE-PU']
    face_orders = {k:[x for x in corpus[k]['transliteratedWords'] if x in quartet]
                   for k in ['HT9a','HT9b']}
    assert face_orders['HT9a'] == quartet
    assert face_orders['HT9b'] == ['PA-DE','*306-TU','QE-PU','DI-NA-U']
    sensitivity = []
    for excluded in [[], ['PA-DE'], ['*306-TU'], ['PA-DE','*306-TU']]:
        reduced = {k:[x for x in seq if x not in excluded]
                   for k,seq in face_orders.items()}
        sensitivity.append({
            'excluded_doubtful_groups':excluded,
            'orders':reduced,
            'distinct_labels':len(reduced['HT9a']),
            'compatible_rotation_or_reversal':reduced['HT9b'] in dihedral_orders(reduced['HT9a']),
            'ordering_can_discriminate_this_model':len(reduced['HT9a']) >= 4,
        })
    circle_test = {
        'source':'GORILA I p19; GORILA V p71 inspected for later corrections',
        'reading_uncertainty_control':{
            'source':'Recovered round3 evidence.json, cycle.HT9b_sensitivity, and REPORT.md; Younger HT9 mirrored critical transcription',
            'control_path':'phase045_root/historical_round3_control',
            'HT9b_PA-DE':'PA and DE underlined/doubtful',
            'HT9b_*306-TU':'TU underlined/doubtful',
            'frozen_index_preserves_these_flags':False,
        },
        'orders':face_orders,
        'all_rotations_and_reversals_of_HT9a':dihedral_orders(face_orders['HT9a']),
        'HT9b_is_rotation_or_reversal_of_HT9a':face_orders['HT9b'] in dihedral_orders(face_orders['HT9a']),
        'scope':'Conditional failure only when accepting the doubtful PA-DE and *306-TU readings on HT9b; no robust rejection under no-doubt sensitivity.',
        'reading_sensitivities':sensitivity,
        'strict_no_doubt_conclusion':'Only DI-NA-U and QE-PU remain from the tested quartet; order does not discriminate a freely started reversible circle. Even three distinct labels cannot do so.',
        'not_claimed':['Refutation of the authors\' explicitly selected 19-word subset',
                       'Unqualified rejection independent of doubtful readings',
                       'New validation on independent objects',
                       'Empirical p-value or semantic interpretation',
                       'Discovery priority']
    }
    result = {
        'stage':'retrospective exploratory source-controlled constraints',
        'corpus_path':str(corpus_path),'corpus_sha256':hashlib.sha256(raw).hexdigest(),
        'index_records':len(corpus),'te_tablet_record_count':len(te_rows),
        'te_tablet_record_ids':[x['index_record'] for x in te_rows],
        'te_census_scope':'Literal TE tokens in index rows whose support field equals Tablet; not an ancient-object census.',
        'source_overlays':overlay,'te_scope_results':te_tests,
        'circle_extension_test':circle_test,'te_discovery_records':te_rows,
    }
    (OUT/'structure_audit_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['index_records','te_tablet_record_count',
          'te_tablet_record_ids','te_scope_results','circle_extension_test']},indent=2))

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--corpus',type=Path,default=DEFAULT_CORPUS)
    run(parser.parse_args().corpus)
