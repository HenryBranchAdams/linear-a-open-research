"""Recheck the AB180 forecast, packet-size claim and damaged counterparts."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import re
import sys

from kh import csvtext
from malia import EDITIONS,PLAIN
from stampcheck import Tests,replay
from wu_input import SHA256

# Only the short numerical and editorial facts needed to score the forecast.
# The full tablet or nodule record is unnecessary for the public checker.
DAMOS=[
    ('163','KN U(1) 172','tablet','*180','1[','plain'),
    ('5538','TH Wu 429','nodule, sealed','*180+DI','','modified')]
# Younger, via linear0.xyz, commentary/048.html. Underlined numerals retained
# as qualified, even where the web word list has no bracket. All four entries
# on one bar. Reassess whole sign and unit strokes independently.
CHIC=[
    ('a1','*164','2','qualified','2 stacked segments'),
    ('a2','*165','2','qualified','edge lost, one conspicuous stroke'),
    ('b','*165','2[','qualified','2 upright strokes beside damage'),
    ('c','*164','2•[','qualified','2 slanted strokes, further trace')]
FIXED={'a1':2,'a2':2,'b':2,'c':2}
THRESHOLD=100


def check_source(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==SHA256
    all_docs=json.loads(raw)['documents']
    docs=[r for r in all_docs if not r['heading'].startswith('PY ')]
    assert (len(all_docs),len(docs))==(5932,4928)
    seen=[]
    for d in docs:
        s=d['content'].replace('\u0323','')
        for m in re.finditer(r'\*180(?!\d)(?:\+[A-Z][A-Z0-9]*)?',s):
            code=m.group()
            adj=re.match(r'\s+([0-9]+(?:\[)?)',s[m.end():])
            who=d['heading'].rsplit(' ',1)[0]
            seen.append((d['id'],who,d['support'],code,
                         adj[1] if adj else '','modified' if '+' in code else 'plain'))
            if d['id']=='163':
                assert s[:m.start()].strip()=='ke-ti-ro' and s.endswith('1[')
            if d['id']=='5538':
                assert 'supra sigillum=X=1' in s and 'o-pa' in s
        assert s.count('*180')==len(re.findall(r'\*180(?!\d)',s))
    assert seen==DAMOS,seen
    print('DĀMOS non-PY check:',len(docs),'records,',len(seen),'star-180 mentions')


def cases(out):
    s=Tests(out,'Q X Y')
    rows=[]
    for id_,who,support,code,amount,kind in DAMOS:
        rows.append([who,'DAMOS '+id_,code,amount,kind,
                     '1–9 if regular' if amount else 'no adjacent amount'])
    rows.append(['KN U(1) 172','Kn172 facsimile','*180','','uncertain',
                 'no separate upright visible before break in drawing'])
    for loc,code,quantity,qualified,trace in CHIC:
        assert int(quantity[0])==FIXED[loc]
        rows.append(['KN Hg 01 '+loc,'Younger, CHIC #048',code,quantity,qualified,trace])
    for (face,offset),(code,old,new,_bound) in EDITIONS.items():
        if code=='AB180' or code[-4:] in {'A600','A601','A602','A603'}:
            rows.append([face+'@'+str(offset),'GORILA I, V',code,new,
                         'plain' if code=='AB180' else 'modified',
                         'corrected' if new!=old else ''])
    (out/'evidence.csv').write_text(csvtext(
        ('object','edition','sign','quantity','qualification','context'),rows))
    # All numbers are discrete. Encode each explicitly even in the shared
    # QF_LRA engine. The irregular values are existence witnesses only.
    def oneof(v,ns):
        return '(or '+' '.join(f'(= {v} {n})' for n in ns)+')'
    def legal(v,ns):
        return {v+'_domain':oneof(v,ns)}
    calls=[]
    # At an edge a normal run beginning with a unit has 1..9 units. For a
    # qualified two, sensitivity also allows any positive regular unit count.
    for name,amounts in [
            ('KN_regular',range(1,10)),
            # Facsimile alone may leave the entire count unobserved.
            ('KN_absent_trace_witnesses',(1,2,7,15,100,105)),
            ('KN_irregular_witnesses',(1,10,15,100,101,105)),
            ('CH_edited',(2,)),
            ('CH_edge',range(2,10)),
            ('CH_qualified',range(1,10)),
            ('CH_irregular_witnesses',(2,15,100,102,105))]:
        obs=legal('Q',amounts)
        s.check(name,obs)
        for tag,term,test in [
                ('bulk','(>= Q 100)',lambda x:x>=100),
                ('small','(<= Q 6)',lambda x:x<=6),
                ('one','(= Q 1)',lambda x:x==1),
                ('packet',oneof('Q',range(15,106,15)),lambda x:x%15==0)]:
            n=sum(map(test,amounts))
            s.pair(name+'_'+tag,obs,term,n>0,n<len(amounts))
            calls.append([name,tag,len(amounts),n,len(amounts)-n])
    (out/'forecast.csv').write_text(csvtext(
        ('condition','claim','values_tested','supports','opposes'),calls))

    # A pair can be two records on side a, or any pair across the bar.
    # Preserve shared occurrences in a combined all-row enumeration as well.
    pairs=[]
    summary=[]
    for name,domains in [
            ('edited',{k:[v] for k,v in FIXED.items()}),
            ('regular_breaks',{'a1':[2],'a2':[2],'b':range(2,10),'c':range(2,10)}),
            ('regular_all',{k:range(1,10) for k in FIXED})]:
        union=set()
        for left,right in product(('a1','c'),('a2','b')):
            domain=list(product(domains[left],domains[right]))
            n=sum(x<y for x,y in domain)
            eq=sum(x==y for x,y in domain)
            obs=legal('X',domains[left])|legal('Y',domains[right])
            s.pair(name+'_'+left+'_'+right,obs,'(< X Y)',n>0,n<len(domain))
            pairs.append([name,left,right,len(domain),n,eq,len(domain)-n-eq])
            union.update(domain)
        s.check(name+'_pair',legal('X',sorted({x for x,_y in union}))|
                legal('Y',sorted({y for _x,y in union})))
        n=scale=strict=packet=0
        for a1,a2,b,c in product(*(domains[k] for k in ('a1','a2','b','c'))):
            n+=1
            scale+=max(a1,c)<THRESHOLD<=min(a2,b)
            strict+=max(a1,c)<min(a2,b)
            packet+=not any(x%15 for x in (a1,a2,b,c))
        summary.append([name,n,scale,strict,packet])
    assert summary[:2]==[['edited',1,0,0,0],['regular_breaks',64,0,0,0]]
    (out/'pairs.csv').write_text(csvtext(
        ('condition','CH164','CH165','assignments','smaller','equal','larger'),pairs))
    (out/'bar.csv').write_text(csvtext(
        ('condition','joint_assignments','scale','strict','packets'),summary))
    # The 15-unit Malia packet was discovered using one correction. Retain
    # the pre-correction and the other modifiers as explicit alternatives.
    fixed={}
    for (face,offset),(code,old,new,bound) in EDITIONS.items():
        if code[-4:] in {'A600','A601','A602','A603'} and new.isdigit():
            fixed[face+'_'+str(offset)]=(code[-4:],int(old),int(new))
    assert sorted(v[2] for v in fixed.values())==[15,30,45,53,120]
    rows=[]
    for key,(code,old,new) in fixed.items():
        rows.append([key,code,old,new,old%15,new%15,new>=100])
    (out/'malia.csv').write_text(csvtext(
        ('row','sign','I','V','I_mod15','V_mod15','V_bulk'),rows))
    assert PLAIN=={'MA4b':100,'MA6b':600,'MA6d':200}
    s.save()


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--damos':
        check_source(Path(sys.argv[2]))
        del sys.argv[1:]
    replay('ab180',cases)
