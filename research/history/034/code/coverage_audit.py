#!/usr/bin/env python3
"""Bounded inventory check for existing Anetaki index entries."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, default=ROOT / 'results')
args = parser.parse_args()
path = ROOT / 'data/discovery_snapshot.json'
digest = hashlib.sha256(path.read_bytes()).hexdigest()
if digest != '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b':
    raise RuntimeError('Frozen input differs')
corpus = json.loads(path.read_text())
records = []
for key in ['KNZg57a', 'KNZg57b', 'KNZg58']:
    value = corpus[key]
    records.append({
        'record': key, 'support': value['support'],
        'indexed_token_slots': len(value['transliteratedWords']),
        'nonblank_indexed_tokens': sum(bool(t.strip()) for t in value['transliteratedWords']),
        'raw_token_slots': len(value['words']),
        'nonblank_raw_tokens': sum(bool(t.strip()) for t in value['words']),
        'complete_edition_transcription_claimed': False,
    })
result = {
    'experiment_id': 'R34-COVERAGE-GATE', 'input_sha256': digest,
    'corpus_index_records': len(corpus), 'selected_records': records,
    'new_ancient_objects_discovered': 0,
    'negative_lexical_absence_inference_allowed': False,
    'source_observations': 'sources/coverage_observations.json',
    'limit': 'Index record counts, object counts, inscription counts and sign counts are not interchangeable; no RILA-S1 crosswalk was constructed.',
}
args.output.mkdir(parents=True, exist_ok=True)
(args.output / 'coverage_results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(result, ensure_ascii=False, indent=2))
