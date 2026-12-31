"""Audit effective stamp counts and test the published initial-A association."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import sys
from kh import HERE,ITER,R,MEMBERS,OBJECTS,csvtext
from za import sigla
sys.path.insert(0,str(ITER/'056'))
from cases import Study
from engine import ev,read

A='𐘇'
GAP='𐝫'
STROKES={'HTWc3016':'2? or damage','KHWc2117':'2? or scratches',
         'KHWc2069':'hook and crack','PHWc40':'2? or scratches',
         'ZAWc2':'2 or erased MI','GOWc3':'2 or 20 or unresolved',
         'PHWc41':'1 plus J or 1 of J','HTWc3001':'rim J',
         'HTWc3019':'E with WA','KEWc2':'fractional marks',
         'MAWc<5>':'4 with GRA+E'}
EFFECTIVE={'ZAWc2':'2 (4 disputed)','GOWc3':'2','GOWc1a':'5',
           'HTWc3024':'6','MAWc<5>':'1 or 2','PHWc41':'1 or 2 or 4',
           'PYRWc4':'5 reported'}
CHANGES={'HTWc3024':'7 then added clay over one','HTWc3012':'possible covered third',
         'HTWc3006':'possible pressure damage','HTWc3016':'accidental smear no. 2','PHWc39':'possible erasure',
         'PHWc37':'possible rubbing','KHWc2012':'6 [[2]]',
         'KHWc2113':'possible two plus two'}
FOUR={'HTWc3024','MAWc<5>','GOWc1a','ZAWc2'}


def ledger():
    docs=defaultdict(set)
    for d in sigla():
        face=re.sub(r'[\s\x60<>]','',d['document_face'])
        face=re.sub(r'-latus$|[ab]$','',face)
        if 'Wc' not in face:
            continue
        m=re.search(r'Seal impressions: (\d+)',d['metadata_text'])
        p=re.search(r'Period:\s*(.*?)\s*Link',d['metadata_text'])
        docs[face].add((m[1] if m else '',p[1] if p else ''))
    with (HERE/'kh_carriers.csv').open() as f:
        kh={int(r['object']):r['impressions'] for r in csv.DictReader(f)}
    items=[]
    for k,r in R.items():
        if r['genre']!='Roundel' or k=='GOWc1b':
            continue
        keys=[k] if k!='GOWc1a' else [k,'GOWc1b']
        catalogue=''
        if k.startswith('KH'):
            n=int(k[4:])
            if n not in OBJECTS:
                continue
            keys=['KHWc'+str(m) for m in MEMBERS.get(n,(n,))]
            catalogue=kh[n]
        ts=[t for key in keys for t in R[key]['tokens'] if t[3]!='delimiter']
        if k=='ZAWc2':
            assert len(ts)==2 and ts[0][1]==ts[1][1]
            ts=ts[:1]
        def eligible(t,cap):
            return len(t)>1 and all(0x10600<=ord(ch)<=cap for ch in t)
        words=[(x,s) for _,x,s,_,_ in ts if eligible(x,0x10648)]
        broad=[(x,s) for _,x,s,_,_ in ts if eligible(x,0x10740)]
        mark=next(((x.strip(GAP),s) for _,x,s,c,_ in ts if x.strip(GAP)
                    and 0x10600<=ord(x.strip(GAP)[0])<=0x1076c),('',''))
        raw=[s for _,_,s,c,_ in ts if c=='integer']
        key=k.replace('WeWc','Wc').replace('(?)','').strip('ab').replace('<','').replace('>','')
        source=docs.get(key,{('','')})
        assert len(source)==1,(k,source)
        count,period=next(iter(source))
        period={'HTWc3024':'LM IB','GOWc3':'LM IB'}.get(k,period)
        row=dict(object=k,records=' '.join(keys),site=r['site'],period=period,
                 gap_proxy=int(any(R[key]['lacuna_proxy'] for key in keys)),
                 groups=' | '.join(dict.fromkeys(str(t[2]) for t in ts if t[3]!='integer')),
                 strict=words[0][0] if words else '',broad=broad[0][0] if broad else '',
                 first_mark=mark[0],initial_label=mark[1] or '',
                 raw_integer=' '.join(raw),stroke_audit=STROKES.get(k,''),
                 sigla=count,catalogue_KH=catalogue,
                 impression_audit=EFFECTIVE.get(k,count or catalogue),
                 change=CHANGES.get(k,''),source=r['source'])
        items.append(row)
    assert len(items)==146 and sum(len(r['records'].split()) for r in items)==151
    assert {r['object'] for r in items if r['raw_integer']}==FOUR-{'ZAWc2'}|{'PHWc41'}
    return items


def scores(records):
    tables=[]
    results={}
    for group in ('strict','broad','first_mark'):
        pool=[r for r in records if r[group]]
        freq=Counter(r[group][0] for r in pool)
        for sign,n in sorted(freq.items()):
            rows=[r for r in pool if r[group][0]==sign]
            tables.append([group,sign,n,len({r['site'] for r in rows}),
                           len({r[group] for r in rows}),
                           sum(r['object'] in FOUR for r in rows),
                           sum(bool(r['raw_integer']) for r in rows),
                           ' '.join(r['object'] for r in rows)])
        variants={}
        for tag,positive in [('published',FOUR),('no_ZA',FOUR-{'ZAWc2'}),
                             ('3016',FOUR|{'HTWc3016'}),('GO3',FOUR|{'GOWc3'}),
                             ('PH41',FOUR|{'PHWc41'}),
                             ('all_strokes',FOUR|{'GOWc3','PHWc41','HTWc3016','KHWc2117',
                                                   'KHWc2069','PHWc40'})]:
            z=Counter((r[group][0]==A,r['object'] in positive) for r in pool)
            variants[tag]=[z[t] for t in ((True,True),(True,False),(False,True),(False,False))]
        results[group]=variants
        if group in ('strict','broad'):
            # Under site-restricted exchangeability and an exact all-A match.
            assert variants['published'][:3]==[4,0,0]
            denom=1
            bysite={}
            for site in sorted({r['site'] for r in pool}):
                subset=[r for r in pool if r['site']==site]
                h=sum(r['object'] in FOUR for r in subset)
                denom*=comb(len(subset),h)
                bysite[site]=[len(subset),h]
            results[group].update(site_counts=bysite,site_permutations=denom)
    x=defaultdict(Counter)
    for k,r in R.items():
        if r['genre']=='Roundel':
            continue
        first=next((t for _,t,_,_,_ in r['tokens'] if len(t)>1 and all(
            0x10600<=ord(v)<=0x10648 for v in t)),None)
        if first:
            flag='A' if first[0]==A else 'other'
            x[r['genre']][flag]+=1
            x[r['genre']][flag+'_number']+=any(c=='integer' for _,_,_,c,_ in r['tokens'])
    results['outside']=x
    return results,tables


def run(out):
    s=Study(out,'N F W H L M D K X U T')
    rows=ledger()
    result,by_sign=scores(rows)
    (out/'roundels.csv').write_text(csvtext(rows[0].keys(),(r.values() for r in rows)))
    (out/'initials.csv').write_text(csvtext(('scope','initial','objects','sites','groups',
                           'published','raw_number','members'),by_sign))
    (out/'scores.json').write_text(json.dumps(result,indent=1)+'\n')
    def check(k,obs,sat=True):
        s.test(k,obs,'sat' if sat else 'unsat',core=not sat)
    def pair(k,obs,term,yes=True,no=True):
        check(k+'_yes',obs|{'test':term},yes)
        check(k+'_no',obs|{'opposite':'(not '+term+')'},no)
    def counts(n,final,w):
        return {'observed_written':'(= W %d)'%w,'initial':'(= N %d)'%n,
                'visible':'(= F %d)'%final}
    ht=counts(7,6,6)
    for name,n,f,w in [('HT3024',7,6,6),('GO1',5,5,5),('ZA_two',2,2,2),
                       ('ZA_four',4,4,2),('GO3_two',2,2,2),('GO3_twenty',2,2,20)]:
        b=counts(n,f,w)
        check(name,b)
        pair(name+'_final',b,'(= F W)',f==w,f!=w)
        if name in ('HT3024','GO1'):
            pair(name+'_original',b,'(= N W)',n==w,n!=w)
    m=ht|{'covered':'(= L 1)','layer':'(= M 1)',
          'cover_count':'(= F (- N L))',
          'simple_pressure_no_material':'(=> (= H 1) (= M 0))',
          'binary':'(and (or (= H 0) (= H 1)) (or (= M 0) (= M 1)) (or (= D 0) (= D 1)) (or (= T 1) (= T 0)))'}
    check('material',m)
    pair('simple_pressure',m,'(= H 1)',False,True)
    pair('intent',m,'(= D 1)')
    pair('no_layer_audit',{k:v for k,v in m.items() if k!='layer'},'(= H 1)')
    pair('no_mass_rule',{k:v for k,v in m.items() if k!='simple_pressure_no_material'},'(= H 1)')
    pair('revised_number',m,'(= T 1)')
    stock=m|{'inventory_before':'(= X 6)','inventory_after':'(= U (+ X K))',
             'receipt_issue_or_static':'(or (= K W) (= K (- W)) (= K 0))'}
    check('stock',stock)
    for n in (0,6,12):
        pair('after_'+str(n),stock,'(= U %d)'%n)
    ma={'written_four':'(= W 4)','stamps':'(or (= F 1) (= F 2))',
        'fraction':'(and (> X 0) (< X 1))'}
    check('MA',ma)
    pair('MA_count',ma,'(= W F)',False,True)
    pair('MA_groups',ma,'(= (* 4 X) F)')
    expanded=ma|{'group_formula':'(= (* 4 X) F)'}
    check('MA_forced',expanded)
    pair('MA_fraction',expanded,'(or (= X (/ 1 4)) (= X (/ 1 2)))',True,False)
    for n in (1,2):
        pair('MA_'+str(n),expanded,'(= F %d)'%n)
    ph={'one':'(= W 1)','alternative_stamps':'(or (= F 1) (= F 2) (= F 4))',
        'proper_fraction':'(and (> X 0) (< X 1))'}
    check('PH',ph)
    pair('PH_one_of_J',ph,'(= W F)')
    pair('PH_addition',ph,'(= (+ W X) F)',False,True)
    ceiling='(and (< (- F 1) (+ W X)) (<= (+ W X) F))'
    pair('PH_ceiling',ph,ceiling)
    up=ph|{'ceiling':ceiling}
    check('PH_up',up)
    pair('PH_two',up,'(= F 2)',True,False)
    # Test whether the same group-size rule must fit E and additive J.
    # Under the MA rule with X < 1, a PH whole plus X cannot be F exactly.
    pair('MA_as_whole_plus',ma,'(= (+ W X) F)',False,True)
    pair('MA_ceiling',ma,ceiling,False,True)

    s.save()


def check():
    ref = HERE/'amend'
    with TemporaryDirectory() as tmp:
        out=Path(tmp)/'amend'
        run(out)
        for key in ('roundels.csv','scores.json','initials.csv'):
            assert (out/key).read_bytes()==(ref/key).read_bytes()
        a,b=[json.loads((p/'results.json').read_text()) for p in (ref,out)]
        assert a['variables']==b['variables'] and a['cases'].keys()==b['cases'].keys()
        assert {p.stem for p in (ref/'queries').glob('*.smt2')}==set(a['cases'])
        for key,gold in a['cases'].items():
            now = b['cases'][key]
            assert now['status']==gold['status'] and now.get('conflict')==gold.get('conflict')
            file = 'queries/'+key+'.smt2'
            assert (ref/file).read_bytes()==(out/file).read_bytes()
            clauses = dict(re.findall(r'; ([^\n]+)\n\(assert (.*)\)',(ref/file).read_text()))
            def valid(values,keys):
                assert set(values)==set(a['variables'].split())
                assignment = {k:Fraction(v) for k,v in values.items()}
                assert all(ev(read(clauses[k]),assignment) is True for k in keys)
            if gold['status']=='sat':
                valid(gold['values'],clauses)
            else:
                conflict=set(gold['conflict'])
                assert conflict==set(gold['delete_one'])
                for omit,m in gold['delete_one'].items():
                    valid(m,conflict-{omit})
    print('Roundel revisions, count and initial-sign screen verified.')


if __name__=='__main__':
    if sys.argv[1:]==['--regenerate']:
        run(HERE/'amend')
    else:
        assert __debug__ and not sys.argv[1:]
        check()
