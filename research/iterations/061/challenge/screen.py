"""Independent C061 scans, using the C049 projection offline.

Uses the C047 working derivative of mwenge/lineara.xyz. See LICENSES.md.
Positions are zero-based reader tokens, never claimed to be lines on clay.
"""
import hashlib
import json
import re
import runpy
import unicodedata
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
ITER = HERE.parents[1]
K, R, I, P = '𐙂𐘁', '𐘸𐘁', '𐘸', '𐘊𐘄𐙂𐘁'
GAP = '\U0001076b'
HEAD = {K, P}
EXCLUDED = {'HT86b': 'erased face', 'KH105': 'C049 tablet exclusion'}
# Earlier comparison and its companion readings in C049/pairs/NOTES.md.


def corpus():
    reader = runpy.run_path(str(ITER / '049/reader/read.py'))
    rows = [reader['annotate'](key) for key in reader['d']]
    blob = ''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows)
    sha = hashlib.sha256(blob.encode()).hexdigest()
    assert sha == '10415d9b857c8852c66da0b8b5136c67b5f3979d6ca93ec41d8918e9f10f4d06'
    assert len(rows) == 1721
    return rows


def base(ident):
    return re.sub(r'(?<=\d)[ab]$', '', ident)


def numeral(symbol):
    return 0x10107 <= ord(symbol) <= 0x10133


def fraction(symbol):
    return 0x10740 <= ord(symbol) <= 0x1075f


@dataclass(frozen=True)
class Item:
    i: int
    typ: str
    key: str
    alias: str
    clean: bool

    @property
    def integer(self):
        if self.clean and self.typ == 'N' and all(map(numeral, self.key)):
            return sum(int(unicodedata.numeric(c)) for c in self.key)
        return None


def stream(row, drop_erased=False):
    """S sign candidate, N quantity, B boundary. Dropping erasures is a control.

    Keep the label but mark it unclean if it contains a gap. Group fractions
    with preceding numeric material, excluding continued integers from scoring.
    Distinct adjacent whole-number tokens do not become a single quantity.
    """
    out = []
    for i, raw, alias, kind, gloss in row['tokens']:
        if kind == 'delimiter':
            continue
        key, clean = raw.replace(GAP, ''), GAP not in raw
        alias = alias or raw
        if '[[' in alias:
            if not drop_erased:
                out.append(Item(i, 'B', key, alias, False))
            continue
        if key and all(0x10600 <= ord(c) <= 0x1073f for c in key):
            typ = 'S'
        elif key and all(numeral(c) or fraction(c) for c in key):
            typ = 'N'
            if all(map(numeral, key)):
                n = sum(int(unicodedata.numeric(c)) for c in key)
                clean = clean and gloss == str(n)
            elif out and out[-1].typ == 'N':
                prev = out.pop()
                out.append(Item(prev.i, 'N', prev.key + key, prev.alias + ' + tail', False))
                continue
        else:
            typ, clean = 'B', False
        out.append(Item(i, typ, key, alias, clean))
    return out


def pair_at(items, j):
    if (0 <= j < len(items) - 1 and items[j].typ == 'S'
            and items[j + 1].typ == 'N'):
        return items[j], items[j + 1]
    return None


