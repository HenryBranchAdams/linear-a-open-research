#!/usr/bin/env python3
"""Create/check a SHA-256 manifest of the extracted checkpoint's files."""
from pathlib import Path
import argparse
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'MANIFEST.json'


def inventory():
    result = {}
    for p in sorted(ROOT.rglob('*')):
        if p.is_symlink():
            raise ValueError('Checkpoint must not contain symbolic links: ' + str(p.relative_to(ROOT)))
        if not p.is_file() or p == MANIFEST or '__pycache__' in p.parts or p.suffix == '.pyc':
            continue
        result[p.relative_to(ROOT).as_posix()] = {
            'bytes': p.stat().st_size,
            'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
        }
    return result


def run(check=False):
    actual = inventory()
    if check:
        expected = json.loads(MANIFEST.read_text())['files']
        missing = sorted(set(expected) - set(actual))
        unexpected = sorted(set(actual) - set(expected))
        changed = sorted(p for p in set(actual) & set(expected) if actual[p] != expected[p])
        result = {'status': 'passed' if not (missing or unexpected or changed) else 'failed',
                  'files_checked': len(expected), 'missing': missing,
                  'unexpected': unexpected, 'changed': changed}
        print(json.dumps(result))
        if result['status'] != 'passed':
            raise SystemExit(1)
        return result
    out = {'iteration': 33, 'algorithm': 'SHA-256',
           'scope': 'All regular files except MANIFEST.json and Python bytecode/cache outputs.',
           'files': actual}
    MANIFEST.write_text(json.dumps(out, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'status': 'created', 'files': len(actual)}))
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    run(parser.parse_args().check)
