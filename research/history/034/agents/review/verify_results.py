#!/usr/bin/env python3
"""Independent bounded verification of Iteration 34; writes only beside this file.

The census is reconstructed from commodity positions, independently of the
production label-first extractor. Production code is loaded only for regression
checks of two concrete defects found during review. No prior sampler is run.
Software checks do not authenticate ancient readings or semantic roles.
"""
from collections import Counter
from copy import deepcopy
import hashlib
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import string

BASE = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FILES = {
    'corpus': BASE / 'data/discovery_snapshot.json',
    'overlay': BASE / 'data/critical_commodity_contexts.json',
    'hands': BASE / 'data/scribe_metadata.json',
    'rows': BASE / 'results/commodity_context_rows.json',
    'omissions': BASE / 'results/commodity_context_omissions.json',
    'results': BASE / 'results/commodity_context_results.json',
    'scope': BASE / 'results/source_scope_results.json',
    'family': BASE / 'results/graphic_family_results.json',
    'production_code': BASE / 'code/commodity_context_audit.py',
}
SHA = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
BASES = set('GRA VIN OLE OLIV CYP VIR OVIS CAP BOS SUS TELA LANA FAR FIC'.split())
CONTROL = {'KU-RO', 'KI-RO', 'PO-TO-KU-RO'}
CHARS = set(string.ascii_letters + string.digits + '*₀₁₂₃₄₅₆₇₈₉')
PRINTED_FRACTIONS = set('¹⁄₂ ¹⁄₄ ³⁄₄ ¹⁄₈ ¹⁄₅ ²⁄₅ ³⁄₅ ⁴⁄₅ ¹⁄₃ ²⁄₃'.split())
# Unicode Linear A chart, category "Fractions and compound fractions".
# These are character categories only; no proposed numerical values are used.
FRACTION_CHARS = {chr(x) for x in range(0x10740, 0x10756)}
STOPS = {'\n', '𐄁', '—'}
FLAGS = set('[]?\u0323𐝫')
checks = []


def check(name, value, detail=None):
    checks.append({'name': name, 'passed': bool(value), 'detail': detail})


def lexical(s):
    chunks = s.split('-')
    return len(chunks) >= 2 and all(c and set(c) <= CHARS for c in chunks)


def commodity(s):
    return s.partition('+')[0] in BASES


def kind(s):
    parts = s.split('.')
    decimal = (len(parts) == 1 and bool(s) and set(s) <= set(string.digits)) or (
        len(parts) == 2 and bool(parts[1]) and
        set(parts[0] + parts[1]) <= set(string.digits))
    if decimal:
        return 'printed_number_value_not_interpreted'
    if s in PRINTED_FRACTIONS:
        return 'printed_fraction_value_not_interpreted'
    if s and set(s) <= FRACTION_CHARS:
        return 'uninterpreted_Linear_A_fraction_signs'
    return None


def flagged(s):
    return bool(set(s) & FLAGS)


def object_id(k):
    return k[:-1] if len(k) >= 2 and k[-1] in 'ab' and k[-2] in string.digits else k


data = {k: json.loads(p.read_text()) for k, p in FILES.items() if p.suffix == '.json'}
corpus = data['corpus']
overlay = data['overlay']
ht = {k: v for k, v in sorted(corpus.items()) if k.startswith('HT') and v.get('support') == 'Tablet'}
check('immutable_frozen_snapshot', hashlib.sha256(FILES['corpus'].read_bytes()).hexdigest() == SHA)
check('frozen_population', len(corpus) == 1721 and len(ht) == 205)
check('all_HT_parallel_arrays', all(len(v.get('transliteratedWords') or []) == len(v.get('words') or []) for v in ht.values()))

# Build candidate triples from each commodity token, looking one logical token
# backward and forward. Only newline tokens can intervene in the loose tier.
derived = []
for record, rec in ht.items():
    tokens, raw = rec.get('transliteratedWords') or [], rec.get('words') or []
    aligned = len(tokens) == len(raw)
    for j, c in enumerate(tokens):
        if not commodity(c):
            continue
        before = [i for i in range(j) if tokens[i] != '\n']
        after = [i for i in range(j + 1, len(tokens)) if tokens[i] != '\n']
        if not before or not after:
            continue
        i, k = before[-1], after[0]
        label = tokens[i]
        if not lexical(label) or kind(tokens[k]) is None:
            continue
        endpoints = [n for n in range(k + 1, len(tokens))
                     if tokens[n] in STOPS or lexical(tokens[n]) or commodity(tokens[n])]
        end = endpoints[0] if endpoints else len(tokens)
        pair = [label, c] + ([raw[i], raw[j]] if aligned else [])
        span = tokens[i:end] + (raw[i:end] if aligned else [])
        derived.append({
            'id': f'{record}:{i}', 'record': record, 'object': object_id(record),
            'label': label, 'commodity': c, 'commodity_base': c.partition('+')[0],
            'label_index': i, 'commodity_index': j, 'quantity_index': k,
            'quantity_end_exclusive': end,
            'tier': 'literal' if (j, k) == (i + 1, i + 2) else 'newline_only',
            'original_index_span': tokens[i:end], 'raw_alignment_known': aligned,
            'raw_span': raw[i:end] if aligned else None,
            'raw_label': raw[i] if aligned else None,
            'raw_commodity': raw[j] if aligned else None,
            'label_or_commodity_index_flag': any(map(flagged, pair)),
            'whole_span_index_flag': any(map(flagged, span)),
            'amount_tokens_uninterpreted': tokens[k:end],
            'quantity_cue_kind': kind(tokens[k]),
            'unrecognized_amount_tail': [s for s in tokens[k + 1:end] if kind(s) is None],
            'operator_control': label in CONTROL,
            'source_grade': 'index_only_unless_separately_verified',
        })
