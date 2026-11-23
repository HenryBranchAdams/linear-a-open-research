#!/usr/bin/env python3
"""Independent structural verification; writes only inside agents/review.

Does not rerun the production Markov chains. Reads archived iteration25 helper
definitions without executing its analysis or writing any master files.
"""
from pathlib import Path
from collections import Counter
from itertools import combinations
import ast
import hashlib
import importlib.util
import json
import math

BASE = Path(__file__).resolve().parents[2]
REVIEW = Path(__file__).resolve().parent
checks = []


def check(name, condition, detail=None):
    checks.append({'name': name, 'passed': bool(condition), 'detail': detail})
    if not condition:
        raise AssertionError(name)


raw = (BASE / 'data/discovery_snapshot.json').read_bytes()
corpus = json.loads(raw)
meta = json.loads((BASE / 'data/findspot_metadata.json').read_text())
check('immutable_corpus_hash', hashlib.sha256(raw).hexdigest() ==
      '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b')
check('frozen_hash_matches_retained_previous_report', hashlib.sha256(raw).hexdigest() in
      (BASE / 'history/iteration32_REPORT.md').read_text())
ht = {k: v for k, v in corpus.items() if k.startswith('HT') and v['support'] == 'Tablet'}
check('all_HT_raw_and_transliterated_arrays_parallel', all(
    len(v.get('words') or []) == len(v.get('transliteratedWords') or []) for v in ht.values()))

# Recover the actual previous helper rule to verify that the newly reconstructed
# rule has not inadvertently changed the selected observations.
old_bytes = (BASE / 'history/iteration25_entity_identity.py').read_bytes()
check('retained_extractor_matches_digest_of_original_archive_entry', hashlib.sha256(old_bytes).hexdigest() ==
      'cbed94720d4551a99863569a1dc711a4d33f8dc4bfaa3ed9bfb62dc7ca524ed1')
old_tree = ast.parse(old_bytes.decode())
assignments = {'SKIP', 'DAMAGE', 'FUNCTION', 'FRACTIONS'}
functions = {'rawflag', 'following', 'lexical', 'commodity', 'mediated_rows'}
selected = []
for node in old_tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in functions:
        selected.append(node)
    elif isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id in assignments for t in node.targets):
        selected.append(node)
