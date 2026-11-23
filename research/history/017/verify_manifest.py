#!/usr/bin/env python3
"""Check the delivered local snapshot before modifying files or outputs."""
from pathlib import Path
import hashlib, json, sys
root=Path(__file__).resolve().parent
manifest=json.loads((root/'MANIFEST.json').read_text(encoding='utf-8'))
errors=[]
for rel,expected in manifest['files'].items():
    path=root/rel
    if not path.is_file():
        errors.append(f'Missing: {rel}')
    elif hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        errors.append(f'Changed: {rel}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f"Verified {len(manifest['files'])} files in the local research snapshot.")
