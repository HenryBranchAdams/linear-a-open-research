#!/usr/bin/env python3
"""Context-conditioned diagnostic for the inherited HT86/95 cohort.

No quantity values or proposed translations enter the score. This implements
the bounded iteration-25 label rule independently, then adds source-defined
archaeological pools. Monte Carlo frequencies are descriptive, not p-values.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse
import hashlib
import json
import random
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SHA = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
SKIP = {'\n', '\U00010101', '—'}
DAMAGE = '\U0001076b'
OPERATORS = {'KI-RO', 'KU-RO', 'PO-TO-KU-RO', 'SA-RA₂'}
WITHHOLD = {'QE-RA₂-U', 'QA-RA₂-WA'}
FRACTIONS = {'¹⁄₂', '¹⁄₄', '³⁄₄', '¹⁄₈', '¹⁄₅', '²⁄₅', '³⁄₅', '⁴⁄₅', '¹⁄₃', '²⁄₃'}
COMMODITIES = {'GRA', 'VIN', 'OLE', 'OLIV', 'CYP', 'VIR', 'OVIS', 'CAP', 'BOS', 'SUS'}
TARGET = ('HT86', 'HT95')


def flagged(token):
    return DAMAGE in token or any(c in token for c in '[]?')


def is_label(token):
    return ('-' in token and '+' not in token and token not in OPERATORS
            and re.fullmatch(r'[A-Z0-9*₀-₉-]+', token) is not None)


def extract_rows(key, record):
    """Keep indexed entries and source positions; do not repair their values."""
    tokens = record.get('transliteratedWords') or []
    raw = record.get('words') or []
    rows = []
    for index, label in enumerate(tokens):
        if not is_label(label):
            continue
        j = index + 1
        while j < len(tokens) and tokens[j] in SKIP:
            j += 1
        commodity = None
        if j < len(tokens) and tokens[j].split('+')[0] in COMMODITIES:
            commodity = tokens[j]
            j += 1
            while j < len(tokens) and tokens[j] in SKIP:
                j += 1
        k = j
        while k < len(tokens) and (tokens[k].isdigit() or tokens[k] in FRACTIONS):
            k += 1
        if k == j:
            continue
        rows.append({
            'record': key, 'label': label, 'token_index': index,
            'explicit_commodity': commodity, 'amount_tokens': tokens[j:k],
            'amount_start_index': j, 'amount_end_index_exclusive': k,
            'raw_flag': any(flagged(s) for s in raw[index:k]),
            'raw_span_available': len(raw) >= k,
            'following_unparsed_token': tokens[k] if k < len(tokens) else None,
        })
    return rows


def match_records(source_id, corpus):
    # Source HT154A and HT154 have distinct museum IDs in GORILA. The frozen
    # HT154* fragment keys do not provide that crosswalk: no guessed mapping.
    if source_id in {'HT154', 'HT154A'}:
        return [], 'unresolved_154_catalogue_crosswalk'
    exact = [k for k in corpus if k == source_id]
    faces = [k for k in corpus if re.fullmatch(re.escape(source_id) + r'[ab]', k)]
    if exact or faces:
        return sorted(exact + faces), 'exact_source_id_with_explicit_a_b_face_suffix'
    if source_id == 'HT123':
        joined = [k for k in corpus if re.fullmatch(r'HT123\+124[ab]?', k)]
        if joined:
            return sorted(joined), 'frozen_index_join_HT123_plus_HT124'
    return [], 'source_id_not_resolved_in_frozen_index'


def pool_definitions(meta):
    r7 = meta['room_7']; r9 = meta['room_9']
    return {
        'room7_certain': list(r7['certain']),
        'room7_with_hypothetical': r7['certain'] + r7['hypothetical'],
        'both_rooms_certain': r7['certain'] + r9['certain'],
        'both_rooms_with_uncertain': (r7['certain'] + r7['hypothetical']
                                      + r9['certain'] + r9['hypothetical']
                                      + meta['room_7_or_9']['ambiguous']),
    }


def make_pool(source_ids, corpus, rows, sensitivity):
    omitted = WITHHOLD | ({'MI-NU-TE'} if sensitivity == 'exclude_MI_NU_TE' else set())
    strict = sensitivity == 'exclude_raw_flagged_spans'
    sets = {}; coverage = []
    for source_id in source_ids:
        record_keys, mapping = match_records(source_id, corpus)
        chosen = [r for k in record_keys for r in rows[k]
                  if r['label'] not in omitted
                  and (not strict or (not r['raw_flag'] and r['raw_span_available']))]
        members = {r['label'] for r in chosen}
        coverage.append({
            'source_id': source_id, 'record_keys': record_keys, 'mapping': mapping,
            'eligible_label_count': len(members),
            'status': ('unresolved' if not record_keys else
                       'informative' if members else 'resolved_no_eligible_labels'),
            'contains_any_raw_damage_marker': any(
                flagged(t) for k in record_keys for t in corpus[k].get('words', [])),
        })
        if members:
            sets[source_id] = members
    return sets, coverage


def pair_table(sets):
    table = []
    for a, b in combinations(sorted(sets), 2):
        shared = sorted(sets[a] & sets[b]); union = len(sets[a] | sets[b])
        table.append({'a': a, 'b': b, 'overlap': len(shared), 'common': shared,
                      'n_a': len(sets[a]), 'n_b': len(sets[b]),
                      'jaccard': len(shared) / union if union else 0})
    table.sort(key=lambda x: (-x['overlap'], -x['jaccard'], x['a'], x['b']))
    return table


def randomization(sets, seed, samples):
    keys = sorted(sets); lookup = {k: i for i, k in enumerate(keys)}
    ss = [set(sets[k]) for k in keys]
    degrees = [len(s) for s in ss]
    freq = Counter(t for s in ss for t in s)
    edges = [(i, t) for i, s in enumerate(ss) for t in sorted(s)]
    rng = random.Random(seed); n_edges = len(edges)
    attempted = accepted = 0
    def swap(count):
        nonlocal attempted, accepted
        for _ in range(count):
            attempted += 1
            x = rng.randrange(n_edges); y = rng.randrange(n_edges)
            i, a = edges[x]; j, b = edges[y]
            if i == j or a == b or b in ss[i] or a in ss[j]:
                continue
            ss[i].remove(a); ss[i].add(b)
            ss[j].remove(b); ss[j].add(a)
            edges[x] = (i, b); edges[y] = (j, a); accepted += 1
    swap(200 * n_edges)
    target_hist = Counter(); max_hist = Counter()
    target_indices = [lookup[x] for x in TARGET]
    for _ in range(samples):
        swap(20 * n_edges)
        overlap = len(ss[target_indices[0]] & ss[target_indices[1]])
        target_hist[overlap] += 1
        max_hist[max(len(a & b) for a, b in combinations(ss, 2))] += 1
    observed = len(sets[TARGET[0]] & sets[TARGET[1]])
    target_tail = sum(n for k, n in target_hist.items() if k >= observed)
    max_tail = sum(n for k, n in max_hist.items() if k >= observed)
    margins = (degrees == [len(s) for s in ss]
               and freq == Counter(t for s in ss for t in s))
    if not margins:
        raise AssertionError('Randomization changed margins')
    return {
        'seed': seed, 'samples': samples, 'incidences': n_edges,
        'burn_attempts': 200 * n_edges, 'attempts_between_samples': 20 * n_edges,
        'attempted_swaps': attempted, 'accepted_swaps': accepted,
        'margins_preserved': margins,
        'target_histogram': dict(sorted(target_hist.items())),
        'maximum_pair_histogram': dict(sorted(max_hist.items())),
        'target_tail_count': target_tail, 'maximum_pair_tail_count': max_tail,
        'target_tail_fraction_plus_one': (target_tail + 1) / (samples + 1),
        'maximum_pair_tail_fraction_plus_one': (max_tail + 1) / (samples + 1),
        'warning': 'Descriptive Markov-chain diagnostic; not a confirmatory p-value, identity probability, or proven uniform independent sample.',
    }


def run(samples=2000):
    raw = (ROOT / 'data/discovery_snapshot.json').read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_SHA:
        raise ValueError('Frozen corpus hash changed')
    corpus = json.loads(raw)
    meta = json.loads((ROOT / 'data/findspot_metadata.json').read_text())
    rows = {k: extract_rows(k, d) for k, d in corpus.items() if k.startswith('HT') and d['support'] == 'Tablet'}
    pools = pool_definitions(meta)
    result = {'iteration': 33, 'experiment': 'R33-CONTEXT', 'input_sha256': sha,
              'metadata_source': meta['source'], 'samples_per_chain': samples,
              'quantity_values_used_in_scoring': False,
              'withheld_labels': sorted(WITHHOLD),
              'row_extraction_scope': 'Inherited iteration25 bounded exact multi-sign quantified-label rule; no attempted general numerical parsing.',
              'catalogue_exclusions': ['HT154', 'HT154A'], 'pools': {},
              'limitations': [
                  'Already selected target; not independent discovery or preregistered inference.',
                  'Archaeological room is recovery context, not independently proved same event or original shelf.',
                  'Hand matching unavailable for target: do not invent a hand for HT95.',
                  'Heuristic labels can include common categories or compounds; not decoded personal names.',
                  'Inherited rule omits some lower-case and unrecognized fraction-only events; counts are method-specific.',
                  'Unflagged index spans do not certify intact or certain ancient readings.',
                  'Exact matching never merges Q forms or restores damaged words.',
                  'No transaction direction, historical-person identity, common quantity unit, or verb is inferred.',
              ]}
    for pi, (name, ids) in enumerate(pools.items()):
        branches = {}
        for si, sensitivity in enumerate(['baseline', 'exclude_MI_NU_TE', 'exclude_raw_flagged_spans']):
            sets, coverage = make_pool(ids, corpus, rows, sensitivity)
            table = pair_table(sets)
            target = next(r for r in table if {r['a'], r['b']} == set(TARGET))
            target['rank_by_overlap'] = 1 + sum(r['overlap'] > target['overlap'] for r in table)
            target['number_tied_at_target_overlap'] = sum(r['overlap'] == target['overlap'] for r in table)
            branch = {'source_id_count': len(ids), 'coverage': coverage,
                      'informative_objects': len(sets), 'pairs': len(table),
                      'label_types': len(set().union(*sets.values())),
                      'incidences': sum(map(len, sets.values())),
                      'sets': {k: sorted(v) for k, v in sorted(sets.items())},
                      'pair_table': table, 'target': target,
                      'label_frequency': dict(sorted(Counter(t for s in sets.values() for t in s).items())),
                      'chains': [randomization(sets, 330000 + pi * 100 + si * 10 + c, samples) for c in [1, 2]]}
            branches[sensitivity] = branch
            print(json.dumps({'pool': name, 'sensitivity': sensitivity,
                              'objects': len(sets), 'overlap': target['overlap'],
                              'max_tail_counts': [c['maximum_pair_tail_count'] for c in branch['chains']]}), flush=True)
        result['pools'][name] = branches
    out = ROOT / 'results'; out.mkdir(exist_ok=True)
    (out / 'cohort_context.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    (out / 'quantified_label_events.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    summary = {'experiment': result['experiment'], 'input_sha256': sha,
               'quantity_values_used_in_scoring': False,
               'branches': [{
                   'pool': p, 'sensitivity': s, 'source_id_count': b['source_id_count'],
                   'resolved_objects': sum(bool(c['record_keys']) for c in b['coverage']),
                   'informative_objects': b['informative_objects'], 'pairs': b['pairs'],
                   'target_overlap': b['target']['overlap'], 'target_rank': b['target']['rank_by_overlap'],
                   'target_ties': b['target']['number_tied_at_target_overlap'],
                   'target_common': b['target']['common'],
                   'chain_global_tail_counts': [c['maximum_pair_tail_count'] for c in b['chains']],
                   'chain_target_tail_counts': [c['target_tail_count'] for c in b['chains']],
                   'samples_per_chain': samples,
                   'unresolved_ids': [c['source_id'] for c in b['coverage'] if not c['record_keys']],
               } for p, branches in result['pools'].items() for s, b in branches.items()]}
    (out / 'cohort_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=2000)
    args = parser.parse_args()
    run(args.samples)
