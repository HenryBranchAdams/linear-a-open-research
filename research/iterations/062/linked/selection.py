"""Recover the control census without looking at the isolated drawings."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORD_INDEX = HERE.parents[2] / 'base/corpus/sigla_sequences_2026-09-07.json'
TARGETS = ('95a', '95b')


def number(face):
    n, suffix = re.fullmatch(r'(\d+)(.*)', face).groups()
    return int(n), suffix


def occurrences():
    forms = {}
    for d in json.loads(WORD_INDEX.read_text())['documents']:
        if not d['document_face'].startswith('HT ') or 'Tablet' not in d['metadata_text']:
            continue
        face = d['document_face'][3:]
        for group in d['sequences']:
            for i, (sign, certainty) in enumerate(zip(group['signs'], group['reading_classes'], strict=True)):
                if sign in ('ZA', 'ME') and certainty == 'sure-reading':
                    forms.setdefault(face, []).append((group['form'], i + 1, sign))
    for key in ('ME', 'ZA'):
        assert sum(any(o[2] == key for o in a) for f, a in forms.items() if f not in TARGETS) <= 12
    return forms


def check():
    d = json.loads((HERE / 'references.json').read_text())
    forms = occurrences()
    expected = [(face, *g) for face in sorted(forms, key=number) for g in forms[face]]
    assert [(v['face'], v['word'], v['position'], v['sign']) for v in d] == expected
    for v in d:
        uri = 'https://sigla.phis.me/document/HT%20' + v['face'] + '/'
        assert v['url'] == f'{uri}HT%20{v["face"]}_{v["index"]-1}.png'
    return d


if __name__ == '__main__':
    print(check())