derived.sort(key=lambda r: (r['record'], r['label_index']))
by_id = {r['id']: r for r in derived}
check('derived_occurrence_ids_unique', len(by_id) == len(derived))
for w in overlay['direct_witnesses']:
    row = by_id.get(w['row_id'])
    check('source_witness_fields:' + w['row_id'], row is not None and all(
        row[f] == w[f] for f in ('record', 'label', 'commodity', 'raw_label', 'raw_commodity')))
    if row:
        row['source_grade'] = w['source_grade']
        row['source_observation_id'] = w['observation_id']

production = {r['id']: r for r in data['rows']}
check('all_production_occurrence_ids_unique', len(production) == len(data['rows']))
check('all_occurrence_ids_reconstructed', set(production) == set(by_id))
for row_id, row in by_id.items():
    other = production.get(row_id, {})
    check('independent_row:' + row_id, row == other,
          {'differing_fields': [f for f in set(row) | set(other) if row.get(f) != other.get(f)]})

# Account for every syntactically eligible label, including every exclusion.
expected_omitted = []
for record, rec in ht.items():
    t = rec['transliteratedWords']
    for i, label in enumerate(t):
        if not lexical(label):
            continue
        future = [n for n in range(i + 1, len(t)) if t[n] != '\n']
        j = future[0] if future else len(t)
        if j == len(t) or not commodity(t[j]):
            expected_omitted.append({'record': record, 'label_index': i, 'label': label,
                                    'reason': 'no_allowed_adjacent_commodity_even_after_newlines',
                                    'next_non_newline': t[j] if j < len(t) else None})
        else:
            rest = [n for n in range(j + 1, len(t)) if t[n] != '\n']
            k = rest[0] if rest else len(t)
            if k == len(t) or kind(t[k]) is None:
                expected_omitted.append({'record': record, 'label_index': i, 'label': label, 'commodity': t[j],
                                        'reason': 'no_recognized_quantity_cue',
                                        'next_non_newline': t[k] if k < len(t) else None})
check('all_omitted_candidates_reconstructed', expected_omitted == data['omissions'])
check('labels_partition_into_selected_or_omitted', len(derived) + len(expected_omitted) == sum(
    lexical(s) for v in ht.values() for s in v['transliteratedWords']))


def summary(rows):
    labels = sorted({r['label'] for r in rows})
    collisions = []
    for label in labels:
        chosen = [r for r in rows if r['label'] == label]
        forms = sorted({r['commodity'] for r in chosen})
        if len(forms) <= 1:
            continue
        collisions.append({'label': label, 'commodities': forms,
                           'commodity_bases': sorted({r['commodity_base'] for r in chosen}),
                           'operator_control': label in CONTROL,
                           'witnesses': [{'id': r['id'], 'record': r['record'], 'commodity': r['commodity'],
                                          'tier': r['tier'], 'pair_flag': r['label_or_commodity_index_flag'],
                                          'whole_span_flag': r['whole_span_index_flag']} for r in chosen]})
    return {'occurrences': len(rows), 'records': len({r['record'] for r in rows}),
            'physical_objects_under_explicit_face_rule': len({r['object'] for r in rows}),
            'labels': len(labels), 'colliding_labels': len(collisions),
            'colliding_labels_outside_operator_control_set': sum(not r['operator_control'] for r in collisions),
            'collisions': collisions}


branches = {}
for tier in ('literal', 'literal_plus_newline'):
    base_rows = [r for r in derived if tier != 'literal' or r['tier'] == 'literal']
    for sensitivity in ('all', 'pair_index_unflagged', 'whole_span_index_unflagged'):
        chosen = base_rows
        if sensitivity != 'all':
            field = 'label_or_commodity_index_flag' if sensitivity == 'pair_index_unflagged' else 'whole_span_index_flag'
            chosen = [r for r in chosen if r['raw_alignment_known'] and not r[field]]
        name = tier + '/' + sensitivity
        branches[name] = summary(chosen)
        check('all_summary_fields:' + name, branches[name] == data['results']['summary_branches'].get(name))
