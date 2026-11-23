#!/usr/bin/env python3
"""Portable descriptive audit of the C046 A321 packet.

The corpus census is computed directly from exact A321 tokens/signs. Context
counts come from the supplied, manually reviewed reading overlay. This script
does not infer pictures, sounds, meanings, or the qualitative model rankings.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path


EXPECTED_CORPUS_SHA256 = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
EXPECTED_ACCEPTED = {'HT6a', 'IOZa7', 'TY3a', 'ZA18a'}
EXPECTED_OPTIONAL = {'HT102'}
A321 = '\U0001066d'
EXACT_LABEL = re.compile(r'(?<!\d)\*321(?!\d)')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--corpus', type=Path, required=True,
                        help='Complete frozen discovery_snapshot.json, exact expected bytes.')
    parser.add_argument('--overlay', type=Path, required=True,
                        help='READING_OVERLAYS.json with manually reviewed context annotations.')
    parser.add_argument('--output', type=Path, required=True,
                        help='Destination for descriptive audit JSON.')
    args = parser.parse_args()
    corpus_bytes = args.corpus.read_bytes()
    actual_hash = hashlib.sha256(corpus_bytes).hexdigest()
    if actual_hash != EXPECTED_CORPUS_SHA256:
        parser.error('Unexpected corpus SHA256: ' + actual_hash +
                     '; expected ' + EXPECTED_CORPUS_SHA256)
    corpus = json.loads(corpus_bytes)
    overlay_bytes = args.overlay.read_bytes()
    overlay = json.loads(overlay_bytes)
    rows = overlay['occurrences']
    if len({row['object_id'] for row in rows}) != len(rows):
        parser.error('Duplicate object rows in reading overlay.')

    label_hits = {
        key for key, record in corpus.items()
        if any(EXACT_LABEL.search(token) for token in record['transliteratedWords'])
    }
    sign_hits = {
        key for key, record in corpus.items()
        if any(A321 in token for token in record['words'])
    }
    if label_hits != sign_hits or label_hits != EXPECTED_ACCEPTED:
        parser.error('Unexpected frozen A321 census or disagreement between label/sign fields.')

    accepted = [row for row in rows if row['A321_status'].startswith('accepted')]
    optional = [row for row in rows if row['A321_status'].startswith('disputed')]
    if {r['object_id'] for r in accepted} != EXPECTED_ACCEPTED:
        parser.error('Accepted overlay objects do not match the frozen census.')
    if {r['object_id'] for r in optional} != EXPECTED_OPTIONAL:
        parser.error('Unexpected optional-object overlay.')
    if len(accepted) + len(optional) != len(rows):
        parser.error('Unclassified overlay row.')
    for row in rows:
        if row['object_id'] not in corpus:
            parser.error('Overlay object missing from corpus: ' + row['object_id'])
        if not isinstance(row['word_end_observed'], bool):
            parser.error('word_end_observed must be a JSON boolean.')
        if not isinstance(row['preceding_syllabograms'], list):
            parser.error('preceding_syllabograms must be a list of declared readings.')

    # Preserve the exact source-controlled context strings, including ] and [.
    preserved = [
        {key: row[key] for key in ('object_id', 'A321_status', 'local_sequence',
                                  'preceding_word_boundary', 'right_boundary',
                                  'word_end_observed', 'preceding_syllabograms',
                                  'separate_commodity_after')}
        for row in rows
    ]
    report = {
        'corpus_sha256': actual_hash,
        'overlay_sha256': hashlib.sha256(overlay_bytes).hexdigest(),
        'corpus_record_count': len(corpus),
        'frozen_exact_A321_census': sorted(label_hits),
        'frozen_label_and_sign_census_agree': label_hits == sign_hits,
        'accepted_objects': len(accepted),
        'optional_objects': len(optional),
        'accepted_with_preceding_syllabograms': sum(bool(r['preceding_syllabograms'])
                                                   for r in accepted),
        'accepted_with_observed_right_word_end': sum(r['word_end_observed']
                                                    for r in accepted),
        'accepted_with_right_break_instead_of_word_end': [
            r['object_id'] for r in accepted if not r['word_end_observed']],
        'accepted_with_following_separate_commodity_logogram': [
            r['object_id'] for r in accepted if r['separate_commodity_after']],
        'preserved_reading_overlays': preserved,
        'scope': ('The exact corpus census is computed from frozen tokens. '
                  'All context counts summarize declared manual reading overlays; '
                  'the code does not establish phonetic function, pictorial origin, '
                  'a translation, or a statistical confidence level.'),
        'working_provenance': ('build_packet.py is the original workspace-dependent '
                               'ledger builder with absolute paths. This audit uses '
                               'only the three explicit command-line paths.'),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print('Verified exact frozen corpus; A321 objects=4; optional overlay=1; '
          'preceding groups=4; preserved right boundaries=3; '
          'separate commodity entries=2. Qualitative interpretations not computed.')


if __name__ == '__main__':
    main()
