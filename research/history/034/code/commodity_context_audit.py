#!/usr/bin/env python3
"""Bounded syntactic adjacency audit; no semantic values or direction inferred."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SHA = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
BASES = {'GRA', 'VIN', 'OLE', 'OLIV', 'CYP', 'VIR', 'OVIS', 'CAP', 'BOS', 'SUS', 'TELA', 'LANA', 'FAR', 'FIC'}
OPERATORS = {'KU-RO', 'KI-RO', 'PO-TO-KU-RO'}
BOUNDARIES = {'\n', '\U00010101', '—'}
DAMAGE = '\U0001076b'
FRACTIONS = {'¹⁄₂', '¹⁄₄', '³⁄₄', '¹⁄₈', '¹⁄₅', '²⁄₅', '³⁄₅', '⁴⁄₅', '¹⁄₃', '²⁄₃'}
# Unicode's Linear A chart, p8, explicitly groups U+10740–U+10755 as
# fractions/compound fractions. Recognize membership only, never a value.
# https://www.unicode.org/charts/PDF/U10600.pdf (accessed 2026-10-16)
FRACTION_SIGNS = frozenset(chr(n) for n in range(0x10740, 0x10756))
LABEL = re.compile(r'[A-Za-z0-9*₀-₉]+(?:-[A-Za-z0-9*₀-₉]+)+\Z')
NUMBER = re.compile(r'(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)\Z')


def is_label(token):
    return isinstance(token, str) and bool(LABEL.fullmatch(token))


def is_commodity(token):
    return isinstance(token, str) and token.split('+')[0] in BASES


def quantity_kind(token):
    if NUMBER.fullmatch(token):
        return 'printed_number_value_not_interpreted'
    if token in FRACTIONS:
        return 'printed_fraction_value_not_interpreted'
    if token and all(c in FRACTION_SIGNS for c in token):
        return 'uninterpreted_Linear_A_fraction_signs'
    return None


def flagged(token):
    return DAMAGE in token or any(c in token for c in '[]?\u0323')


def physical_object(record):
    # Only explicit a/b face suffixes collapse; no guessed join crosswalk.
    return re.sub(r'(?<=\d)[ab]$', '', record)


def extract(corpus):
    rows, omitted, mismatches = [], [], []
    keys = sorted(k for k, v in corpus.items() if k.startswith('HT') and v.get('support') == 'Tablet')
    for key in keys:
        rec = corpus[key]
        tokens, raw = rec.get('transliteratedWords') or [], rec.get('words') or []
        aligned = len(tokens) == len(raw)
        if not aligned:
            mismatches.append({'record': key, 'indexed_length': len(tokens), 'raw_length': len(raw)})
        for i, label in enumerate(tokens):
            if not is_label(label):
                continue
            j = i + 1
            while j < len(tokens) and tokens[j] == '\n':
                j += 1
            if j == len(tokens) or not is_commodity(tokens[j]):
                omitted.append({'record': key, 'label_index': i, 'label': label,
                                'reason': 'no_allowed_adjacent_commodity_even_after_newlines',
                                'next_non_newline': tokens[j] if j < len(tokens) else None})
                continue
            k = j + 1
            while k < len(tokens) and tokens[k] == '\n':
                k += 1
            if k == len(tokens) or quantity_kind(tokens[k]) is None:
                omitted.append({'record': key, 'label_index': i, 'label': label, 'commodity': tokens[j],
                                'reason': 'no_recognized_quantity_cue',
                                'next_non_newline': tokens[k] if k < len(tokens) else None})
                continue
            end = k + 1
            while end < len(tokens) and tokens[end] not in BOUNDARIES and not is_label(tokens[end]) and not is_commodity(tokens[end]):
                end += 1
            amount = tokens[k:end]
            direct = j == i + 1 and k == i + 2
            raw_label = raw[i] if aligned else None
            raw_commodity = raw[j] if aligned else None
            pair_flag = flagged(label) or flagged(tokens[j]) or (aligned and (flagged(raw_label) or flagged(raw_commodity)))
            whole_flag = any(flagged(s) for s in tokens[i:end]) or (aligned and any(flagged(s) for s in raw[i:end]))
            rows.append({
                'id': f'{key}:{i}', 'record': key, 'object': physical_object(key),
                'label': label, 'commodity': tokens[j], 'commodity_base': tokens[j].split('+')[0],
                'label_index': i, 'commodity_index': j, 'quantity_index': k,
                'quantity_end_exclusive': end, 'tier': 'literal' if direct else 'newline_only',
                'original_index_span': tokens[i:end],
                'raw_alignment_known': aligned, 'raw_span': raw[i:end] if aligned else None,
                'raw_label': raw_label, 'raw_commodity': raw_commodity,
                'label_or_commodity_index_flag': bool(pair_flag), 'whole_span_index_flag': bool(whole_flag),
                'amount_tokens_uninterpreted': amount,
                'quantity_cue_kind': quantity_kind(tokens[k]),
                'unrecognized_amount_tail': [s for s in amount[1:] if quantity_kind(s) is None],
                'operator_control': label in OPERATORS,
                'source_grade': 'index_only_unless_separately_verified',
            })
    return keys, rows, omitted, mismatches


def summarize(rows):
    by_label = defaultdict(list)
    for row in rows:
        by_label[row['label']].append(row)
    collisions = []
    for label, occurrences in sorted(by_label.items()):
        commodities = sorted({r['commodity'] for r in occurrences})
        if len(commodities) > 1:
            collisions.append({
                'label': label, 'commodities': commodities,
                'commodity_bases': sorted({r['commodity_base'] for r in occurrences}),
                'operator_control': label in OPERATORS,
                'witnesses': [{'id': r['id'], 'record': r['record'], 'commodity': r['commodity'],
                               'tier': r['tier'], 'pair_flag': r['label_or_commodity_index_flag'],
                               'whole_span_flag': r['whole_span_index_flag']} for r in occurrences],
            })
    return {
        'occurrences': len(rows), 'records': len({r['record'] for r in rows}),
        'physical_objects_under_explicit_face_rule': len({r['object'] for r in rows}),
        'labels': len(by_label), 'colliding_labels': len(collisions),
        'colliding_labels_outside_operator_control_set': sum(not r['operator_control'] for r in collisions),
        'collisions': collisions,
    }


def scope_audit(overlay, corpus):
    cohort = set(overlay['cohort'])
    results = []
    for block in overlay['blocks']:
        tokens = corpus[block['record']]['transliteratedWords']
        start, end = block['start_index'], block['end_index_exclusive']
        if not (0 <= start <= block['header_index'] < end <= len(tokens)):
            raise RuntimeError(f'Invalid block range: {block["id"]}')
        if tokens[block['header_index']] != block['header']:
            raise RuntimeError(f'Header differs: {block["id"]}')
        actual_indices = [i for i in range(start, end) if i != block['header_index'] and is_label(tokens[i])]
        if actual_indices != block['label_indices'] or [tokens[i] for i in actual_indices] != block['labels']:
            raise RuntimeError(f'Block labels differ: {block["id"]}')
        if not start <= block['commodity_index'] < end or tokens[block['commodity_index']] != block['commodity_scope']:
            raise RuntimeError(f'Block commodity differs: {block["id"]}')
        if 'physical_divider_index' in block:
            boundary = block['physical_divider_index']
            if tokens[boundary] != '—' or start < boundary < end:
                raise RuntimeError(f'Block crosses source-mapped divider: {block["id"]}')
        results.append({
            'id': block['id'], 'record': block['record'], 'header': block['header'],
            'commodity_scope': block['commodity_scope'],
            'retained_cohort_members': sorted(cohort.intersection(block['labels'])),
            'all_labels': block['labels'], 'scope_status': block['scope_status'],
        })
    r86 = [r for r in results if r['record'] == 'HT86a']
    r95 = [r for r in results if r['record'] == 'HT95a']
    groups = [set(r['retained_cohort_members']) for r in r86]
    union_matches = set().union(*groups) == cohort
    disjoint = all(not (a & b) for i, a in enumerate(groups) for b in groups[i + 1:])
    split_supported = union_matches and disjoint and sum(bool(g) for g in groups) >= 2
    return {
        'cohort': sorted(cohort), 'blocks': results,
        'HT86a_block_sizes': [len(r['retained_cohort_members']) for r in r86],
        'HT95a_block_sizes': [len(r['retained_cohort_members']) for r in r95],
        'HT86a_union_is_cohort': union_matches,
        'HT86a_blocks_disjoint_for_cohort': disjoint,
        'restricted_single_block_model': 'contradicted_by_HT86a_source_layout' if split_supported else 'not_rejected_by_the_supplied_block_mapping',
        'HT95b': overlay['HT95b_limit'],
        'role_result': 'no_action_or_participant_role_identified',
    }


def family_audit(overlay, rows):
    verified = []
    for witness in overlay.get('family_witnesses', []):
        found = [r for r in rows if r['id'] == witness['row_id']]
        if len(found) != 1:
            raise RuntimeError(f'Family witness missing: {witness}')
        row = found[0]
        for field in ['label', 'commodity', 'raw_label', 'raw_commodity']:
            if row[field] != witness[field]:
                raise RuntimeError(f'Family witness differs in {field}: {witness}')
        if row['tier'] != 'literal':
            raise RuntimeError('Family witness not literally adjacent')
        verified.append(witness)
    labels = {w['label'] for w in verified}
    family_sets = [set(w['allowed_graphic_families']) for w in verified]
    enough = len(family_sets) >= 2 and len(labels) == 1 and all(family_sets)
    common = set.intersection(*family_sets) if enough else None
    return {
        'selection': overlay.get('family_followup_status'), 'witnesses': verified,
        'common_allowed_graphic_families': sorted(common) if common is not None else None,
        'restricted_invariant_graphic_family_model': f'rejected_for_{next(iter(labels))}' if enough and not common else 'not_rejected_by_supplied_evidence',
        'raw_VIR_question_mark_alias_preserved': True,
        'personal_name_or_actor_role_established': False,
        'limit': 'Source-graded graphic-family contrast; no full resolution of the anthropomorphic variant or of the indexed alias provenance.',
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=ROOT / 'results')
    args = parser.parse_args()
    data_path = ROOT / 'data/discovery_snapshot.json'
    sha = hashlib.sha256(data_path.read_bytes()).hexdigest()
    if sha != EXPECTED_SHA:
        raise RuntimeError('Frozen input digest mismatch')
    corpus = json.loads(data_path.read_text())
    keys, rows, omitted, mismatches = extract(corpus)
    overlay = json.loads((ROOT / 'data/critical_commodity_contexts.json').read_text())
    for witness in overlay['direct_witnesses']:
        found = [r for r in rows if r['id'] == witness['row_id']]
        if len(found) != 1:
            raise RuntimeError(f'Critical witness missing: {witness}')
        row = found[0]
        for field in ['label', 'commodity', 'raw_label', 'raw_commodity']:
            if row[field] != witness[field]:
                raise RuntimeError(f'Critical witness differs in {field}: {witness}')
        if row['tier'] != 'literal':
            raise RuntimeError('Critical witness not literally adjacent')
        row['source_grade'] = witness['source_grade']
        row['source_observation_id'] = witness['observation_id']
    summaries = {}
    for tier in ['literal', 'literal_plus_newline']:
        subset = [r for r in rows if tier != 'literal' or r['tier'] == 'literal']
        for sensitivity in ['all', 'pair_index_unflagged', 'whole_span_index_unflagged']:
            chosen = subset
            if sensitivity != 'all':
                flag = 'label_or_commodity_index_flag' if sensitivity == 'pair_index_unflagged' else 'whole_span_index_flag'
                chosen = [r for r in subset if r['raw_alignment_known'] and not r[flag]]
            summaries[f'{tier}/{sensitivity}'] = summarize(chosen)
    verified = [r for r in rows if r['source_grade'] == 'edition_image_checked']
    result = {
        'experiment_id': 'R34-COMMODITY-CONTEXT', 'input_sha256': sha,
        'input_records': len(corpus), 'scanned_HT_tablet_records': len(keys),
        'method': 'Exact label to exact adjacent commodity-sign category; quantities uninterpreted; no probabilities',
        'retrospective_seed': ['HT86a DA-ME GRA+B', 'HT120 DA-ME GRA+K+L'],
        'summary_branches': summaries, 'verified_direct_result': summarize(verified),
        'omitted_candidate_reasons': dict(Counter(r['reason'] for r in omitted)),
        'raw_array_length_mismatches': mismatches,
        'unrecognized_amount_tail_rows': [r['id'] for r in rows if r['unrecognized_amount_tail']],
        'quantity_values_compared': False, 'historical_person_identity_established': False,
        'commodity_material_identity_established': False, 'action_or_participant_role_established': False,
    }
    args.output.mkdir(parents=True, exist_ok=True)
    for name, value in [('commodity_context_rows.json', rows), ('commodity_context_omissions.json', omitted),
                        ('commodity_context_results.json', result), ('source_scope_results.json', scope_audit(overlay, corpus)),
                        ('graphic_family_results.json', family_audit(overlay, rows))]:
        (args.output / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({
        'scanned_HT_tablet_records': len(keys),
        'literal': {k: v for k, v in summaries['literal/all'].items() if k != 'collisions'},
        'all_collision_labels': [c['label'] for c in summaries['literal/all']['collisions']],
        'verified_direct': result['verified_direct_result'],
        'raw_array_length_mismatches': len(mismatches),
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
