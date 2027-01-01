"""Does a KN U word match a locally identified label on a flock tablet?"""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
import csv
import json
import re
import sys
from io import StringIO

from kh import HERE,R,csvtext
from wu_input import SHA256
from stampcheck import Tests,replay

FLOCK=HERE.parents[2]/'flocks'
sys.path.insert(0,str(FLOCK))
from mask import label

UFILE=HERE/'kn_u_features.csv'
UHEAD=('damos','object','register','hand','area','line','token','initial',
       'slash','status','length','label')
TARGET='ke-ti-ro'
FLAGS='[]•̣?~⌞⌟⟦⟧<>\''
# A name can contain an undeciphered sign such as *22. Avoid joining broken
# tokens across spaces, lines or tablet fragments. Keep damaged leads visible.
SPELLING=re.compile(r'(?:[a-z]\w*|\*\d+)(?:-(?:[a-z]\w*|\*\d+))+',re.ASCII)


def source(path):
    b=path.read_bytes()
    assert sha256(b).hexdigest()==SHA256
    all_docs=json.loads(b)['documents']
    u=[d for d in all_docs if d['heading'].startswith('KN U')]
    assert len(u)==68 and all(d['series']=='U' for d in u)
    assert len({d['heading_short'] for d in u})==68
    assert [r['id'] for r in u if TARGET in r['content']]==['163']
    d=next(d for d in all_docs if d['id']=='1221')
    assert d['heading']=='KN Da 1323 + 5243 + 5325 + fr. (117)'
    assert d['find_area']=='KN, J1' and TARGET in d['content']
    # Distinguish the hand in parentheses from the database's scribe
    # field, which is empty at U 172. Check the cross-register contrast.
    target=next(d for d in u if d['id']=='163')
    assert target['heading']=='KN U(1) 172 (124-9)' and not target['scribe']
    assert target['find_area']=='KN, C' and d['scribe']=='117'
    z=next(d for d in u if d['heading'].startswith('KN Uf(1) 121 '))
    assert re.search(r'/\s+qe-da-do-ro\s+,\s+pa-na-so',z['content'])
    assert z['find_area']=='KN, C'
    assert 'ri-wi-so' not in next(d for d in u if d['heading'].startswith('KN Uf(1) 111 '))['content']
    t=next(d for d in u if d['heading'].startswith('KN U 4478 '))
    assert any(l.startswith('.20') and 'e-ke-me-de' in l for l in t['content'].splitlines())
    rows=[]
    for d in u:
        first=True
        count=0
        site,reg,num=d['heading_short'].split()
        group='U'+(d['subseries'] if d['subseries']!='-' else '')
        head=[d['id'],reg+' '+num,group,d['scribe'] or '',
              (d['find_area'] or '').replace('KN, ','')]
        for ln,src in enumerate(d['content'].splitlines(),1):
            units=src.split()
            if units and re.fullmatch(r'\.(?:\d+[ab]?|[ABab])',units[0]):
                units=units[1:]
            for n,raw in enumerate(units):
                initial=int(first)
                first=False
                if '-' not in raw or not re.search('[a-z]',raw):
                    continue
                clean=raw.translate(str.maketrans('','',FLAGS))
                flag=('clear' if clean==raw and SPELLING.fullmatch(raw)
                      else 'marked')
                # Before slash allow the comma also printed in some editions.
                flank=lambda seq: bool(seq and (seq[0]=='/' or seq[:2]==[',','/']))
                where='L' if flank(units[n+1:]) else ('R' if flank(units[:n][::-1]) else '-')
                count+=1
                rows.append(head+[ln,n,initial,where,flag,clean.count('-')+1,
                                  label('W',clean)])
        if count==0:
            rows.append(head+['','','','','none','',''])
    return csvtext(UHEAD,rows)


def flocks():
    j=lambda filename:json.loads((FLOCK/filename).read_text())
    key=j('key.json')
    ref=key['documents']
    sy=key['symbols']
    controlled=[z for z in j('roles.json')['rows'] if z['layer']=='direct']
    controls={(z['doc'],z['lineIndex'],z['x']):z['role'] for z in controlled}
    seen=Counter()
    marked=[]
    all_words=defaultdict(list)
    calibrate=[]
    for fold in ('development','test'):
        for d in j(fold+'.json')['documents']:
            doc=d['id']
            dt=ref[doc]
            if dt['group'] not in ('Da','Db','Dc','Dd','De','Df','Dg','Dk'):
                continue
            seen[dt['group']]+=1
            for il,l in enumerate(d['lines']):
                if l['line'].startswith(('v.','lat.')):
                    break
                ts=l['tokens']
                for i,t in enumerate(ts):
                    if t['t']!='word':
                        continue
                    tag=t['v']
                    if t['flags']:
                        if sy[tag] in ('e-ke-me-de','ri-wi-so'):
                            marked.append((dt['heading'],sy[tag],'-'.join(t['flags'])))
                        continue
                    assert label('W',sy[tag])==tag
                    a=[x['v'] for x in ts[i+1:i+3]]
                    b=[x['v'] for x in ts[max(0,i-2):i]][::-1]
                    flank=lambda x: bool(x and (x[0]=='/' or x==[',','/']))
                    slot='L' if flank(a) else ('R' if flank(b) else '-')
                    answer=controls.get((doc,il,t['x']),'')
                    if answer:
                        calibrate.append((dt['heading'],fold,slot,answer))
                    all_words[tag].append((dt['heading'],slot,answer))
    assert sum(seen.values())==492
    assert all_words[label('W',TARGET)]==[('KN Da(-) 1323','L','')]
    return sy,all_words,calibrate,marked


