"""Find exact matches across Zb records, retaining punctuation for inspection."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

def audit(snapshot):
    data = snapshot.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b':
        raise ValueError('Unknown corpus revision')
    zb = {k:r for k,r in json.loads(data).items() if 'Zb' in k}
    groups = defaultdict(set)
    for k,r in zb.items():
        for w in r['transliteratedWords']:
            if '-' in w:
                groups[w].add(k)
    duplicated = {w:sorted(ks) for w,ks in sorted(groups.items()) if len(ks)>1}
    inspect = sorted({k for ks in duplicated.values() for k in ks} | {'PEZb7','PEZb8'})
    return dict(snapshot_sha256=digest,records_containing_Zb=len(zb),
                distinct_hyphenated_tokens=len(groups),
                exact_multiple_record_tokens=duplicated,
                inspected_digital_entries={k:zb[k] for k in inspect})

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot',type=Path)
    p.add_argument('--check',action='store_true')
    a = p.parse_args()
    s = json.dumps(audit(a.snapshot),indent=2,ensure_ascii=False,sort_keys=True)+'\n'
    if a.check:
        if s != Path(__file__).with_name('controls.json').read_text(encoding='utf-8'):
            raise ValueError('Output differs from controls.json')
        print('Verified control search.')
    else:
        print(s,end='')
