"""Khania pre-outcome preparation. See KH_PLAN.md. No network calls.

Run 'python3 -B kh.py' to replay the masked predictions.
To check against public commentary supply --sources /directory.
Each local file there is KHWc<catalogue>.html (also accepts <catalogue>.html).
The public source is only needed to audit the extracted catalogue fields.
"""
from collections import Counter
import csv
from hashlib import sha1, sha256
from html.parser import HTMLParser
from io import StringIO
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
ITER = HERE.parents[3]
REV = '9c81beba669a4ffec3f5b29d4e7748d02c060eff'
R = runpy.run_path(str(ITER/'061/corpus.py'))['reader']()
KEYS = sorted(int(k[4:]) for k in R if k.startswith('KHWc'))
assert len(KEYS) == 101

# The comma entry is two separately photographed roundels (GORILA III 125).
# Each plus entry records one joined object. The first is a training/test join
# as is 2059, so neither can be used in either partition.
SPECIAL = {2029:'2029,2030', 2030:'2029,2030', 2044:'2044+2096',
           2059:'2059+2091+2092', 2088:'2088+2089+fr'}
MEMBERS = {2044:(2044,2096), 2059:(2059,2091,2092), 2088:(2088,2089)}
DROP = {2044,2059,2095,2100,2111}
OBJECTS = [k for k in KEYS if k not in (2089,2091,2092,2096)]
assert sorted(j for k in OBJECTS for j in MEMBERS.get(k,(k,))) == KEYS
METHODS = ('seal','seal_alias','hand','hand_seal','hand_alias','number','near','site')


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.text = [], None

    def handle_starttag(self, tag, attrs):
        if tag == 'tr':
            self.rows.append([])
        elif tag == 'td':
            self.text = []

    def handle_data(self, data):
        if self.text is not None:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == 'td':
            self.rows[-1].append(' '.join(''.join(self.text).split()))
            self.text = None


def source_table(d):
    """Retain commentary columns 3 and 4 as fields without any face readings."""
    out = []
    for n in OBJECTS:
        code = SPECIAL.get(n,str(n))
        p = d/f'KHWc{code}.html'
        b = (p if p.exists() else d/f'{code}.html').read_bytes().rstrip()
        blob = sha1(b'blob %d\0'%len(b)+b).hexdigest()
        t = Table()
        t.feed(b.decode('utf-8'))
        headings, row = t.rows
        assert headings[2] == 'no. of impressions'
        assert len(row)==4 or (n==2114 and len(row)==3)
        q = row[2]
        seal = ''
        if len(row)==4 and row[3]:
            if headings[3]=='seal':
                assert n in (2123,2124)
                seal = 'description'
            elif re.search(r'V 236\b',row[3]):
                assert all(s in row[3] for s in ('1A','144','163'))
                seal = 'V236/S144/S163'
            else:
                m = re.match(r'V Supp[.]? 1A (\d+)|V (23[34])',row[3])
                assert m
                seal = 'S'+m[1] if m[1] else 'V'+m[2]
        out.append((n,code,blob,q,seal))
    return csvtext(('object','catalogue','git_blob','impressions','cms'),out)


def csvtext(fields,rows):
    f = StringIO()
    w = csv.writer(f,lineterminator='\n')
    w.writerow(fields)
    w.writerows(rows)
    return f.getvalue()


def hand(k):
    raw = R[f'KHWc{k}']['hand_index']
    if not raw:
        return ''
    return re.fullmatch(r'K?H Wc Scribe (\d+)',raw)[1]


def single(k):
    row = R[f'KHWc{k}']
    seq = [t[2] for t in row['tokens'] if t[3]!='delimiter' and t[1]!='𐝫']
    return ' '.join(seq), not row['lacuna_proxy'] and bool(seq)


def physical(k):
    parts = [single(n) for n in MEMBERS.get(k,(k,))]
    seq = {s for s,_ in parts if s}
    # No concatenation of fragments by default. Unreconciled variants are
    # censored. Require agreement and a complete face under the reader proxy.
    return (next(iter(seq)) if len(seq)==1 else '',
            len(seq)==1 and all(ok for s,ok in parts))


def rows(held=False):
    records = {}
    with (HERE/'kh_carriers.csv').open() as f:
        for row in csv.DictReader(f):
            k = int(row['object'])
            assert k in OBJECTS and k not in records
            hs = {h for m in MEMBERS.get(k,(k,)) if (h:=hand(m))}
            h = hs.pop() if len(hs)==1 else ''
            q = row['impressions']
            alias = '' if row['cms']=='description' else row['cms']
            seal = alias if '/' not in alias else ''
            subset = 'exposed' if k in DROP else 'train' if k<=2070 else 'target'
            seq,ok = physical(k) if held or subset=='train' else ('',False)
            records[k] = dict(k=k, subset=subset, hand=h, seal=seal, seal_alias=alias,
                              hand_seal=h+'_'+seal if h and seal else '',
                              hand_alias=h+'_'+alias if h and alias else '',
                              number=q if q.isdecimal() else '', near=k, site='KH',
                              seq=seq, ok=ok)
    assert list(records)==OBJECTS
    return records


def pool(target,train,method):
    if not target[method]:
        return []
    if method=='near':
        dist = [abs(target['k']-r['k']) for r in train]
        return [r for r,d in zip(train,dist) if d==min(dist)]
    return [r for r in train if r[method]==target[method]]


def call(target,train,method,key='seq'):
    matches = pool(target,train,method)
    tally = Counter(r[key] for r in matches).most_common()
    if not tally or (method=='near' and len(matches)>1):
        return '', ''
    if len(tally)==1:
        return tally[0][0], tally[0][0]
    return '', (tally[0][0] if tally[0][1]>tally[1][1] else '')


def predictions():
    data = rows()
    train = [r for r in data.values() if r['subset']=='train' and r['ok']]
    assert len(train)==65
    assert all(len(r['seq'].split())==1 for r in train)
    strict = [r for r in train if r['k'] not in (2066,2070)]
    fields = ('object','cms_single','cms_group','scribe','exact_count') + tuple(
        m+'_'+suffix for m in METHODS for suffix in ('strict','mode')) + ('near_omit516',)
    output = []
    for k,t in data.items():
        if t['subset']=='target':
            out = [k,t['seal'],t['seal_alias'],t['hand'],t['number']]
            for method in METHODS:
                out.extend(call(t,train,method))
            out.append(call(t,strict,'near')[0])
            output.append(out)
    assert len(output)==24
    return csvtext(fields,output)


if __name__=='__main__':
    if '--sources' in sys.argv:
        source = source_table(Path(sys.argv[sys.argv.index('--sources')+1]))
        p = HERE/'kh_carriers.csv'
        if '--write' in sys.argv:
            p.write_text(source)
        assert source==p.read_text()
    result = predictions()
    path = HERE/'kh_predictions.csv'
    if '--write' in sys.argv:
        path.write_text(result)
    assert path.read_text()==result
    print('KH Wc forecasts', sha256(result.encode()).hexdigest())
