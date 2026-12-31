"""C063. Wa inventory and PH Wa 32 boundary screen (read only, standard library)."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import runpy

BASE = Path(__file__).resolve().parents[2]
SU, KI, RI, TA, RA = map(chr, (0x10632, 0x10638, 0x1062D, 0x10633, 0x10634))
GAP = chr(0x1076B)


def projection():
    reader = runpy.run_path(str(BASE / '049' / 'reader' / 'read.py'))
    docs = {k: reader['annotate'](k) for k in reader['d']}
    payload = ''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in docs.values())
    assert len(docs) == 1721
    assert sha256(payload.encode()).hexdigest() == (
        '10415d9b857c8852c66da0b8b5136c67b5f3979d6ca93ec41d8918e9f10f4d06')
    return docs


def length(record):
    return sum(0x10600 <= ord(c) <= 0x1073F
               for _, x, *_ in record['tokens'] for c in x)


def inventory(docs):
    wa = {k: d for k, d in docs.items() if 'Wa' in k}
    assert Counter(k.split('Wa')[0] for k in wa) == {
        'HT': 858, 'KH': 20, 'PH': 2, 'KN': 2, 'ZA': 2, 'SAM': 1, 'MARG': 1}
    # No side suffixes. 1021bis must retain its independent identity.
    assert not any(re.search(r'\d[a-z]$', k) for k in wa)
    assert 'HTWa1845' not in wa
    assert wa['HTWa1845+1733']['tokens'] == wa['HTWa1733']['tokens']
    assert Counter(map(length, wa.values())) == {0: 11, 1: 841, 2: 29, 4: 2, 5: 2, 6: 1}

    def ids(prefix, *numbers):
        return {f'{prefix}Wa{n}' for n in numbers}

    assert {k for k, d in wa.items() if length(d) >= 2} == (
        ids('HT', *range(1001, 1022), '1021bis', *range(1027, 1031)) |
        ids('KH', 1001, 1002, *range(1013, 1017)) | {'SAMWa1', 'PHWa32'})
    assert {k for k, d in wa.items() if not length(d)} == (
        ids('HT', 1023, 1024, *range(1855, 1862)) | ids('KH', 1019, 1020))
    assert {k for k, d in wa.items() if any(x == '\n' for _, x, *_ in d['tokens'])} == (
        ids('HT', 1019, 1020, 1021))
    # One encoded sign plus other components. Recheck at the level of the plate.
    assert {k for k, d in wa.items() if length(d) == 1 and
            any(len(x) > 1 or '+' in t for _, x, t, *_ in d['tokens'])} == (
        ids('HT', 1022, 1025, 1026))
    assert {k for k, d in docs.items() if 'Wb' in k and length(d) >= 2} == {
        'HTWb229', 'KNWb33'}
    return wa


def check():
    assert __debug__
    docs = projection()
    wa = inventory(docs)
    assert docs['PHWa32']['tokens'][0][1] == SU + KI + RI + TA
    whole, damaged = defaultdict(set), defaultdict(set)
    for k, d in docs.items():
        if k == 'PHWa32':
            continue
        for n, x, *_ in d['tokens']:
            if GAP in x:
                damaged[x.replace(GAP, '')].add((k, n))
            else:
                whole[x].add((k, n))
    assert whole[SU] == {('HT115a', 28), ('KH11', 6), ('KH22', 2), ('MYZg1', 0)}
    assert whole[TA] == ({(f'HTWa{i}', 0) for i in range(1267, 1279)} |
                         {('HT94a', 13), ('PH3a', 3), ('THEZg5', 9), ('ZA10b', 34)})
    for c in SU, KI, RI, RA:
        assert not any(k in wa for k, n in whole[c])
    alternatives = {s[::step] for s in (SU + KI + RI + TA, SU + KI + RA + TA)
                    for step in (1, -1)}
    assert len(alternatives) == 4
    assert all(not whole[s] and not damaged[s] for s in alternatives)
    pairs = {(s[:i], s[i:]) for s, i in product(alternatives, range(1, 4))}
    assert len(pairs) == 12
    longer = {x for pair in pairs for x in pair if len(x) > 1}
    assert {x: whole[x] for x in longer if whole[x]} == {TA + RA: {('HT89', 16)}}
    assert {x: damaged[x] for x in longer if damaged[x]} == {SU + KI: {('HT49a', 14)}}
    # Sensitivity only. Reversing a single half too can manufacture a weak coincidence.
    mixed = {(a[::s], b[::t]) for (a, b), s, t in product(pairs, (1, -1), (1, -1))}

    def both(a, b):
        return bool((whole[a] or damaged[a]) and (whole[b] or damaged[b]))

    assert not any(both(a, b) for a, b in pairs)
    assert not any(whole[a] and whole[b] for a, b in mixed)
    assert {(a, b) for a, b in mixed if both(a, b)} == {
        (SU + KI, TA + RA), (TA + RA, SU + KI)}
    print(f'PH Wa 32 edge screen. {len(wa)} Wa records, 34 multi-graph rows, '
          f'{len(pairs)} cuts, {len(mixed)} with local reversals. Zero pairs of whole tokens.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    check()
