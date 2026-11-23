#!/usr/bin/env python3
"""Reproduce frozen-corpus occurrence and adjacent-integer checks; no translation."""
import argparse
import hashlib
import json
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('corpus', type=Path)
    ap.add_argument('output', type=Path)
    args = ap.parse_args()
    raw = args.corpus.read_bytes()
    expected = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
    actual = hashlib.sha256(raw).hexdigest()
    if actual != expected:
        raise SystemExit('Unexpected corpus: ' + actual)
    corpus = json.loads(raw)
    if len(corpus) != 1721:
        raise SystemExit('Unexpected face count')
    targets = {'A646': '*341+PI', 'A537': 'PA3+QE', 'A305': '*305'}
    results = {}
    for label, target in targets.items():
        hits = []
        for face, record in corpus.items():
            tokens = record.get('transliteratedWords', [])
            for index, token in enumerate(tokens):
                if token != target:
                    continue
                nxt = tokens[index+1] if index+1 < len(tokens) else None
                hits.append({'face': face, 'token_index': index,
                             'next_token': nxt,
                             'direct_integer': int(nxt) if isinstance(nxt, str) and nxt.isascii() and nxt.isdigit() else None,
                             'window': tokens[max(0,index-3):index+5]})
        results[label] = {'exact_token': target, 'tokens': len(hits),
                          'faces': len({h['face'] for h in hits}), 'hits': hits}
    glyph_faces = [f for f,r in corpus.items() if '\U00010726' in r.get('words', [])]
    ht33 = corpus['HT33']
    # Conditions checked are discrete source-index facts, not biological identities.
    assertions = {
        'A646_one_face_HT33': [h['face'] for h in results['A646']['hits']] == ['HT33'],
        'A646_raw_glyph_one_face_HT33': glyph_faces == ['HT33'],
        'A646_integer_100': results['A646']['hits'][0]['direct_integer'] == 100,
        'A537_integer_100_same_face': [(h['face'],h['direct_integer']) for h in results['A537']['hits']] == [('HT33',100)],
        'A305_integer_90_HT33': any(h['face']=='HT33' and h['direct_integer']==90 for h in results['A305']['hits']),
    }
    output = {
        'corpus_sha256': actual, 'face_records': len(corpus), 'targets': results,
        'A646_raw_glyph_faces': glyph_faces, 'HT33_raw_record': ht33,
        'assertions': assertions,
        'interpretive_limits': [
            'The raw snapshot flattens source damage and assigns some disputed fraction values.',
            'Exact-token occurrence counts are index checks, not a critical exhaustive edition.',
            'Other integer quantities on HT33 prevent scale alone uniquely selecting A646 as root.',
            'No common physical unit or measurement volume is assumed across signs or scripts.',
            'No statistical significance, held-out validation or decipherment is claimed.'
        ]
    }
    if not all(assertions.values()):
        raise SystemExit('A declared index fact failed')
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'faces':len(corpus), 'counts': {k: {'tokens':v['tokens'],'faces':v['faces']} for k,v in results.items()}, 'assertions':assertions},indent=2))

if __name__ == '__main__':
    main()
