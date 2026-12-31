"""Check face and candidate relationships without equating spelling with identity.

Optional second pass with external inputs is documented in AUDIT.md.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[2]
OLD = RESEARCH / 'base/corpus/sigla_sequences_2026-09-07.json'
INDEX = RESEARCH / 'campaigns/iterations/047/analysis/overlays/working_discovery_snapshot.json'
BASE = 'https://sigla.phis.me/'
CHANGE = """GO Wc 3|GO Wc 3 latus|HT Wc 3024|KE Wc 2a|KE Wc 2b|KH 87|KH Wc 2059+frr|KH Wc 2063|KH Wc 2074|KH Wc 2079|KH Wc 2088+frr|KH Wc 2095|KH Wc 2121|KH Wc 2122|KH Wc 2124|KN Wa 50|KN Wa 51|KN Wc 42a|KN Wc 42b|KN Wc 48a|KN Wc 48b|MY Zf 2_AB ai|PE Wy 5|PH Wa 52|PK Wy 22|PYR Wc 4a|PYR Wc 4b|SA We 3|SA We 4""".split('|')
DROP = ['KH 97', 'MY Zf 2', chr(96)+'KE Wc 2a', chr(96)+'KE Wc 2b']
EXPECTED = '1718f05be04067296e1f0d4200f5212a6a8fda2b174ce873e3e4826d9f01ec16'
BROWSE = 'aba2f34c3e888b87cfcc6a50585b3c6046e2864a32c23857660399a2917b0218'
EVIDENCE = {
    'PE 6': 'i na [?] te ta na ma je',
    'KH 87': '[?] L A306 J AB23m/BOS',
    'KH 104': '[?] se AB120/GRA J pa *47 da re AB120/GRA [?]',
    'KH Wc 2059+frr': 'A566',
    'KH Wc 2088+frr': '[?]',
    'KH Wc 2124': 'AB61',
    'ZA 11a': 'di di ko ra me ta2 A516 A574 ra ma si e ku ru AB65 AB131a/VIN A555 ku pa A574 pi A310 a AB122/OLIV',
    'ZA 11b': 'e to ri A516 sa A301 ri A574 A518 i de AB60 ku pa A574',
    'ZA 13': '[?] su pa',
    'THE 7a': '[?] AB21f/OVIS',
    'THE 7b': '[?]',
    'THE 8': 'ro A559 A534ter',
    'THE 9': 'te mu sa se',
    'THE 10': 'ki',
    'THE 11': 'A614 [?]',
    'THE 12': 'AB22f/CAP',
    'PE Wy 5': 'AB302/OLE AB40 J',
    'PK Wy 22': 'A344 [?] [?] [?]',
}
# A SigLA sign page omits many numerals. EVIDENCE cannot supply a total or
# prove the absence of any number. Object-level calls require drawing review.
ALIASES = {
    'KH 97': 'KH87', 'PE 6': 'PEZg6',
    'SA We 3': 'SAMWa1', 'SA We 4': 'SAMWe4',
    'THE 7a': 'THEtab.4', 'THE 7b': 'THEtab.4',
    'THE 8': 'THEtab.6', 'THE 9': 'THEtab.5',
    'THE 10': 'THEfr.1', 'THE 11': 'THEfr.2', 'THE 12': 'THEfr.3',
    'KH 68': 'KH68+71', 'GO 2a': 'GO2r', 'GO 2b': 'GO2v',
}


def locator(key):
    return BASE + 'document/' + quote(key, safe='+') + '/'


def candidate(key, index):
    stem = key.replace(' ', '').split('_')[0].split('+')[0].split('latus')[0]
    if key in ALIASES:
        return ALIASES[key]
    if key == 'PK Wy 22':
        return None
    stem = stem.replace('HT123', 'HT123+124').replace('PH31', 'PH(?)31')
    if stem.startswith('HT154'):
        stem = 'HT154' + (stem[5:].lower() or '.')
    if stem not in index and stem.endswith(('a','b')):
        stem = stem[:-1]
    return stem


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_external(folder, expected):
    t = (folder / 'browse.html').read_bytes()
    assert digest(t) == BROWSE, 'SigLA browse changed. Retain new material as a separate version.'
    live = {html.unescape(k) for k in re.findall(
        r'title="View document" href="document/([^/"]+)/"', t.decode())}
    assert live == expected
    for key, signs in EVIDENCE.items():
        item = folder / (key.replace(' ', '').lower() + '.html')
        ins = item.read_text().split('</svg>')[-1].split('</main>')[0]
        calls = re.findall(r'#\d+: (.*?)<span class="role">', ins)
        parsed = [re.sub(r'<[^>]+>', '', s).replace(' (fraction)', '') for s in calls]
        assert parsed == signs.split(), (key, parsed)
    print('External inventory and sign-page calls match')


def check():
    assert __debug__
    raw = OLD.read_bytes()
    assert digest(raw) == '0512f28f757d9330b4fe13e213da6dd583b3562466b459ee77f9558a095a9f4b'
    frozen = {v['document_face']:v for v in json.loads(raw)['documents']}
    index = json.loads(INDEX.read_bytes())
    assert len(index) == 1721 and len(frozen) == 802
    assert set(DROP) <= frozen.keys() and not frozen.keys() & set(CHANGE)
    live = (frozen.keys() - set(DROP)) | set(CHANGE)
    assert len(live) == 827 and digest(('\n'.join(sorted(live))+'\n').encode()) == EXPECTED
    extras = {k for k in CHANGE if candidate(k, index) not in index}
    assert extras == {'PK Wy 22'}
    old = {k for k,v in frozen.items() if 'Tablet  found' in v['metadata_text']}
    diff = {k for k in old if k.replace(' ', '') not in index}
    assert len(old) == 452 and len(diff) == 40
    assert all(candidate(k,index) in index for k in diff)
    assert sum(' Wc ' in k for k in diff) == 6
    assert frozen['KH 97']['metadata_text'].startswith(
        ' Tablet  found at  Khania  (3 cm × 2.9 cm × 0.9 cm)')
    assert all(k in live for k in ['KH 87','KH 97a','KH 97b'])
    assert [s['form'] for s in frozen['PE 6']['sequences']] == ['I-NA-[?]-TE','TA-NA-MA-JE']
    assert index['PEZg6']['support'] == 'Stone object'
    assert index['PEZg6']['transliteratedWords'][:3] == ['I-NA','𐄁','TE']
    assert EVIDENCE['PE 6'].split()[2] == '[?]'
    # The unresolved third sign could supply at most one of the two distinct cues.
    assert sum(t in {'A100','A102','A100/102','A574','[?]'}
               for t in EVIDENCE['PE 6'].split()) < 2
    assert [EVIDENCE[k].count('ku pa A574') for k in ('ZA 11a','ZA 11b','ZA 13')] == [1,1,0]
    assert all(index['ZA11'+s]['transliteratedWords'].count('KU-PA') == 1 for s in 'ab')
    assert 'da re AB120/GRA' in EVIDENCE['KH 104']
    assert 'DA-RE' in index['KH104']['transliteratedWords']
    print('802 − 4 + 29 = 827 SigLA keys. 40/452 nonliteral Tablet keys have candidate links.')
    print('PE 6 = PE Zg 6. Preserved conjunction 0/1. Ratio opportunities 0.')
    print('ZA 11 old groups 2, new readings pending on ZA 11 and 13.')
    return live


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--external', type=Path)
    parser.add_argument('--urls', action='store_true')
    args = parser.parse_args()
    live = check()
    if args.urls:
        for k in EVIDENCE:
            print(k.replace(' ', '').lower()+'.html', locator(k))
    if args.external:
        check_external(args.external, live)