check('exactly_six_summary_branches', set(branches) == set(data['results']['summary_branches']))
check('verified_witness_summary', summary([r for r in derived if r['source_grade'] == 'edition_image_checked']) == data['results']['verified_direct_result'])
check('omission_reason_counts', dict(Counter(r['reason'] for r in expected_omitted)) == data['results']['omitted_candidate_reasons'])
check('unrecognized_amount_tail_ids', [r['id'] for r in derived if r['unrecognized_amount_tail']] == data['results']['unrecognized_amount_tail_rows'])
check('uncertainty_in_pair_is_separate_from_quantity', not by_id['HT116b:0']['label_or_commodity_index_flag'] and by_id['HT116b:0']['whole_span_index_flag'])
check('bracketed_VIR_is_pair_flagged', by_id['HT108:0']['label_or_commodity_index_flag'])
check('the_two_newline_only_rows_are_not_literal', {r['id'] for r in derived if r['tier'] == 'newline_only'} == {'HT139:0', 'HT30:3'})
check('prefixed_composite_not_silently_split', 'HT120:11' not in by_id and any(r['record'] == 'HT120' and r['label'] == 'DA-U-*49' for r in expected_omitted))
check('HT95a_heading_is_not_imputed_to_entries', not any(r['record'] == 'HT95a' for r in derived))
check('HT95b_unknown_commodity_is_not_imputed', not any(r['record'] == 'HT95b' for r in derived))
check('DA_ME_contrast_is_exact_form_not_base_material', {r['commodity'] for r in derived if r['label'] == 'DA-ME'} == {'GRA+B', 'GRA+K+L'} and {r['commodity_base'] for r in derived if r['label'] == 'DA-ME'} == {'GRA'})
check('no_quantity_or_role_claim_in_machine_result', all(data['results'][f] is False for f in (
    'quantity_values_compared', 'historical_person_identity_established',
    'commodity_material_identity_established', 'action_or_participant_role_established')))

# Independent positional reconstruction of the source-bounded blocks.
cohort = set(overlay['cohort'])
block_groups = {}
for b in overlay['blocks']:
    t = corpus[b['record']]['transliteratedWords']
    start, end = b['start_index'], b['end_index_exclusive']
    positions = [i for i, token in enumerate(t) if start <= i < end and i != b['header_index'] and lexical(token)]
    check('source_block_positions:' + b['id'], positions == b['label_indices'] and
          [t[i] for i in positions] == b['labels'] and t[b['header_index']] == b['header'] and
          t[b['commodity_index']] == b['commodity_scope'])
    if 'physical_divider_index' in b:
        d = b['physical_divider_index']
        check('source_divider_position:' + b['id'], t[d] == '—' and not start < d < end)
    block_groups[b['id']] = cohort & {t[i] for i in positions}
scope = data['scope']
check('source_scope_3_plus_2_partition', len(block_groups['HT86a_upper']) == 3 and len(block_groups['HT86a_lower']) == 2 and
      block_groups['HT86a_upper'].isdisjoint(block_groups['HT86a_lower']) and
      block_groups['HT86a_upper'] | block_groups['HT86a_lower'] == cohort)
check('source_scope_HT95a_visible_list', block_groups['HT95a_visible_list'] == cohort)
check('source_scope_results', scope['HT86a_block_sizes'] == [3, 2] and scope['HT95a_block_sizes'] == [5] and
      scope['HT86a_union_is_cohort'] and scope['HT86a_blocks_disjoint_for_cohort'] and
      scope['restricted_single_block_model'] == 'contradicted_by_HT86a_source_layout')
check('source_scope_HT95b_unknowns_preserved', scope['HT95b']['commodity'] is None and scope['HT95b']['later_header_scope'] is None)
seed_map = {w['row_id']: w for w in overlay['direct_witnesses']}
check('source_line_wrap_preserved', seed_map['HT120:3']['physical_line_range'] == '1–2' and seed_map['HT86a:21']['physical_line_range'] == '4')
hand_peers = {r['document']: r['scribe_number'] for r in data['hands']['hand6_named_peers']}
check('Hand6_control_source_mapping', all(hand_peers[k] == 6 for k in ('HT86', 'HT120', 'HT123')))
check('HT95_not_given_a_hand', overlay['hand_control']['HT95'] is None and next(r for r in data['hands']['room_7_certain_rows'] if r['document'] == 'HT95')['scribe_number'] is None)

