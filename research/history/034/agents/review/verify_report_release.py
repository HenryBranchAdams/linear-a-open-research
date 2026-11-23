#!/usr/bin/env python3
"""Bounded report/registry checks; extraction of the package is checked separately."""
from pathlib import Path
import hashlib
import json
import re

BASE = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
checks = []


def add(name, value, detail=None):
    checks.append({'name': name, 'passed': bool(value), 'detail': detail})


for name, inherited_count, current_count in (
    ('claims', 67, 73), ('experiments', 18, 22), ('sources', 35, 55)
):
    previous = json.loads((BASE / 'history' / f'iteration33_{name}.json').read_text())
    current = json.loads((BASE / 'registry' / f'{name}.json').read_text())
    old = previous if isinstance(previous, list) else previous[name]
    new = current if isinstance(current, list) else current[name]
    add(name + '_counts', len(old) == inherited_count and len(new) == current_count,
        {'inherited': len(old), 'current': len(new), 'added': len(new) - len(old)})
    add(name + '_inherited_prefix_unchanged', new[:len(old)] == old)
    identifiers = [r.get('id', r.get('claim_id', r.get('experiment_id', r.get('source_id')))) for r in new]
    add(name + '_record_ids_present_and_unique', all(identifiers) and len(identifiers) == len(set(identifiers)))

report_path = BASE / 'REPORT.md'
report = report_path.read_text()
add('report_continuity_counts', bool(re.search(r'giving\s*73\s+claims\s+and\s*22\s+experiments', report)))
coverage = json.loads((BASE / 'results/coverage_results.json').read_text())
corpus = json.loads((BASE / 'data/discovery_snapshot.json').read_text())
for row in coverage['selected_records']:
    source = corpus[row['record']]
    expected = {
        'indexed_token_slots': len(source['transliteratedWords']),
        'nonblank_indexed_tokens': sum(bool(s.strip()) for s in source['transliteratedWords']),
        'raw_token_slots': len(source['words']),
        'nonblank_raw_tokens': sum(bool(s.strip()) for s in source['words']),
    }
    add('coverage_slots_' + row['record'], all(row[k] == v for k, v in expected.items()))
add('coverage_no_negative_absence_or_new_discovery', coverage['negative_lexical_absence_inference_allowed'] is False and coverage['new_ancient_objects_discovered'] == 0)

result = {
    'status': 'passed' if all(c['passed'] for c in checks) else 'failed',
    'checks': checks,
    'report_sha256': hashlib.sha256(report_path.read_bytes()).hexdigest(),
    'scope': 'Registry continuity and independently recomputed coverage counts. Scientific wording was read and reviewed separately; these checks do not assess source truth.',
    'release_extraction_verification': 'Performed separately by the root release validator; not asserted by these registry and report checks.',
}
(HERE / 'REPORT_REVIEW_CHECKS.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'passed': sum(c['passed'] for c in checks), 'total': len(checks)}))
raise SystemExit(0 if result['status'] == 'passed' else 1)
