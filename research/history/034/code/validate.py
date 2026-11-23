#!/usr/bin/env python3
"""Portable preservation, reproduction and independent-review validation."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
checks = []


def check(name, value, detail=None):
    checks.append({'name': name, 'passed': bool(value), 'detail': detail})


def read(path):
    return json.loads((ROOT / path).read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


raw = ROOT / 'data/discovery_snapshot.json'
check('frozen_snapshot_digest', digest(raw) == '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b')
check('snapshot_records', len(read('data/discovery_snapshot.json')) == 1721)
counts = {}
registries = {}
for name, old_n, new_n in [('claims', 67, 73), ('experiments', 18, 22), ('sources', 35, 55)]:
    old = read(f'history/iteration33_{name}.json')
    new = read(f'registry/{name}.json')
    old = old[name] if isinstance(old, dict) else old
    new = new[name] if isinstance(new, dict) else new
    check(name + '_counts', len(old) == old_n and len(new) == new_n)
    check(name + '_unchanged_prefix', new[:old_n] == old)
    check(name + '_unique_ids', len({x['id'] for x in new}) == len(new))
    registries[name] = new
    counts[name] = {'inherited': old_n, 'added': new_n - old_n, 'current': new_n}
known_ids = {x['id'] for group in registries.values() for x in group}
for claim in registries['claims'][67:]:
    paths = [claim['evidence_path']] + claim.get('additional_evidence_paths', [])
    check(claim['id'] + '_portable_evidence_paths', all((ROOT / p).is_file() for p in paths))
    check(claim['id'] + '_dependencies_resolve', all(d in known_ids for d in claim.get('dependencies', [])))

previous = read('history/previous_checkpoint.json')
archive = ROOT / previous['archive']
check('previous_archive_bytes_and_sha', archive.stat().st_size == previous['bytes'] and digest(archive) == previous['sha256'])
with zipfile.ZipFile(archive) as z:
    check('previous_archive_crc', z.testzip() is None)
    for name in ['claims', 'experiments', 'sources']:
        old_bytes = z.read(f'Linear_A_Iteration_33/registry/{name}.json')
        check(name + '_historical_copy_matches_prior_archive', old_bytes == (ROOT / f'history/iteration33_{name}.json').read_bytes())
    check('snapshot_matches_prior_archive', raw.read_bytes() == z.read('Linear_A_Iteration_33/data/discovery_snapshot.json'))
for name in ['DO_NOT_REUSE', 'HISTORY', 'CHANGELOG']:
    check(name + '_append_only_context', (ROOT / f'context/{name}.md').read_text().startswith((ROOT / f'history/iteration33_{name}.md').read_text()))
check('research_protocol_unchanged', (ROOT / 'context/RESEARCH_PROTOCOL.md').read_bytes() == (ROOT / 'history/iteration33_RESEARCH_PROTOCOL.md').read_bytes())

overlay = read('data/critical_commodity_contexts.json')
source_ids = {s['id'] for s in overlay['source_ledger']}
check('critical_source_ids_resolve', all(s in source_ids for w in overlay['direct_witnesses'] + overlay['family_witnesses'] for s in w['sources']))
check('all_source_blocks_have_source', all(b['source'] in source_ids for b in overlay['blocks']))
for folder, ledger, observations in [
    ('archive_context', 'source_ledger.json', 'observations.json'),
    ('role_anchors', 'SOURCE_LEDGER.json', 'CANDIDATE_OBSERVATIONS.json'),
]:
    check(folder + '_ledgers_present_and_json', isinstance(read(f'agents/{folder}/{ledger}'), dict) and isinstance(read(f'agents/{folder}/{observations}'), dict))

production_runs = []
with tempfile.TemporaryDirectory(prefix='lineara34_verify_') as temp:
    out = Path(temp)
    for script in ['commodity_context_audit.py', 'coverage_audit.py']:
        run = subprocess.run([sys.executable, str(ROOT / 'code' / script), '--output', str(out)], capture_output=True, text=True, cwd=ROOT)
        check(script + '_reproduces_successfully', run.returncode == 0, run.stderr[-1500:] if run.returncode else None)
        production_runs.append({'script': script, 'returncode': run.returncode})
    for name in ['commodity_context_rows.json', 'commodity_context_omissions.json', 'commodity_context_results.json', 'graphic_family_results.json', 'source_scope_results.json', 'coverage_results.json']:
        check(name + '_exact_reproduction', (out / name).is_file() and (out / name).read_bytes() == (ROOT / 'results' / name).read_bytes())

review_runs = []
for script, output in [('verify_results.py', 'REVIEW_CHECKS.json'), ('verify_report_release.py', 'REPORT_REVIEW_CHECKS.json')]:
    run = subprocess.run([sys.executable, str(ROOT / 'agents/review' / script)], capture_output=True, text=True, cwd=ROOT)
    parsed = read(f'agents/review/{output}')
    check(script + '_independent_review_passes', run.returncode == 0 and parsed['status'] == 'passed', run.stderr[-1500:] if run.returncode else None)
    review_runs.append({'script': script, 'returncode': run.returncode, 'stdout': run.stdout.strip()})
review = read('agents/review/REVIEW_CHECKS.json')
check('independent_checks_111', review['checks_passed'] == review['checks_total'] == 111)
report_review = read('agents/review/REPORT_REVIEW_CHECKS.json')
check('report_registry_checks_14', len(report_review['checks']) == 14 and all(c['passed'] for c in report_review['checks']))
check('report_review_digest_current', report_review['report_sha256'] == digest(ROOT / 'REPORT.md'))
result = {
    'iteration': 34, 'status': 'passed' if all(c['passed'] for c in checks) else 'failed',
    'checks_passed': sum(c['passed'] for c in checks), 'checks_total': len(checks),
    'registry_counts': counts, 'snapshot_sha256': digest(raw),
    'previous_checkpoint': previous, 'production_runs': production_runs, 'independent_review_runs': review_runs,
    'checks': checks,
    'limits': 'Preservation and reproduction only. Human source observations and role interpretations are not authenticated by code. Full external sources are not part of the new payload.',
}
print(json.dumps(result, ensure_ascii=False, indent=2))
raise SystemExit(0 if result['status'] == 'passed' else 1)
