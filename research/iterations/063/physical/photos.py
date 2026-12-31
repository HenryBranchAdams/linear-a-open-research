"""Q positions, committed calls and optional DĀMOS audit. No photograph files required."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

from contrast import PATTERN, build, digest, pick
from pylos import HERE, labels, read_tsv

KEY_SHA = "fee4d360ffa19e13299b6e9835da0ade4a71507bbcd178cf42160182b1d7d495"
MASK_SHA = "4cf0075466513f45d3616d340271049e1b8f269ccb3b7c335ac0133ffd57d181"
CALL_SHA = "0767def6ef65130767009f4533e141de0871c735d7ca34cbb99fe4d9dbf41e19"
SITES = {"Knossos": "KN", "Pylos": "PY", "Mycenae": "MY"}
SIGNS = ("su", "ze", "a", "ri", "ra", "wa")


def validate(path, docs, calls):
    key, masked = build(path)
    assert digest(key) == KEY_SHA and digest(masked) == MASK_SHA
    assert list(pick(path, True)) == list(pick(path, False))
    data = {d['id']: d for d in json.loads(path.read_bytes())['documents']}
    pool = {}
    for row, d in zip(csv.DictReader(key.decode().splitlines(), delimiter='\t'), docs, strict=True):
        assert all(row[k] == d[k] for k in ('id', 'damos', 'line', 'hand'))
        doc = data[row['damos']]
        series = (doc['series'] + doc['subseries']).rstrip('-')
        assert d['object'] == f"{SITES[row['site']]} {series} {int(doc['heading_short'].split()[-1])}"
        assert d['inventory_D'] == (doc['inventory'] or '-')
        body = doc['content'].splitlines()[int(row['index'])].strip()
        words = re.findall(r'[a-z]+(?:-[a-z]+)+', PATTERN.match(body)[2])
        expanded = [(word, t) for word in words for t in word.split('-')]
        assert '-'.join(t for word, t in expanded) == row['prefix']
        call = calls[d['id']]
        relevant = [(i, w, t)
                    for i, ((w, t), c) in enumerate(zip(expanded, call['codes'], strict=True), 1)
                    if t in SIGNS or c not in 'OU' or call['foot'][:-1] == str(i)]
        assert labels(d['labels']) == {i: t for i, w, t in relevant}
        assert labels(d['spelling_ids']) == {
            i: str(pool.setdefault(w, len(pool) + 1)) for i, w, t in relevant}


def load(path=None):
    docs = read_tsv('q_identification.tsv')
    calls = {r['id']: r for r in read_tsv('q_calls.tsv')}
    assert list(calls) == [d['id'] for d in docs] == [f'Q{i:02d}' for i in range(1, 46)]
    for k in ('object', 'damos', 'liber'):
        assert len({d[k] for d in docs}) == 45
    hashes = [h for d in docs for h in d['photo_sha256'].split(',')]
    assert len(hashes) == len(set(hashes)) == 46
    assert all(re.fullmatch('[a-f0-9]{64}', h) for h in hashes)
    masked = 'id\tline\tlength\n' + ''.join(
        f"{d['id']}\t{d['line']}\t{len(calls[d['id']]['codes'])}\n" for d in docs)
    assert digest(masked.encode()) == MASK_SHA
    assert digest((HERE / 'q_calls.tsv').read_bytes()) == CALL_SHA
    assert [d['id'] for d in docs if d['inventory_D'].startswith('NMA')
            and not set(re.findall(r'\d+', d['inventory_D']))
            & set(re.findall(r'\d+', d['inventory_L']))] == ['Q08']
    assert set(calls['Q08']['codes']) == {'U'}
    if path:
        validate(path, docs, calls)
    return docs, calls


def positions(docs, calls):
    for d in docs:
        call = calls[d['id']]
        truth = labels(d['labels'])
        spelling = labels(d['spelling_ids'])
        assert set(truth) == set(spelling)
        assert max(truth, default=0) <= len(call['codes'])
        assert re.fullmatch(r'[1-9]\d*[HJKL]|-', call['foot'])
        for i, code in enumerate(call['codes'], 1):
            assert code in 'RPOUZE'
            foot = call['foot'][-1] if call['foot'][:-1] == str(i) else '-'
            if code not in 'OU' or foot != '-':
                assert i in truth
            yield (d['id'], i, code, foot, truth.get(i, '-'), spelling.get(i, '-'),
                   d['object'][:2], d['hand'])


def summary(rows):
    rows = list(rows)
    return {g: Counter(r[4] for r in rows if r[2] == g or r[3] == g)
            for g in 'RPZEJHLK'}


def check(path=None):
    docs, calls = load(path)
    rows = list(positions(docs, calls))
    assert summary(rows) == {
        'R': {'su': 2}, 'P': {'su': 5, 'ze': 3, 'ne': 1, 'ta': 1},
        'Z': {'me': 1, 'do': 1}, 'E': {'ze': 1},
        'J': {'we': 1}, 'H': {'ra': 2}, 'L': {}, 'K': {}}
    assert {(r[0], r[1]) for r in rows if r[2] == 'R'} == {('Q30', 2), ('Q34', 3)}
    assert Counter((r[6], r[2]) for r in rows if r[4] == 'su') == {
        ('KN', 'R'): 2, ('KN', 'P'): 1, ('KN', 'U'): 2, ('MY', 'P'): 4}
    assert Counter(r[2] for r in rows if r[4] == 'ze') == {'P': 3, 'E': 1, 'U': 3}
    assert len({r[5] for r in rows if r[2] in 'RP' and r[4] == 'su'}) == 6
    assert len({r[5] for r in rows if r[2] in 'PE' and r[4] == 'ze'}) == 3
    no_gaps = [r for r in rows if 'U' not in calls[r[0]]['codes']]
    assert len(rows) == 319 and Counter(r[2] for r in rows) == {
        'O': 191, 'U': 113, 'P': 10, 'R': 2, 'Z': 2, 'E': 1}
    assert (len(no_gaps), len({r[0] for r in no_gaps})) == (140, 25)
    assert summary(no_gaps) == {
        'R': {'su': 2}, 'P': {'su': 3, 'ze': 2, 'ne': 1}, 'Z': {'me': 1},
        'E': {'ze': 1}, 'J': {'we': 1}, 'H': {'ra': 2}, 'L': {}, 'K': {}}
    counts = [(sum(r[4] == s for r in rows),
               sum(r[4] == s and r[2] == 'U' for r in rows),
               len({r[5] for r in rows if r[4] == s})) for s in SIGNS]
    assert counts == [(9, 2, 8), (7, 3, 6), (19, 8, 19), (3, 0, 3), (11, 1, 10), (2, 1, 2)]
    assert all(r[2] == 'U' and r[4] == '-' for r in rows if r[0] == 'Q11')
    for n in ('Q08', 'Q11'):
        assert summary(r for r in rows if r[0] != n) == summary(rows)
    assert Counter(r[6] for r in rows) == {'KN': 72, 'MY': 59, 'PY': 188}
    assert Counter(d['object'][:2] for d in docs) == {'KN': 15, 'MY': 12, 'PY': 18}
    assert len({r[5] for r in rows if r[2] == 'R'}) == 2
    assert {r[7] for r in rows if r[2] == 'R'} == {'207', '?'}
    assert sorted(r[0] for r in rows if r[4] == 'su' and r[5] == '2') == ['Q07', 'Q33']
    assert sorted(r[0] for r in rows if r[4] == 'ze' and r[5] == '1') == ['Q01', 'Q41']
    print('Q photos: 45 tablets, 319 positions. R -> SU 2/2, R+P 7/12 including 3 ZE misses.')


if __name__ == '__main__':
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
