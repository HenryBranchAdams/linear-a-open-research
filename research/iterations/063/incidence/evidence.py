"""Derive compact occurrence, affiliation and livestock data from registered DĀMOS heads."""
from collections import Counter
from pathlib import Path
import json
import re
import sys

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[1]
sys.path.insert(0,str(ROOT/'062/flocks'))
import mask

CENSUS=('Da','Db','Dc','Dd','De','Df','Dg')
FIRST=CENSUS+('Dn','Dk','Dl','B-','As','C-')
MORE=('Ce','Cf','Ch','Cg','Co','Ca')
PAIRS=('Cn','Ta')
DMG=('Dv','D-')
GROUPS=FIRST+MORE+('Ak','Bk')+DMG
FOCI=('su-ki-ri-ta','a-ki-wa-ta')
CREDIT=(mask.CREDIT.split('Opaque')[0]+'CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/'
        +' Derived incidence, sign positions, flags and conditional counts, C063.')
META={'deest','fragmentum','mutila','pars','regulis','reliqua','separatum','sine','qs'}
EXTRA=set('BOS BOS:f BOS:m BOS:x BOS+SI CAP CAP:f CAP:m CAP:x EQU EQU:f EQU:m KO '
          'OVIS+TA PO Q SUS SUS+SI SUS:f SUS:m SUS:x TELA;1 TELA;x VIN WE X ZE '
          '*200VAS *201VAS *202VAS *203VAS *204VAS *214VAS *228VAS A B E'.split())


def derive(rec):
    symbols={}
    unit=mask.group(rec)
    head=rec['heading_short']
    key=rec['id']
    tokens=mask.tokens(rec,symbols,[])
    # Word record = line ordinal, printed line, ordinal token, identity, flags,
    # first word on line, immediate left/right of slash, VIR next, nearby numeral.
    occurrences=[]
    sheep=[]
    front=True
    first=None
    words_above=[]
    open_front=False
    for i,line in enumerate(tokens):
        label=line['line']
        if label.startswith(('lat.','v.')):
            front=False
        part=[]
        for t in line['tokens']:
            kind,code,flags=t['t'],t['v'],t['flags']
            val=symbols.get(code,code)
            if val in ('v.','v.↗','lat.'):
                front=False
            if kind=='word' and (val in META or val.startswith((':','.', '•:')) or
                               re.fullmatch(r'\*[0-9]{3}|[αβγδ]|.*⌜.*',val)):
                kind='other'
            part.append((kind,val,flags))
        def get(j):
            return part[j] if 0<=j<len(part) else ('end','',[])
        def skip_comma(j,delta):
            return j+delta if get(j)[:2]==('divider',',') else j
        def valid(j):
            return get(j)[0]=='word' and not get(j)[2]
        previous_word=False
        for j,(kind,val,flags) in enumerate(part):
            if front and (kind in ('trace','gap') or 'broken' in flags):
                open_front=True
            if front and first is None and kind=='divider' and val=='/':
                a=skip_comma(j-1,-1)
                b=j+1
                first=[i,j,a if valid(a) and not flags else None,
                       b if valid(b) and not flags else None,bool(words_above)]
            if kind=='word':
                k=skip_comma(j+1,1)
                is_left=get(k)[:2]==('divider','/')
                is_right=get(j-1)[:2]==('divider','/')
                mark='L' if is_left else 'R' if is_right else ''
                vir=get(k)[:2]==('item','VIR') and not get(k)[2]
                distance=next((n-j for n in range(j+1,len(part))
                               if get(n)[0]=='number' and not get(n)[2]),None)
                occurrences.append([i,label,j,val,flags,not previous_word,mark,vir,distance])
                previous_word=True
            if not front or not (kind=='item' and str(val).startswith('OVIS')):
                continue
            prev=get(j-1)
            mod=prev[1] if prev[0]=='word' and prev[1] in ('o','pa','pe','ki') else ''
            num=get(j+1)
            reasons=set(flags)
            if mod:
                reasons.update(prev[2])
            if num[0]!='number':
                n=None
                reasons.add('missing')
            else:
                n=num[1]
                reasons.update(num[2])
            if val not in ('OVIS:m','OVIS:f'):
                reasons.add('class')
            sheep.append([i,label,val,mod,n,sorted(reasons)])
        words_above.extend(v for t,v,f in part if t=='word' and not f)
    return dict(id=key,head=head,reg=unit,hand=rec['scribe'],joins=rec['joins'],
                first=first,words=occurrences,animals=sheep,broken=open_front)


def select(path):
    blob=path.read_bytes()
    assert mask.checksum(blob)==mask.PIN
    rows=[r for r in json.loads(blob)['documents'] if
          (r['site']=='Knossos' and mask.group(r) in GROUPS) or
          (r['site']=='Pylos' and mask.group(r) in PAIRS)]
    assert len(rows)==len({r['id'] for r in rows})==len({r['heading_short'] for r in rows})==1258
    # Multiple joined pieces already share one heading. No repeated numbered part.
    heads=set()
    for r in rows:
        parts=[r['heading_short'].split()[-1]]+re.findall(r'[0-9]{3,}',r['joins'] or '')
        for part in parts:
            uid=(r['site'],part)
            assert uid not in heads,uid
            heads.add(uid)
    active=mask.ITEMS
    try:
        mask.ITEMS=active|EXTRA
        data=[derive(r) for r in rows]
    finally:
        mask.ITEMS=active
    return dict(attribution=CREDIT,registers=dict(sorted(Counter(r['reg'] for r in data).items())),
                records=data)


def save(path,data):
    # One line per carrier.
    compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    front={k:v for k,v in data.items() if k!='records'}
    text=compact(front)[:-1]+',"records":[\n'+',\n'.join(compact(r) for r in data['records'])+'] }\n'
    path.write_text(text,encoding='utf8')


if __name__=='__main__':
    source,destination=map(Path,sys.argv[1:])
    data=select(source)
    save(destination,data)
    print(data['registers'])