def run(out):
    study=Tests(out,'A B C H')
    sy,words,cal,marked=flocks()
    (out/'reported_links.csv').write_text(csvtext(('D','shared_candidate','qualification'),sorted(marked)))
    key=list(csv.DictReader(StringIO(UFILE.read_text())))
    assert len(set(k['damos'] for k in key))==68
    assert len([r for r in key if r['label']==label('W',TARGET)])==1
    tally=Counter()
    complete=Counter()
    matched=Counter()
    domains=defaultdict(set)
    ledger=[]
    for row in key:
        typ=row['register']
        if row['status']=='none':
            continue
        code=row['label']
        f=(typ,'initial' if row['initial']=='1' else 'other')
        tally[f]+=1
        if row['status']=='clear':
            complete[f]+=1
            if code in words:
                matched[f]+=1
        if code not in words:
            continue
        for hd,slot,answer in words[code]:
            ledger.append([row['object'],row['line'],row['token'],row['initial'],
                           row['status'],row['slash'],sy[code],hd,slot,answer])
            if row['status']=='clear':
                domains[(row['object'],sy[code])].add(slot)
    (out/'pairs.csv').write_text(csvtext(
        ('U','line','token','initial','status','U_side','shared','D','D_side','direct_role'),ledger))
    totals=[[r,p,tally[r,p],complete[r,p],matched[r,p]]
            for r in ('U','Uc','Ud','Uf') for p in ('initial','other')]
    (out/'counts.csv').write_text(csvtext(
        ('register','position','all_tokens','clear_tokens','clear_with_D'),totals))
    (out/'units.csv').write_text(csvtext(
        ('tablet','shared','positions'),[(o,w,''.join(sorted(v))) for (o,w),v in sorted(domains.items())]))
    (out/'controls.csv').write_text(csvtext(
        ('D','fold','side','direct_role'),cal))
    ct=Counter((f,s,r) for _,f,s,r in cal)
    (out/'calibration.csv').write_text(csvtext(
        ('fold','side','handler','place','collector'),
        [[f,s]+[ct[f,s,k] for k in ('handler','place','collector')]
         for f in ('development','test') for s in ('L','R','-')]))
    assert sum(ct[f,'L','handler'] for f in ('development','test'))==25
    assert sum(ct[f,'R','place'] for f in ('development','test'))==30
    assert sum(1 for _,_,s,_ in cal if s in ('L','R'))==55
    assert sum(complete.values())==80 and sum(matched.values())==17
    assert len(domains)==17 and sum('L' in v for v in domains.values())==2
    assert domains['Uf(1) 121','qe-da-do-ro']=={'L'}
    assert any(r[0]=='Uf(1) 121' and r[5]=='R' and r[6]=='qe-da-do-ro' for r in ledger)
    # C049 labels are modern readings. This comparison tests only the
    # literal labels in that layer. Do not merge variants or strip unknowns.
    seven={w.upper().replace('-','') for (_o,w) in domains}
    assert len(seven)==7
    overlap=[(doc,i,w) for doc,row in R.items() for i,_t,w,_c,_v in row['tokens']
             if str(w).upper().replace('-','') in seven]
    assert not overlap,overlap
    # One token in the left slot. Values label local-person, place,
    # collector. Identity, role on U and economic orientation are distinct.
    options=lambda x:'(or '+ ' '.join(f'(= {x} {i})' for i in range(3))+')'
    base={'D_slot':options('A'),'U_role':options('B'),
          'same_referent':'(or (= C 0) (= C 1))','direction':'(or (= H 0) (= H 1))'}
    study.check('base',base)
    study.pair('role_without_rule',base,'(= A 0)')
    fixed=base|{'transfer_left_rule':'(= A 0)'}
    study.check('left',fixed)
    study.pair('left_handler',fixed,'(= A 0)',True,False)
    study.pair('left_place',fixed,'(= A 1)',False,True)
    study.pair('left_collector',fixed,'(= A 2)',False,True)
    study.pair('U_person',fixed,'(not (= B 1))')
    lexical=fixed|{'personal_U':'(not (= B 1))'}
    study.check('lexical',lexical)
    study.pair('U_place',lexical,'(= B 1)',False,True)
    study.pair('U_same_role',lexical,'(= A B)')
    study.pair('U_same_party',lexical,'(= C 1)')
    study.pair('movement',lexical|{'same':'(= C 1)','same_role':'(= A B)'},'(= H 1)')
    study.save()


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1] in {'--extract','--damos'}:
        text=source(Path(sys.argv[2]))
        if sys.argv[1]=='--extract':
            UFILE.write_text(text)
            sys.argv[1:]=['--regenerate']
        else:
            assert text==UFILE.read_text()
            del sys.argv[1:]
    replay('ketiro',run)
