"""C064. Audit AB58 and the marked *303 family against the C049 reconstruction."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import runpy
import sys
import unicodedata as ud

BASE = Path(__file__).resolve().parent
ITER = BASE.parents[1]
GAP = chr(0x1076B)
TARGETS = {'𐘲':'AB58', '𐜙':'A624', '𐜚':'A626', '𐜛':'A627',
           '𐛓':'A540', '𐜲':'A660'}
CREDIT = ('Derived sign contexts, CC BY-NC-SA 4.0. SigLA, Ester Salgarella and Simon '
          'Castellan, https://sigla.phis.me/ . C047 discovery overlay from lineara.xyz '
          'and C049 reader with C064 critical annotations. See SIGN_RECORD.md.')


def load():
    reader = runpy.run_path(str(ITER/'049/reader/read.py'))
    rows = [reader['annotate'](n) for n in reader['d']]
    payload = ''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows).encode()
    assert len(rows)==1721
    assert hashlib.sha256(payload).hexdigest()==runpy.run_path(str(ITER/'build_reader.py'))['DIGEST']
    return rows


def spell(s):
    """Unicode sign names keep numerical identities apart from value proposals."""
    if not s:
        return ''
    if all(0x10107<=ord(c)<=0x10133 for c in s):
        return str(sum(int(ud.numeric(c)) for c in s))
    def one(c):
        if 0x10107<=ord(c)<=0x10133:
            return str(int(ud.numeric(c)))
        if c==GAP:
            return '?'
        if c=='𐄁':
            return '·'
        if 0x10600<=ord(c)<=0x1075f:
            return ud.name(c).split('SIGN ')[1].split(' ')[0]
        return c
    return '-'.join(one(c) for c in s)


# Coded amendments to C049 segmentation. Evidence and status in SIGN_RECORD.md.
NOTES = {
    ('HT115a',28):'earlier erased layer, left edge open, quantity also open',
    ('ZA5a',2):'A593 compound with AB131',
    ('KN28b',9):'A540 compound',
    ('MA10a',2):'A660 compound',
    ('KH2',9):'A636 with *306, keep separate',
    ('KH14',5):'A626 added by GORILA V p. 78, number qualified at break',
    ('KH22',5):'A626 over erasure, no surviving amount',
    ('KH11',25):'A626 after erased incomplete *303',
    ('KH20',6):'gap between A626 and B',
    ('KH24',0):'both edges open',
    ('KH63',2):'both edges open',
    ('HT49a',14):'AB58 with following sign unidentified in GORILA V',
    ('HTWa1021bis',1):'A631 per GORILA V',
    ('HTWc3016',2):'A630 per GORILA V',
    ('HTWc3017',4):'A625 per GORILA V',
    ('HTWeWc3020',2):'A630 per GORILA V',
}


def inventory(rows):
    for row in rows:
        words = [(i,x) for i,x,*_ in row['tokens'] if x!='\n']
        for j,(i,x) in enumerate(words):
            key = row['id'], i
            for glyph, label in TARGETS.items():
                added = key==('KH14',5) and label=='A626'
                if glyph not in x and not added:
                    continue
                state = ('addition' if added else 'solo' if x==glyph else 'edge'
                         if x.strip(GAP)==glyph else 'inside')
                window = [spell(words[k][1]) if 0<=k<len(words) else ''
                          for k in range(j-2,j+4)]
                yield dict(id=row['id'], site=row['site'], support=row['genre'],
                           hand=row['hand_index'], source=row['source'], index=i,
                           target=label, raw_state=state, context=window,
                           amendment=NOTES.get(key))


def ledger():
    rows = load()
    hits = list(inventory(rows))
    counts = Counter((h['target'],h['raw_state']) for h in hits)
    assert counts == {('AB58','inside'):47, ('AB58','solo'):4, ('AB58','edge'):4,
                      ('A626','solo'):7, ('A626','edge'):6, ('A626','inside'):1,
                      ('A626','addition'):1, ('A624','solo'):18, ('A624','edge'):5,
                      ('A627','solo'):1, ('A540','solo'):1, ('A660','solo'):1}
    assert all(any((h['id'],h['index'])==k for h in hits) for k in NOTES)
    suite = [h for h in hits if h['target']=='AB58' and h['site']=='Khania']
    assert [(h['id'],h['raw_state']) for h in suite]==[
        ('KH9','inside'),('KH11','solo'),('KH22','solo'),('KH24','edge'),
        ('KH63','edge'),('KH74','inside')]
    # Score the frozen succession rule separately on exposed and censored records.
    scores = {}
    for h in suite:
        if h['raw_state']=='inside':
            continue
        raw = h['context']
        if h['raw_state']=='edge' or '?' in raw[3]:
            outcome='abstain'
        else:
            assert raw[3].isdecimal()
            outcome='match' if raw[4].removesuffix('-?')=='A626' else 'failure'
        scores[h['id']] = outcome
    assert scores==dict(KH11='match',KH22='match',KH24='abstain',KH63='abstain')
    assert sum(r['site']=='Khania' and r['genre']=='Tablet' for r in rows)==104
    return dict(attribution=CREDIT, records=len(rows), Khania_tablets=104,
                exposed=['KH11','KH22','KH24','KH63'], succession=scores, contexts=hits)


if __name__=='__main__':
    if not __debug__:
        sys.exit('Assertions must be enabled')
    data = ledger()
    if len(sys.argv)==1:
        assert json.loads((BASE/'incidence.json').read_bytes())==data
        print('PASS',len(data['contexts']),'contexts, 1721 records and 104 Khania tablets')
    elif len(sys.argv)==3 and sys.argv[1]=='--out':
        with Path(sys.argv[2]).open('x') as f:
            for part in (json.dumps(data,ensure_ascii=False, separators=(',',':')), '\n'):
                f.write(part)
    else:
        sys.exit('usage: python3 -B incidence.py [--out NEW_FILE]')
