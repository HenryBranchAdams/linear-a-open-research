#!/usr/bin/env python3
"""Derive KO face/word crossings from a newly source-audited sign map.

The source map is a human transcription of critical plates, not automatic
epigraphic recognition. Sound values and conventional word spans are inherited.
"""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def run():
    observations = json.loads((ROOT / 'data/source_observations.json').read_text())
    corpus = json.loads((ROOT / 'data/discovery_snapshot.json').read_text())
    ko = observations['witnesses']['KOZa1']
    regions = ko['physical_regions']
    source_tokens = [token for region in regions for token in region['tokens']]
    source_indices = [i for region in regions for i in region['global_token_indices']]
    if source_indices != list(range(len(source_tokens))):
        raise ValueError('Source indices must cover one ordered sign stream exactly once')
    lexical = [word for word in corpus['KOZa1']['transliteratedWords'] if word not in {'\n', '\U00010101', '—'}]
    corpus_tokens = [token for word in lexical for token in word.split('-')]
    if source_tokens != corpus_tokens:
        raise ValueError('Source physical map does not match the retained conventional corpus sequence')
    indexed_words = ko['conventional_word_spans']
    word_stream = []
    for word in indexed_words:
        token_values = [source_tokens[i] for i in word['token_indices']]
        if '-'.join(token_values) != word['form']:
            raise ValueError('Word-span map does not reconstruct its stated conventional form')
        word_stream += word['token_indices']
    if word_stream != list(range(len(source_tokens))):
        raise ValueError('Conventional words do not partition sign stream exactly once')
    edges = []
    for left, right in zip(regions, regions[1:]):
        after = left['global_token_indices'][-1]
        split = [w for w in indexed_words if min(w['token_indices']) <= after < max(w['token_indices'])]
        edges.append({
            'left_region': left['region'], 'right_region': right['region'],
            'physical_boundary_after_global_index': after,
            'conventional_word_boundary': not split,
            'split_words': [{
                'form': w['form'],
                'left_portion': [source_tokens[i] for i in w['token_indices'] if i <= after],
                'right_portion': [source_tokens[i] for i in w['token_indices'] if i > after],
            } for w in split],
        })
    contradictions = [e for e in edges if not e['conventional_word_boundary']]
    # Crossings are calculated above. The investigator's hand-entered crossing
    # list is used only as a distinct consistency check here.
    declared = {(x['form'], x['global_boundary_after_index']) for x in ko['crossings']}
    derived = {(w['form'], e['physical_boundary_after_global_index']) for e in contradictions for w in e['split_words']}
    if declared != derived:
        raise ValueError('Independently derived crossings disagree with source-audit annotation')
    sy = observations['witnesses']['SYZa2']
    b = next(x for x in sy['physical_regions'] if x['region'] == 'b')
    raw_one_positions = [i for i, t in enumerate(corpus['SYZa2']['transliteratedWords']) if t == '1']
    results = {
        'iteration': 33, 'experiment': 'R33-BOUNDARY',
        'source_observations_sha256': hashlib.sha256((ROOT / 'data/source_observations.json').read_bytes()).hexdigest(),
        'ko_sign_count': len(source_tokens), 'ko_conventional_word_count': len(indexed_words),
        'source_map_matches_inherited_sign_stream': True,
        'physical_boundaries': edges,
        'restricted_model': 'Every external-face boundary is also a word/phrase boundary under the retained conventional segmentation.',
        'restricted_model_contradiction_count': len(contradictions),
        'restricted_model_disposition': 'rejected_on_KO_control' if contradictions else 'not_rejected_here',
        'contradictions_depend_on_disputed_DU_314_RE_reading': False,
        'sy2_scope': {
            'region_b_endpoint_is_physical': b['physical_region_endpoint_after_302'],
            'independent_sentence_or_inscription_END_available': b['sentence_or_whole_inscription_endpoint_after_302_independently_established'],
            'other_inscribed_region': sy['known_other_inscribed_region_after_b_in_edition_layout'],
            'b_to_d_grammatical_link': 'unresolved',
            'region_types_match_KO_external_faces': sy['physical_regions_are_separate_vertical_faces'],
            'terminal_phrase_equivalence_test': 'gated_out_without_independent_comparable_scope',
            'actual_SY2_boundary_could_be_linguistic': 'not excluded; needs inscription-specific evidence',
        },
        'sy2_raw_numeral_one_positions': raw_one_positions,
        'sy2_critical_numeral_count': sum(x.get('numeral_count_in_critical_overlay', 0) for x in sy['physical_regions']),
        'numeral_correction_basis': 'Original/revised edition divider notation and apparatus, not this count.',
        'semantic_scope': 'No individual-word translation, sign-function resolution, action, or participant-role assignment is derived.',
    }
    (ROOT / 'results').mkdir(exist_ok=True)
    (ROOT / 'results/boundary_audit.json').write_text(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'signs': len(source_tokens), 'cross_face_words': sorted(w[0] for w in derived),
                      'physical_boundary_rule': results['restricted_model_disposition']}))
    return results


if __name__ == '__main__':
    run()