def secondary(rows):
    """Broad screen only. Check physical boundaries separately, including vacats."""
    cues, repeats, controls, kiro, across = [], [], [], [], []
    by_id = {r['id']:r for r in rows if r['id'] not in EXCLUDED}
    for row in rows:
        rid = row['id']
        if rid in EXCLUDED:
            continue
        items = stream(row)
        pairs = [(j, *pair_at(items, j)) for j in range(len(items)) if pair_at(items, j)]
        opposite = None
        if base(rid) != rid:
            opposite = by_id.get(base(rid) + ('a' if rid.endswith('b') else 'b'))
        other = stream(opposite) if opposite else []
        cue_indices = [j for j, a in enumerate(items) if a.typ == 'S' and a.key in HEAD]
        for j, mark in enumerate(items):
            if mark.typ != 'S' or mark.key != R:
                continue
            direct = pair_at(items, j)
            prior = [a.i for a in items[:j] if a.typ == 'N']
            kiro.append([rid, mark.i, mark.clean, direct[1].i if direct else None, prior[-2:]])
        for j in cue_indices:
            lead = items[j]
            if lead.key != K:
                continue
            # With a resource after the cue, the first actual amount starts one slot later.
            pos = j if pair_at(items, j) else j+1 if pair_at(items, j+1) else None
            labels = []
            if pos is not None:
                end = next((k for k in cue_indices if k > j), len(items))
                for h, a, b in pairs:
                    if pos < h < end and a.key not in HEAD:
                        labels.append([a.i, a.alias])
                        before = [(x, y) for k, x, y in pairs if k < j and x.key == a.key]
                        rev = [pair_at(other, idx) for idx in range(len(other))
                               if pair_at(other, idx) and other[idx].key == a.key]
                        if rev:
                            across.append([rid,lead.i,a.alias,a.i,opposite['id'],[x.i for x,_ in rev],
                                           [y.integer if x.clean else None for x,y in rev],
                                           b.integer if a.clean else None])
                        if before:
                            repeats.append([rid, lead.i, a.alias, [x.i for x, _ in before],
                                            a.i, b.i, [y.integer if x.clean else None for x, y in before],
                                            b.integer if a.clean else None])
            cues.append([rid, lead.i, lead.clean, items[pos+1].i if pos is not None else None, labels])
        # Unmarked face-final repeated label controls, with broad coverage flags.
        if not cue_indices and pair_at(items, len(items)-2):
            _, a, b = pairs[-1]
            before = [(x, y) for _, x, y in pairs[:-1] if x.key == a.key]
            if len(before) >= 2:
                nums = [y.integer if x.clean else None for x, y in before]
                clean = (a.clean and b.integer is not None and None not in nums
                         and all(t.typ != 'B' and t.clean for t in items if t.i >= before[0][0].i))
                hit = b.integer == sum(nums) if clean else None
                controls.append([rid, a.alias, [x.i for x, _ in before], a.i, nums, b.integer, hit])
    return dict(cues=cues, repeats=repeats, controls=controls, across=across, kiro=kiro)


def triplets(rows, drop_erased=False):
    """Look for exactly alternating sign/whole-quantity windows. No use of fit."""
    result = []
    for row in rows:
        if row['id'] in EXCLUDED or row['genre'] != 'Tablet':
            continue
        items = stream(row, drop_erased)
        for j in range(len(items)-5):
            a = items[j:j+6]
            if any(x.typ != 'S' or not x.clean for x in a[::2]):
                continue
            if any(x.integer is None for x in a[1::2]):
                continue
            labels = [x.key for x in a[::2]]
            g, p, k = (x.integer for x in a[1::2])
            result.append(dict(id=row['id'], i=a[0].i, labels=labels,
                               kind={R:'KI-RO', K:'KU-RO', I:'KI', P:'PO-TO-KU-RO'}.get(labels[-1], 'other'),
                               amounts=[g, p, k], descending=g > p > k, tens=not (g%10 or p%10 or k%10),
                               repeated=len(set(labels)) < 3, small_pair=p == k and p <= 2,
                               balances=[g == p+k, p == g+k, k == g+p]))
    return result


def profile(windows):
    def count(sub):
        return [len(sub), len({base(w['id']) for w in sub}),
                *(sum(w['balances'][z] for w in sub) for z in range(3))]
    controls = [w for w in windows if w['kind'] != 'KI-RO']
    return {
        'all':count(windows),
        'by_final': {kind: count([w for w in windows if w['kind']==kind])
                     for kind in ('KI-RO','KI','KU-RO','PO-TO-KU-RO','other')},
        'controls':count(controls),
        'distinct_signs':count([w for w in controls if not w['repeated']]),
        'decreasing':count([w for w in controls if w['descending']]),
        'tens':count([w for w in controls if w['tens']]),
        'distinct_decreasing_tens':count([w for w in controls if not w['repeated']
                                           and w['descending'] and w['tens']]),
        'one_or_two_twice':count([w for w in controls if w['small_pair']]),
        'gross_first': [[w['id'], w['i'], w['amounts'], w['kind']] for w in windows if w['balances'][0]],
        'source_exclusions': [w['id'] for w in windows if w['balances'][0]
                              and w['id'] in ('HT99b','ZA10b')],
        'kiro': [[w['id'], w['i'], w['amounts']] for w in windows if w['kind']=='KI-RO']
    }


def screen():
    rows = corpus()
    targets = []
    erased = []
    for row in rows:
        items = stream(row)
        signs = [a.key for a in items if a.typ=='S']
        if any(signs[j:j+3] == ['𐛂','𐘰',R] for j in range(len(signs)-2)):
            targets.append(row['id'])
        if any('[[' in a.alias for a in items):
            erased.append([row['id'], [a.i for a in items if '[[' in a.alias], K in signs])
    assert len([r for r in rows if r['genre']=='Tablet']) == 435
    return {'sign_template': targets, 'indexed_erasures': erased, **secondary(rows),
            'boundaries': profile(triplets(rows)), 'drop_erased': profile(triplets(rows, True))}


if __name__ == '__main__':
    print(json.dumps(screen(), ensure_ascii=False, indent=1))
