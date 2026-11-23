#!/usr/bin/env python3
"""Create or check a SHA-256 inventory. The inventory excludes itself and caches."""
from pathlib import Path
import argparse,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
def inventory():
    return {p.relative_to(ROOT).as_posix():{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
            for p in sorted(ROOT.rglob('*')) if p.is_file() and p.name!='MANIFEST.json' and '__pycache__' not in p.parts and p.suffix!='.pyc'}
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    file=ROOT/'MANIFEST.json';actual=inventory()
    if args.check:
        expected=json.loads(file.read_text())['files']
        missing=sorted(set(expected)-set(actual));extra=sorted(set(actual)-set(expected))
        changed=sorted(k for k in set(expected)&set(actual) if expected[k]!=actual[k])
        print(json.dumps({'status':'passed' if not(missing or extra or changed) else 'failed','file_count':len(actual),'missing':missing,'extra':extra,'changed':changed},indent=2))
        sys.exit(bool(missing or extra or changed))
    file.write_text(json.dumps({'iteration':32,'algorithm':'SHA-256','exclusions':['MANIFEST.json','__pycache__','*.pyc'],'files':actual},indent=2)+'\n')
    print(f'Inventoried {len(actual)} files.')
if __name__=='__main__':main()
