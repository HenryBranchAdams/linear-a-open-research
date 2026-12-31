"""Blind to quantities. Exclude all drawings from the same object."""
from collections import Counter
from pathlib import Path
import json

from selection import TARGETS, check, number

HERE = Path(__file__).resolve().parent


def score():
    refs = check()
    d = json.loads((HERE / 'distances.json').read_text())
    assert len(d) == len(refs) == 22
    assert len({v['sha256'] for v in d}) == len(d)
    by_class = ('ME','ZA')
    for i, (r,a) in enumerate(zip(refs,d,strict=True)):
        assert a['id'] == f'{r["face"]}#{r["index"]}'
        assert len(a['symmetric']) == len(d)
        for j, dist in enumerate(a['symmetric']):
            assert dist == d[j]['symmetric'][i] and ((dist == 0) == (i == j))
    controls = [i for i,r in enumerate(refs) if r['face'] not in TARGETS]
    assert Counter(refs[i]['sign'] for i in controls) == {'ME':10, 'ZA':10}
    for ablate in (False,True):
        pool = [j for j in controls if not ablate or refs[j]['word'] != 'DA-ME']
        cases = []
        for i,r in enumerate(refs):
            if i in controls and i not in pool:
                continue
            neighbours = {}
            for sign in by_class:
                eligible = [j for j in pool if number(refs[j]['face'])[0] != number(r['face'])[0]
                            and refs[j]['sign'] == sign]
                ds = sorted((d[i]['symmetric'][j],d[j]['id']) for j in eligible)
                assert len(ds) >= 3
                neighbours[sign] = ds[:3]
            def call(n):
                x, y = [sum(t[0] for t in neighbours[s][:n]) / n for s in by_class]
                return 'ME' if x < y else 'ZA' if y < x else 'tie'
            cases.append(dict(id=d[i]['id'], control=i in controls, entry=r['sign'],
                              holes=len(d[i]['cavities']), nearest=call(1),
                              three=call(3), neighbours=neighbours))
        def errors(k):
            return [a['id'] for a in cases if a['control'] and a[k] != a['entry']]
        holes = {s:sum(bool(d[i]['cavities']) for i in pool if refs[i]['sign']==s) for s in by_class}
        yield dict(exclude_DAME=ablate, n=len(pool), one_errors=errors('nearest'),
                   three_errors=errors('three'), controls_with_holes=holes, cases=cases)


if __name__ == '__main__':
    print(json.dumps(list(score()),indent=1))