old_ns = {'D': corpus, 're': __import__('re')}
exec(compile(ast.Module(body=selected, type_ignores=[]), 'archived_helpers', 'exec'), old_ns)
spec = importlib.util.spec_from_file_location('reviewed_cohort_module', BASE / 'code/cohort_context.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

new_rows = {k: module.extract_rows(k, v) for k, v in ht.items()}
old_rows = {k: old_ns['mediated_rows'](k) for k in ht}
key_fields = ('label', 'token_index', 'explicit_commodity', 'raw_flag')
diffs = []
for k in ht:
    a = [{**{f: row[f] for f in key_fields}, 'amount': row['amount_tokens']} for row in new_rows[k]]
    b = [{**{f: row[f] for f in key_fields}, 'amount': row['quantity_tokens']} for row in old_rows[k]]
    if a != b:
        diffs.append(k)
check('all_HT_selected_rows_equal_archived_commodity_aware_rule', not diffs,
      {'records_compared': len(ht), 'rows': sum(map(len, new_rows.values())), 'differing_records': diffs})

# Construct pool membership and object mappings independently of root helpers.
pool_ids = {
    'room7_certain': meta['room_7']['certain'],
    'room7_with_hypothetical': meta['room_7']['certain'] + meta['room_7']['hypothetical'],
    'both_rooms_certain': meta['room_7']['certain'] + meta['room_9']['certain'],
    'both_rooms_with_uncertain': meta['room_7']['certain'] + meta['room_7']['hypothetical'] +
        meta['room_9']['certain'] + meta['room_9']['hypothetical'] + meta['room_7_or_9']['ambiguous'],
}
check('source_range_Room7_85_through_113_complete',
      meta['room_7']['certain'] == [f'HT{x}' for x in range(85, 114)] + ['HT113ter', 'HT154A'])
check('source_range_Room9_exact', meta['room_9']['certain'] ==
      [f'HT{x}' for x in range(114, 124)] + ['HT129', 'HT130', 'HT131', 'HT154'])


def independent_records(sid):
    if sid in {'HT154', 'HT154A'}:
        return []
    recs = [x for x in (sid, sid + 'a', sid + 'b') if x in corpus]
    if not recs and sid == 'HT123':
        recs = [x for x in ('HT123+124', 'HT123+124a', 'HT123+124b') if x in corpus]
    return sorted(recs)


derived = {}
for pname, ids in pool_ids.items():
    check(f'{pname}:source_ids_unique', len(ids) == len(set(ids)))
    mapped = [key for sid in ids for key in independent_records(sid)]
    check(f'{pname}:mapped_records_not_duplicated_across_objects', len(mapped) == len(set(mapped)))
    for sensitivity in ('baseline', 'exclude_MI_NU_TE', 'exclude_raw_flagged_spans'):
        omit = {'QA-RA₂-WA', 'QE-RA₂-U'}
        if sensitivity == 'exclude_MI_NU_TE':
            omit.add('MI-NU-TE')
        sets = {}
        for sid in ids:
            relevant = [row for k in independent_records(sid) for row in old_rows[k]
                        if row['label'] not in omit and
                        (sensitivity != 'exclude_raw_flagged_spans' or not row['raw_flag'])]
            labels = {row['label'] for row in relevant}
            if labels:
                sets[sid] = labels
        derived[(pname, sensitivity)] = sets

result_file = BASE / 'results/cohort_context.json'
if not result_file.exists():
    preflight = {'status': 'preflight_passed_awaiting_production_results', 'checks': checks,
                 'derived_branches': [{
                     'pool': p, 'sensitivity': s, 'objects': len(sets),
                     'incidences': sum(map(len, sets.values())),
                     'target_shared': sorted(sets['HT86'] & sets['HT95']),
                 } for (p, s), sets in derived.items()]}
    (REVIEW / 'REVIEW_PREFLIGHT.json').write_text(json.dumps(preflight, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(preflight, indent=2, ensure_ascii=False))
    raise SystemExit(0)

results = json.loads(result_file.read_text())
rows_file = json.loads((BASE / 'results/quantified_label_events.json').read_text())
check('production_rows_equal_rederived_rows', rows_file == new_rows)
check('four_pools_and_three_sensitivities_each', set(results['pools']) == set(pool_ids) and all(
    set(x) == {'baseline', 'exclude_MI_NU_TE', 'exclude_raw_flagged_spans'} for x in results['pools'].values()))

for (pname, sensitivity), sets in derived.items():
    b = results['pools'][pname][sensitivity]
    prefix = pname + ':' + sensitivity
    check(prefix + ':object_sets_match_independent_reconstruction',
          b['sets'] == {k: sorted(v) for k, v in sets.items()})
    check(prefix + ':coverage_matches_independent_catalogue_mapping',
          len(b['coverage']) == len(pool_ids[pname]) and all(
              c['record_keys'] == independent_records(c['source_id']) for c in b['coverage']))
    check(prefix + ':counts', b['informative_objects'] == len(sets) and
          b['incidences'] == sum(map(len, sets.values())) and
          b['label_types'] == len(set().union(*sets.values())) and
          b['pairs'] == math.comb(len(sets), 2))
    check(prefix + ':label_frequencies', b['label_frequency'] ==
          dict(Counter(label for members in sets.values() for label in members)))
    pairs = {(r['a'], r['b']): r for r in b['pair_table']}
    expected_keys = set(combinations(sorted(sets), 2))
    check(prefix + ':every_pair_present_once', len(pairs) == len(b['pair_table']) and set(pairs) == expected_keys)
    check(prefix + ':all_pair_statistics', all(
        row['common'] == sorted(sets[a] & sets[c]) and
        row['overlap'] == len(sets[a] & sets[c]) and
        row['n_a'] == len(sets[a]) and row['n_b'] == len(sets[c]) and
        row['jaccard'] == len(sets[a] & sets[c]) / len(sets[a] | sets[c])
        for (a, c), row in pairs.items()))
    observed = len(sets['HT86'] & sets['HT95'])
    rank = 1 + sum(len(sets[a] & sets[c]) > observed for a, c in expected_keys)
    ties = sum(len(sets[a] & sets[c]) == observed for a, c in expected_keys)
    check(prefix + ':target_and_rank', b['target']['overlap'] == observed and
          b['target']['rank_by_overlap'] == rank and b['target']['number_tied_at_target_overlap'] == ties)
    check(prefix + ':two_distinct_seed_chains', len(b['chains']) == 2 and
          b['chains'][0]['seed'] != b['chains'][1]['seed'])
    for chain in b['chains']:
        cp = prefix + ':seed' + str(chain['seed'])
        n = chain['samples']; e = b['incidences']
        th = {int(k): v for k, v in chain['target_histogram'].items()}
        mh = {int(k): v for k, v in chain['maximum_pair_histogram'].items()}
        check(cp + ':histogram_mass_and_support', sum(th.values()) == n == sum(mh.values()) and
              all(0 <= k <= min(len(sets['HT86']), len(sets['HT95'])) for k in th) and
              all(0 <= k <= max(map(len, sets.values())) for k in mh))
        tt = sum(v for k, v in th.items() if k >= observed)
        mt = sum(v for k, v in mh.items() if k >= observed)
        check(cp + ':tail_recalculation_and_max_dominance',
              tt == chain['target_tail_count'] and mt == chain['maximum_pair_tail_count'] and mt >= tt and
              all(sum(v for k, v in mh.items() if k >= threshold) >=
                  sum(v for k, v in th.items() if k >= threshold) for threshold in range(max(mh) + 1)))
        check(cp + ':attempts_acceptance_margins_plus_one',
              chain['attempted_swaps'] == (200 + 20 * n) * e and
              chain['burn_attempts'] == 200 * e and chain['attempts_between_samples'] == 20 * e and
              0 <= chain['accepted_swaps'] <= chain['attempted_swaps'] and
              chain['margins_preserved'] is True and
              chain['target_tail_fraction_plus_one'] == (tt + 1) / (n + 1) and
              chain['maximum_pair_tail_fraction_plus_one'] == (mt + 1) / (n + 1))

hands = json.loads((BASE / 'agents/accounts/scribe_metadata.json').read_text())
hand_rows = {x['document']: x for x in hands['room_7_certain_rows']}
check('scribe_metadata_target_missingness_retained', hand_rows['HT86']['scribe_number'] == 6 and
      hand_rows['HT95']['scribe_number'] is None and hand_rows['HT95']['assignment_status'] == 'blank_unattributed')

# Independently derive boundary crossings by assigning each sign an owning word
# and physical face. This is a different derivation from root's min/max scan.
observations = json.loads((BASE / 'data/source_observations.json').read_text())
ko = observations['witnesses']['KOZa1']
boundary_results = json.loads((BASE / 'results/boundary_audit.json').read_text())
physical_tokens = [t for face in ko['physical_regions'] for t in face['tokens']]
word_forms = [w for w in corpus['KOZa1']['transliteratedWords'] if w not in {'\n', '\U00010101', '—'}]
expected_tokens = [t for form in word_forms for t in form.split('-')]
check('KO_full_physical_sign_stream_matches_corpus', physical_tokens == expected_tokens and len(physical_tokens) == 27)
check('KO_declared_word_forms_equal_actual_corpus_segmentation',
      [w['form'] for w in ko['conventional_word_spans']] == word_forms)
owner_word = [form for form in word_forms for _ in form.split('-')]
owner_face = [face['region'] for face in ko['physical_regions'] for _ in face['tokens']]
crossings = []
for i in range(len(physical_tokens) - 1):
    if owner_face[i] != owner_face[i + 1] and owner_word[i] == owner_word[i + 1]:
        form = owner_word[i]
        pos = [j for j, x in enumerate(owner_word) if x == form]
        crossings.append({'form': form, 'after_index': i,
                          'faces': [owner_face[i], owner_face[i + 1]],
                          'left': [physical_tokens[j] for j in pos if j <= i],
                          'right': [physical_tokens[j] for j in pos if j > i]})
expected_crossings = [
    {'form': 'I-DA-A', 'after_index': 13, 'faces': ['b', 'c'], 'left': ['I', 'DA'], 'right': ['A']},
    {'form': 'I-PI-NA-MA', 'after_index': 20, 'faces': ['c', 'd'], 'left': ['I'], 'right': ['PI', 'NA', 'MA']},
]
check('KO_crossings_rederived_from_sign_ownership', crossings == expected_crossings)
retained_crossings = [{
    'form': w['form'], 'after_index': edge['physical_boundary_after_global_index'],
    'faces': [edge['left_region'], edge['right_region']],
    'left': w['left_portion'], 'right': w['right_portion'],
} for edge in boundary_results['physical_boundaries'] for w in edge['split_words']]
check('KO_production_boundary_result_matches_independent_derivation', retained_crossings == crossings and
      boundary_results['restricted_model_contradiction_count'] == 2 and
      boundary_results['ko_sign_count'] == 27 and boundary_results['ko_conventional_word_count'] == 7)
check('boundary_source_metadata_hash', boundary_results['source_observations_sha256'] ==
      hashlib.sha256((BASE / 'data/source_observations.json').read_bytes()).hexdigest())
check('SY_source_endpoint_unknownness_retained',
      boundary_results['sy2_scope']['independent_sentence_or_inscription_END_available'] is False and
      boundary_results['sy2_scope']['b_to_d_grammatical_link'] == 'unresolved' and
      boundary_results['sy2_scope']['region_types_match_KO_external_faces'] is False)
check('SY_raw_one_and_overlay_count_distinct',
      boundary_results['sy2_raw_numeral_one_positions'] == [3] and
      boundary_results['sy2_critical_numeral_count'] == 0 and
      corpus['SYZa2']['transliteratedWords'][3] == '1')

out = {'status': 'passed', 'checks_count': len(checks), 'checks': checks,
       'scope': 'Independent reconstruction of extractor, memberships, sets, all pairs, ranks, frequencies, result arithmetic and physical/word crossings; static sampler review. No independent rerun or proof of Markov-chain mixing.'}
(REVIEW / 'REVIEW_CHECKS.json').write_text(json.dumps(out, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({'status': out['status'], 'checks_count': len(checks), 'scope': out['scope']}, indent=2))
