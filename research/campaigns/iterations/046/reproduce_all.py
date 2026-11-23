#!/usr/bin/env python3
"""Rerun C046's four audits into temporary files and compare retained outputs.

Prints deterministic JSON to stdout. Does not write into the research packet.
The source overlays are human inputs; no semantic or epigraphic validation is
performed by this program.
"""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / 'semantics/data/discovery_snapshot.json'
EXPECTED_CORPUS = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def execute(name):
    with tempfile.TemporaryDirectory(prefix='linear_a_c046_') as folder:
        tmp = Path(folder)
        if name == 'accounts':
            script = ROOT / 'accounts/account_category_analysis.py'
            inputs = [CORPUS, ROOT / 'accounts/account_source_overlay.json']
            args = ['--corpus', str(inputs[0]), '--overlay', str(inputs[1]), '--output', str(tmp)]
            outputs = [
                (tmp / 'account_category_results.json', ROOT / 'accounts/results/account_category_results.json'),
                (tmp / 'sara_exact_contexts.json', ROOT / 'accounts/results/sara_exact_contexts.json'),
            ]
        elif name == 'semantics':
            script = ROOT / 'semantics/semantic_anchor_audit.py'
            inputs = [CORPUS, ROOT / 'semantics/data/navarre_corpus_e4cb48b.json', ROOT / 'semantics/CRITICAL_OVERLAY.json']
            args = ['--frozen', str(inputs[0]), '--newer', str(inputs[1]), '--overlay', str(inputs[2]), '--output', str(tmp / 'result.json')]
            outputs = [(tmp / 'result.json', ROOT / 'semantics/SEMANTIC_ANCHOR_RESULTS.json')]
        elif name == 'anchors':
            script = ROOT / 'anchors/audit_packet.py'
            inputs = [CORPUS, ROOT / 'anchors/READING_OVERLAYS.json']
            args = ['--corpus', str(inputs[0]), '--overlay', str(inputs[1]), '--output', str(tmp / 'result.json')]
            outputs = [(tmp / 'result.json', ROOT / 'anchors/AUDIT_OUTPUT.json')]
        elif name == 'rootsign':
            script = ROOT / 'rootsign/a646_audit.py'
            inputs = [CORPUS]
            args = [str(CORPUS), str(tmp / 'result.json')]
            outputs = [(tmp / 'result.json', ROOT / 'rootsign/A646_AUDIT_RESULTS.json')]
        else:
            raise ValueError(name)
        completed = subprocess.run(
            [sys.executable, '-I', '-B', str(script), *args],
            cwd=tmp, text=True, encoding='utf-8', capture_output=True, timeout=30,
        )
        if completed.returncode:
            raise RuntimeError(f'{name} failed: {completed.stderr[:2000]}')
        comparisons = []
        for generated, retained in outputs:
            left, right = generated.read_bytes(), retained.read_bytes()
            values_equal = json.loads(left) == json.loads(right)
            bytes_equal = left == right
            if not bytes_equal or not values_equal:
                raise RuntimeError(f'{name}: output mismatch for {retained.name}')
            comparisons.append({
                'retained_output': retained.relative_to(ROOT).as_posix(),
                'sha256': digest(retained), 'bytes': len(right),
                'byte_identical': bytes_equal, 'json_values_equal': values_equal,
            })
        return {
            'track': name, 'script': script.relative_to(ROOT).as_posix(),
            'script_sha256': digest(script),
            'inputs': [{'path': p.relative_to(ROOT).as_posix(), 'sha256': digest(p)} for p in inputs],
            'outputs': comparisons,
        }


def main():
    if digest(CORPUS) != EXPECTED_CORPUS:
        raise RuntimeError('Frozen corpus SHA256 changed')
    names = ['accounts', 'semantics', 'anchors', 'rootsign']
    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(execute, names))
    result = {
        'schema': 'C046-reproduction-v1', 'status': 'passed',
        'tracks': records, 'audit_count': len(records),
        'outputs_compared': sum(len(r['outputs']) for r in records),
        'scope': 'Exact computational reproduction in temporary directories. Source readings, scope choices, object identity, pictorial comparisons and semantic interpretations remain human inputs, not validated outputs.',
        'source_or_network_access_performed': False,
        'frozen_corpus_changed': False,
        'unused_ancient_validation_claimed': False,
        'qualitative_model_generator_rerun': False,
        'qualitative_model_generator_note': 'anchors/build_packet.py retains original workspace-dependent manual ledger construction. The portable audit recomputes census and summaries only.',
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
