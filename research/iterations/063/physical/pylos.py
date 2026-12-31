"""Pylos shape test. Offline scores and optional independent DĀMOS extraction."""
import csv
import json
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

from sample import PREFIX, build

HERE = Path(__file__).resolve().parent
KEY_SHA = "db15ce1dcdd0d162cacef2fe01c49410fea2e0d1fc02a300be825eee0faa69ea"
MASK_SHA = "6a442b1de99997a0b96c3f0fbb4fd12bfcda70c6b7f18710b2de4e9a0fd66436"
CALL_SHA = "e1778fad8d24397725a575b7624d43ff0602f829338b716ea30eaa9fbdabf018"


def read_tsv(name):
    with (HERE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def labels(items):
    if items == '-':
        return {}
    return {int(s.split('=')[0]): s.split('=')[1] for s in items.split(',')}


def validate_damos(path, docs, calls):
    key, masked = build(path)
    assert sha256(key).hexdigest() == KEY_SHA
    assert sha256(masked).hexdigest() == MASK_SHA
    data = {d["id"]: d for d in json.loads(path.read_bytes())["documents"]}
    keyed = list(csv.DictReader(key.decode().splitlines(), delimiter='\t'))
    for pub, row in zip(docs, keyed, strict=True):
        assert all(pub[k] == row[k] for k in ("id", "damos", "line", "hand"))
        doc = data[row["damos"]]
        obj = f"PY {doc['series']}{doc['subseries']} {int(doc['heading_short'].split()[-1])}"
        assert pub["object"] == obj and pub["NMA"] in re.findall(r"\d{3,}", doc["inventory"])
        tokens = row['prefix'].split('-')
        codes = calls[row['id']]
        assert labels(pub['labels']) == {
            i: t for i, (t, c) in enumerate(zip(tokens, codes, strict=True), 1)
            if t in ('su', 'a') or c in 'RP'}
        lines = doc['content'].splitlines()
        observed = [(j, m[2]) for j, raw in enumerate(lines)
                    if (m := PREFIX.match(raw.strip())) and m[1] == row['line']
                    and re.findall(r'[a-z]+', m[2]) == tokens]
        (j, raw), = observed
        side = 'v' if any(line.strip().startswith('v.') for line in lines[:j]) else 'r'
        assert pub['side'] == side
        words = re.findall(r'[a-z]+(?:-[a-z]+)+', raw)
        for t in ('su', 'a'):
            spellings = ','.join(w for w in words if t in w.split('-')) or '-'
            assert pub[t.upper() + '_spelling'] == spellings


def load(path=None):
    docs = read_tsv('identification.tsv')
    calls = {r['id']: r['codes'] for r in read_tsv('calls.tsv')}
    assert list(calls) == [f'P{i:02d}' for i in range(1, 31)] == [d['id'] for d in docs]
    for field in ('id', 'damos', 'liber', 'object', 'NMA'):
        assert len(set(r[field] for r in docs)) == 30
    assert sha256((HERE / 'calls.tsv').read_bytes()).hexdigest() == CALL_SHA
    masked = 'id\tline\tlength\n' + ''.join(
        f"{d['id']}\t{d['line']}\t{len(calls[d['id']])}\n" for d in docs)
    assert sha256(masked.encode()).hexdigest() == MASK_SHA
    assert all(re.fullmatch(r'PY (?:An|E[adnopr]|Jn) \d+', d['object']) for d in docs)
    assert [d['id'] for d in docs if d['object'] == 'PY An 192'] == ['P18']
    assert [d['id'] for d in docs if d['side'] == 'v'] == ['P07', 'P12']
    hashes = [h for d in docs for h in d['photo_sha256'].split(',')]
    assert len(set(hashes)) == len(hashes) == 32
    assert all(re.fullmatch('[a-f0-9]{64}', h) for h in hashes)
    if path:
        validate_damos(path, docs, calls)
    return docs, calls


def positions(docs, calls, omit=False, disputed='su', align=True):
    for d in docs:
        code = d['id']
        if code == 'P18' and omit:
            continue
        truth = labels(d['labels'])
        if code == 'P18':
            assert truth == {3: 'su'}
            truth[3] = disputed
        for pos, guess in enumerate(calls[code], 1):
            if guess in 'RP':
                assert pos in truth
            if not align and d['side'] == 'v':
                guess = 'U'
            yield code, pos, guess, truth.get(pos, '-'), d


def scores(rows):
    rows = list(rows)
    result = []
    for accept in ('R', 'RP'):
        pred = [r for r in rows if r[2] in accept]
        hits = [r for r in pred if r[3] == 'su']
        words = {r[4]['SU_spelling'] for r in hits}
        hands = {r[4]['hand'] for r in hits if r[4]['hand'].isdigit()}
        out = {r[0] for r in pred if r[3] != 'su'}
        result.append((len(hits), len(pred), len(words), len(hands), len(out)))
    return result


def check(path=None):
    docs, calls = load(path)
    raw = list(positions(docs, calls))
    assert len(raw) == 216
    assert Counter(r[2] for r in raw) == {'O': 132, 'P': 6, 'R': 3, 'U': 75}
    assert Counter(r[2] for r in raw if r[3] == 'su') == {'U': 3, 'O': 1, 'R': 3, 'P': 3}
    assert Counter(r[2] for r in raw if r[3] == 'a') == {'U': 3, 'O': 7}
    assert Counter(r[3] for r in raw if r[2] == 'P') == {'su': 3, 'u': 1, 'jo': 1, 'o': 1}
    assert {(r[0], r[1]) for r in raw if r[2] == 'R'} == {('P14', 2), ('P16', 1), ('P30', 2)}
    assert scores(raw) == [(3, 3, 2, 2, 0), (6, 9, 5, 4, 3)]
    assert len({r[4]['SU_spelling'] for r in raw if r[3] == 'su'}) == 6
    assert len({r[4]['A_spelling'] for r in raw if r[3] == 'a'}) == 10
    assert len({r[0] for r in raw if r[2] in 'RP'}) == 7
    assert scores(positions(docs, calls, omit=True)) == [(3, 3, 2, 2, 0), (5, 8, 4, 3, 3)]
    repaired = list(positions(docs, calls, disputed='ze', align=False))
    assert scores(repaired) == [(3, 3, 2, 2, 0), (5, 9, 4, 3, 4)]
    assert Counter(r[2] for r in repaired if r[3] == 'a') == {'U': 4, 'O': 6}
    assert Counter(r[2] for r in repaired if r[3] == 'su') == {'U': 3, 'O': 1, 'R': 3, 'P': 2}
    assert scores(r for r in raw if r[4]['hand'].isdigit())[0] == (2, 2, 2, 2, 0)
    # LiBER 4928 assigns the first line to 41 and the revised second to 1.
    strict_hands = {('41' if r[0] == 'P14' else r[4]['hand'])
                    for r in raw if r[2] == 'R'}
    assert strict_hands == {'1', '24', '41'}
    assert scores(r for r in raw if r[4]['SU_spelling'] != 'ku-su-to-ro-qa')[0] == (1, 1, 1, 1, 0)
    assert scores(r for r in raw if r[4]['hand'] not in ('1', '1/41'))[0] == (1, 1, 1, 1, 0)
    print('PY photos: 30 tablets, 216 positions. R -> SU 3/3, R+P 6/9, 5/9 with ZE, 5/8 excluding PY An 192.')


if __name__ == '__main__':
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
