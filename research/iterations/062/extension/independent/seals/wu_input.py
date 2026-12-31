"""Extract a minimal feature ledger. Needs the pinned DĀMOS v2 input only for audit."""
from hashlib import sha256
from io import StringIO
from pathlib import Path
import csv
import json
import re
import sys

HERE = Path(__file__).resolve().parent
SHA256 = 'eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2'
HEAD = ('damos','object','support','deposit','scribe','seal','product','sex',
        'term','facet','context','dot','term_dot','breaks','over')
VOCAB = {'o-pa','qe-te-o','qe-te-a2','a-pu-do-si','a-pu-do-ke','do-ke','po-ro-e-ko-to'}
FIND = re.compile(r'(?<![a-zA-Z\d*\-])(?:[a-z\d*]+-)+[a-z\d*]+(?![a-zA-Z\d*\-])')
PRODUCT = re.compile(r'(?<![\w+])(BOS|OVIS|SUS|CAP|WE|\*190|\*180\+DI)(?::([mfx]))?(?!\w)')
EXTRA = {'a-ko-ra','a-ko-ra-jo','te-qa-de','te-qa-jo','a2-pa-a2-de','me-ka-ro-de',
         'pa-ro','a-e-ri-qo','i-je-ro','i-je-ra','a-ma-ru-to','ki-ri-ta-de'}


def label(r):
    # Keep actual edited headings incl. the atypical 'Ws(1)' group.
    match = re.search(r'^([A-Z]+) ([A-Z][a-z]?(?:\(1\))?) (<?\d+>?)',r['heading'])
    assert match, r['heading']
    return ' '.join(match.groups())


def extract(file):
    b = file.read_bytes()
    assert sha256(b).hexdigest()==SHA256
    buf = StringIO()
    w = csv.writer(buf,lineterminator='\n')
    w.writerow(HEAD)
    objs = []
    for r in json.loads(b)['documents']:
        typ = r['support']
        if typ not in {'nodule, sealed','irregular nodule, sealed','nodule, unsealed',
                       'nodulus','seal'}:
            continue
        obj = label(r)
        objs.append(obj)
        s = r['content']
        dot = '\u0323' in s
        dotted_words = ''.join('*' if c=='\u0323' else c for c in s)
        s = s.replace('\u0323','')
        # Only this selected word crosses facets. Keep the site and the
        # original split in the facet field. No reconstruction of gaps.
        combined = re.sub(r'po-ro-e-ko-\s+γ\s+-to','po-ro-e-ko-to',s)
        words = FIND.findall(combined)
        terms = [x for x in words if x in VOCAB]
        assert len(terms)<=1
        others = [x for x in words if x.startswith(('o-pe','o-o-pe','qe-te-')) and x not in VOCAB]
        assert not others
        cues = [x for x in words if x in EXTRA]
        if '*171' in s:
            cues.append(' '.join(re.search(r'\*171\s+[0-9]+',s)[0].split()))
        if obj=='TH Wu 56':
            assert '[•]-pe-re-ta' in s
            cues.append('[?]-pe-re-ta')
        if re.search(r'(?<![a-z\-])o(?![a-z\-])',s):
            cues.append('isolated o?')
        seal = re.search(r'sigillum=([A-Z](?:=1)?)',s)
        if not seal:
            seal = re.search(r'sigillum (CMS VS1B \d+)',s)
        breaks = []
        if any(x in s for x in '[]•'):
            breaks.append('gap')
        if 'vest.' in s:
            breaks.append('traces')
        if 'mut.' in s or 'mutil' in s:
            breaks.append('mutilated')
        if 'deest' in s:
            breaks.append('lost')
        facet = ''
        term = terms[0] if terms else ''
        if term:
            facet = 'β+γ' if s!=combined else re.findall(r'[αβγ]',s.split(term)[0])[-1]

        goods = PRODUCT.search(s)
        # DĀMOS 74 has an auxiliary lower case we, 78 has secondary WE.
        # Use the species where present. Never infer the sheep/other in WE.
        dep = (r['find_area'] or '').removeprefix('TH, ') if r['site']=='Thebes' else ''
        w.writerow((r['id'],obj,typ,dep,r['scribe'] or '',seal[1] if seal else '',
                    goods[1] if goods else '',(goods[2] or '') if goods else '',
                    term,facet,' | '.join(cues),int(dot),int(bool(term and dot and term not in dotted_words)),
                    ' '.join(breaks),
                    int('supra sigillum' in s)))
    assert len(set(objs))==len(objs)==129
    return buf.getvalue()


if __name__=='__main__':
    result = extract(Path(sys.argv[1]))
    ledger = HERE/'wu_carriers.csv'
    if '--write' in sys.argv:
        ledger.write_text(result)
    assert ledger.read_text()==result
    print('Verified 129 support rows against DĀMOS v2, CC BY-NC-SA 4.0, F. Aurora, Oslo.')
