#!/usr/bin/env python3
"""Verify retained calculations and cumulative continuity without rerunning MCMC."""
from contextlib import redirect_stdout
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import hashlib
import io
import json
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text())


def run():
    checks = []

    def check(name, value, detail=None):
        checks.append({'name': name, 'passed': bool(value), 'detail': detail})
        if not value:
            raise AssertionError(name)

    reviewer = subprocess.run([sys.executable, str(ROOT / 'agents/review/verify_results.py')],
                              cwd=ROOT, capture_output=True, text=True, check=True)
    review = read('agents/review/REVIEW_CHECKS.json')
    check('independent_reconstruction', review['status'] == 'passed' and
          review['checks_count'] == 193 and all(c['passed'] for c in review['checks']),
          '193 checks: extractor, memberships, all pair tables, ranks, histograms, physical crossings')

    before = (ROOT / 'results/boundary_audit.json').read_bytes()
    spec = spec_from_file_location('boundary_release_validation', ROOT / 'code/boundary_audit.py')
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    with redirect_stdout(io.StringIO()):
        mod.run()
    check('boundary_rerun_exact_bytes', before == (ROOT / 'results/boundary_audit.json').read_bytes())

    for name, count, oldcount, field in [('claims', 67, 62, 'claims'),
                                         ('experiments', 18, 16, None),
                                         ('sources', 35, 25, None)]:
        old = read(f'history/iteration32_{name}.json')
        new = read(f'registry/{name}.json')
        if field:
            old, new = old[field], new[field]
        check(f'{name}_all_prior_records_unchanged', len(old) == oldcount and
              len(new) == count and new[:oldcount] == old,
              {'prior': oldcount, 'current': count})
        check(f'{name}_unique_ids', len({x['id'] for x in new}) == len(new))

    raw = (ROOT / 'data/discovery_snapshot.json').read_bytes()
    corpus = json.loads(raw)
    overlay = read('data/critical_overlays_33.json')
    check('corpus_count_and_digest', len(corpus) == 1721 and
          sum(v['support'] == 'Stone vessel' for v in corpus.values()) == 60 and
          hashlib.sha256(raw).hexdigest() == overlay['frozen_input_sha256'])
    old_tokens = corpus['SYZa2']['transliteratedWords']
    patched = overlay['SYZa2']['minimal_divider_overlay']
    check('minimal_divider_overlay_changes_only_named_token',
          old_tokens == overlay['SYZa2']['raw_transliteratedWords'] and
          len(old_tokens) == len(patched) and
          [i for i, (a, b) in enumerate(zip(old_tokens, patched)) if a != b] == [3] and
          old_tokens[3] == '1' and patched[3] == 'DIVIDER')
    check('semantic_fields_remain_unresolved',
          overlay['semantic_result']['action'] is None and
          overlay['semantic_result']['participant_roles'] is None and
          all(v['function'] is None and v['grammatical_role'] is None
              for v in overlay['SYZa2']['sign_function'].values()))
    check('withdrawn_source_discrepancy_not_active_reading',
          'internal_publication_numbering_discrepancy' not in overlay['SYZa2'] and
          'publication_numbering_crosscheck' in overlay['SYZa2'] and
          bool(overlay['qa_corrections']))

    results = read('results/cohort_context.json')
    branches = [b for pool in results['pools'].values() for b in pool.values()]
    chains = [c for b in branches for c in b['chains']]
    check('complete_declared_design', len(branches) == 12 and len(chains) == 24 and
          all(c['samples'] == 2000 for c in chains) and
          sum(c['samples'] for c in chains) == 48000)
    check('all_production_margins_preserved', all(c['margins_preserved'] for c in chains))
    check('no_quantities_used_in_scoring', results['quantity_values_used_in_scoring'] is False)
    check('all_6089_pair_rows_retained', sum(len(b['pair_table']) for b in branches) == 6089)

    archive = ROOT / 'history/Linear_A_Iteration_32.zip'
    provenance = read('history/PREVIOUS_CHECKPOINT.json')
    check('previous_checkpoint_exact_bytes', archive.stat().st_size == provenance['bytes'] and
          hashlib.sha256(archive.read_bytes()).hexdigest() == provenance['sha256'])
    with zipfile.ZipFile(archive) as z:
        check('previous_zip_integrity', z.testzip() is None)
        for current, member in [
            ('data/discovery_snapshot.json', 'data/discovery_snapshot.json'),
            ('history/iteration32_claims.json', 'registry/claims.json'),
            ('history/iteration32_experiments.json', 'registry/experiments.json'),
            ('history/iteration32_sources.json', 'registry/sources.json'),
        ]:
            check('previous_archive_matches_' + current.replace('/', '_'),
                  (ROOT / current).read_bytes() == z.read('Linear_A_Iteration_32/' + member))

    out = {
        'iteration': 33, 'status': 'passed',
        'independent_review_checks': 193,
        'release_validation_checks': len(checks),
        'checks': checks,
        'production_chains_rerun_by_validation': False,
        'scope': 'Retained result reconstruction, exact small-boundary rerun, cumulative preservation, semantic unknownness, previous archive integrity and continuity. No independent epigraphic autopsy or proof of sampler mixing.',
    }
    (ROOT / 'results/validation.json').write_text(json.dumps(out, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: out[k] for k in ['status', 'independent_review_checks', 'release_validation_checks', 'production_chains_rerun_by_validation']}))
    return out


if __name__ == '__main__':
    run()
