"""Check frozen readings and construct source-qualified working overlays."""
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
selected = json.loads((here / 'selected_index_tokens.json').read_text())
if len(sys.argv) == 2:
    raw = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
    corpus = json.loads(raw)
    assert len(corpus) == 1721
    assert {key for key, row in corpus.items() if 'ME-ZA' in row['transliteratedWords']} == {'HT10a','HT85b'}
    for key, tokens in selected.items():
        assert tokens == corpus[key]['transliteratedWords']

word = 'U-*325-ZA'
ht10 = selected['HT10a']
positions = [i + 1 for i, token in enumerate(ht10) if token == word]
assert [ht10[i] for i in positions] == ['4', '14']
final = ht10.copy()
final[positions[1]] = '10'
assert sum(int(final[i]) for i in positions) == 14
assert 'A-RU' in selected['HT9a'] and 'A-SI' in selected['HT9b']
assert selected['HT118'][-2:] == ['KI', '15']
print(json.dumps({
    'HT10a': {'source': 'GORILA I p.21 physical lines 2a and 3',
              'label': word, 'indices_zero_based': positions,
              'frozen': [4,14], 'final': [4,10], 'line3_prior_or_combined_reading':14},
    'HT9b': {'source': 'GORILA I p.19 apparatus .2', 'frozen':'A-SI',
             'allowed_other_reading':'A-RU', 'ancient_roster_difference':'unresolved'},
    'HT118': {'source':'GORILA I p.201 line 5', 'frozen_summary':'15',
              'edited_summary':'15[', 'exact_summary':None}
}, ensure_ascii=False, indent=2))
