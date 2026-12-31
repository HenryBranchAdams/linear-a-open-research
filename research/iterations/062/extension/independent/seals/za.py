"""Operational segmentation tests for HM 84. Run with Python 3.12, -B."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from kh import HERE, ITER, R, csvtext

GAP = '𐝫'
ZA = 'ZAWc2'
S = '𐘇𐘠𐘾𐘇𐘬𐘺'
PROBES = {'A-TI-KA':S[:3],'A-DU-KO':S[3:],'A-DU':S[3:5],
          'KO':S[5:],'A-TI-KA-A-DU':S[:5],'A-TI-KA-A-DU-KO':S,
          'A-DU-KO-MI':S[3:]+'𐘻','A-TI-KA-A-DU-KO-MI':S+'𐘻',
          '*21F':'𐘐','*23M':'𐘖','GRA+E':'𐛴','VIN':'𐙍'}


def sigla():
    return json.loads((ITER.parent/'base/corpus/sigla_sequences_2026-09-07.json').read_text())['documents']


def reading(r):
    return [(i,t,s,c) for i,t,s,c,_ in r['tokens'] if c!='delimiter']


def scan(out):
    # Compare each probe to all other indexed sequences, including subgroups.
    # A real internal gap breaks continuity. Never score two facsimile encodings.
    assert len(R)==1721
    assert [t for i,t,s,c in reading(R[ZA])]==[S+'𐘻']*2
    ledger,compound,singles,heads = [], [], defaultdict(Counter), []
    for k,r in R.items():
        if k==ZA:
            continue
        seq = reading(r)
        for pos,(i,t,s,c) in enumerate(seq):
            after = seq[pos+1:pos+3]
            num = bool(after and after[0][3]=='integer')
            amount = bool(after and after[0][3] in ('integer','fraction_group'))
            near = ' '.join(str(y) for _,_,y,_ in after)
            for name,v in PROBES.items():
                if v in t:
                    role = 'whole' if v==t else 'edge-gap' if v==t.strip(GAP) else 'inside'
                    ledger.append([k,i,name,role,s,near,int(num),int(amount)])
                    if name=='A-DU' and role=='whole':
                        line_initial = i==0 or r['tokens'][i-1][1]=='\n'
                        heads.append([k,i,int(i==0),int(line_initial),int(num),near])
                if v.startswith(t) and t and GAP not in t and len(t)<len(v):
                    z = t
                    for j,x,y,f in seq[pos+1:pos+len(v)]:
                        if not x or GAP in x:
                            break
                        z+=x
                        if z==v:
                            compound.append([k,i,j,name])
                            break
                        if not v.startswith(z):
                            break
            # Every exact one-character sign, not just singletons with quantities.
            if len(t)!=1 or not 0x10600<=ord(t)<=0x10740:
                continue
            for region in ['any']+(['Zakros'] if r['site']=='Zakros' else []):
                a=singles[region,t]
                a['count']+=1
                a['integer']+=num
                a['amount']+=amount
                a[str(s)]+=1
    (out/'matches.csv').write_text(csvtext(
        ('record','offset','probe','relation','indexed','following','next_integer','next_amount'),ledger))
    (out/'split.csv').write_text(csvtext(('record','start','end','probe'),compound))
    (out/'heads.csv').write_text(csvtext(
        ('record','offset','record_initial','reader_line_initial','next_integer','following'),heads))
    assert len(heads)==7 and all(h[3]==1 and h[4]==0 for h in heads)
    summary={}
    rows=[]
    alphabet=sorted(set(t for reg,t in singles)|{S[-1]})
    for region in ('any','Zakros'):
        for t in alphabet:
            a=singles[region,t]
            labels='|'.join(sorted(set(a)-{'count','integer','amount'}))
            rows.append([region,t,labels or ('KO' if t==S[-1] else ''),a['count'],a['integer'],a['amount']])
        assert not singles[region,S[-1]]['count']
        pool=[singles[region,t] for t in alphabet if singles[region,t]['count']]
        summary[region]={'whole_single_types':len(pool),'integer_single_types':sum(a['integer']>0 for a in pool),
                         'amount_single_types':sum(a['amount']>0 for a in pool),
                         'KO_groups':sum(1 for k,_,n,*_ in ledger if n=='KO' and (
                             region=='any' or R[k]['site']==region))}
    (out/'singles.csv').write_text(csvtext(
        ('region','character','readings','tokens','next_integer','next_amount'),rows))
    for name in PROBES:
        # Remove all other study roundels for out-of-family opportunities.
        hits=[h for h in ledger if h[2]==name and R[h[0]]['genre']!='Roundel']
        whole=[h for h in hits if h[3]=='whole']
        summary[name]=dict(non_Wc_whole=len(whole),integer=sum(h[-2] for h in whole),
                           amount=sum(h[-1] for h in whole),
                           gap=sum(h[3]=='edge-gap' for h in hits),
                           inside=sum(h[3]=='inside' for h in hits))
    assert [h[0] for h in ledger if h[2]=='KO' and h[3]=='edge-gap']==['HT62+73']
    docs=sigla()
    assert not any(s['form']=='KO' for d in docs for s in d['sequences'])
    assert {d['document_face'].replace(' ','') for d in docs if any(
        s['form']=='A-DU' for s in d['sequences'])}=={h[0] for h in heads}
    assert [s['form'] for d in docs if d['document_face']=='ZA Wc 2'
            for s in d['sequences']]==['A-TI-KA','A-DU-KO-MI']
    summary['sigla_documents']=len(docs)
    (out/'score.json').write_text(json.dumps(summary,indent=1)+'\n')


if __name__=='__main__':
    assert __debug__
    path=HERE/'za'
    if sys.argv[1:]==['--regenerate']:
        path.mkdir(exist_ok=True)
        scan(path)
    else:
        assert not sys.argv[1:]
        with TemporaryDirectory() as tmp:
            scan(Path(tmp))
            assert {f.name for f in path.iterdir()}=={f.name for f in Path(tmp).iterdir()}
            for f in path.iterdir():
                assert f.read_bytes()==(Path(tmp)/f.name).read_bytes()
        print('ZA Wc 2 segmentation, opportunity and alternative-edition screen verified.')