# The new partly identified family comparison is separate from the fully
# specified DA-ME aliases and does not clear the inherited index uncertainty.
family = data['family']
family_witnesses = overlay['family_witnesses']
for w in family_witnesses:
    r = by_id.get(w['row_id'])
    check('family_witness_fields:' + w['row_id'], r is not None and r['tier'] == 'literal' and all(
        r[f] == w[f] for f in ('record', 'label', 'commodity', 'raw_label', 'raw_commodity')))
families = [set(w['allowed_graphic_families']) for w in family_witnesses]
possible = {f for f in set().union(*families) if all(f in alternatives for alternatives in families)}
check('family_comparison_same_label_different_objects', len({w['label'] for w in family_witnesses}) == 1 and
      len({by_id[w['row_id']]['object'] for w in family_witnesses}) == 2)
check('family_intersection_independently_empty', not possible and family['common_allowed_graphic_families'] == [])
check('family_result_matches_source_overlay', family['witnesses'] == family_witnesses and
      family['restricted_invariant_graphic_family_model'] == 'rejected_for_KI-RE-TA-NA')
check('family_followup_does_not_clear_uncertainty_or_promote_exact_alias',
      by_id['HT108:0']['label_or_commodity_index_flag'] and by_id['HT108:0']['commodity'] == 'VIR+[?]' and
      by_id['HT108:0']['source_grade'] == 'index_only_unless_separately_verified' and
      by_id['HT120:16']['source_grade'] == 'index_only_unless_separately_verified')
check('family_followup_does_not_assign_person_or_role', family['personal_name_or_actor_role_established'] is False)

# Load production functions only for the two identified defect regressions.
spec = importlib.util.spec_from_file_location('reviewed_production', FILES['production_code'])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
check('regression_fraction_classification', all(module.quantity_kind(s) == kind(s) for s in ('𐝆', '𐝆𐝁', '𐝆𐝀', '𐝕')) and module.quantity_kind('𐝠') is None and module.quantity_kind('𐘀') is None)
check('regression_HT129_fraction_tail_recognized', by_id['HT129:0']['unrecognized_amount_tail'] == [])
incomplete = deepcopy(overlay)
incomplete['blocks'] = [b for b in incomplete['blocks'] if b['id'] != 'HT86a_lower']
check('regression_missing_block_does_not_still_claim_rejection', module.scope_audit(incomplete, corpus)['restricted_single_block_model'] == 'not_rejected_by_the_supplied_block_mapping')
crossing = deepcopy(overlay)
b = next(b for b in crossing['blocks'] if b['id'] == 'HT86a_upper')
t = corpus['HT86a']['transliteratedWords']
b['end_index_exclusive'] = len(t)
b['label_indices'] = [i for i, v in enumerate(t) if i != b['header_index'] and lexical(v)]
b['labels'] = [t[i] for i in b['label_indices']]
rejected = False
try:
    module.scope_audit(crossing, corpus)
except RuntimeError as e:
    rejected = 'divider' in str(e)
check('regression_block_cannot_cross_mapped_physical_rule', rejected)
overlap = deepcopy(overlay)
overlap['family_witnesses'][0]['allowed_graphic_families'].append('AB120_compound_family')
check('family_uncertainty_including_both_families_blocks_rejection',
      module.family_audit(overlap, derived)['restricted_invariant_graphic_family_model'] == 'not_rejected_by_supplied_evidence')

literal = [r for r in derived if r['tier'] == 'literal']
conflict_pairs = [
    {'label': a['label'], 'a': a['id'], 'b': b['id'], 'form_a': a['commodity'], 'form_b': b['commodity'],
     'same_mapped_object': a['object'] == b['object'],
     'either_pair_index_flagged': a['label_or_commodity_index_flag'] or b['label_or_commodity_index_flag']}
    for a, b in combinations(literal, 2) if a['label'] == b['label'] and a['commodity'] != b['commodity']
]
out = {
    'status': 'passed' if all(c['passed'] for c in checks) else 'failed',
    'checks_passed': sum(c['passed'] for c in checks), 'checks_total': len(checks),
    'method': 'Independent commodity-centered census; no production extractor or prior sampler called',
    'input_digests': {str(p.relative_to(BASE)): hashlib.sha256(p.read_bytes()).hexdigest() for p in FILES.values()},
    'independently_derived_counts': {k: {a: b for a, b in v.items() if a != 'collisions'} for k, v in branches.items()},
    'literal_conflicting_witness_pairs': conflict_pairs,
    'checks': checks,
    'limits': 'Checks verify the declared data transformation and specific regression fixes, not source truth, decipherment, historical identity or action/role semantics.',
}
(HERE / 'REVIEW_CHECKS.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': out['status'], 'passed': out['checks_passed'], 'total': out['checks_total'],
                  'literal_conflicting_witness_pairs': len(conflict_pairs),
                  'failed': [c['name'] for c in checks if not c['passed']]}, ensure_ascii=False))
raise SystemExit(0 if out['status'] == 'passed' else 1)
