"""Cross-check PA-SE/PA-SE-JA and ZA contrasts without sign-value weights."""
from collections import defaultdict
from itertools import product
import re

from kh import R
from paseja import write
from stampcheck import Tests,replay
from za import sigla

A,DU,QE,JA='𐘇𐘬𐘿𐘱'
PASE='𐘂𐘈'
COMMON=tuple(chr(i) for i in range(0x10600,0x10649))
VALID=set(COMMON)
GAP=chr(0x1076B)
NUM={'integer','fraction_group'}
HT='Haghia Triada'


def doc(k):
    # Group physical faces even when the same word occurs on both.
    return re.sub(r'(?<=\d)[a-dv]$','',k)


def following(ts,i):
    """Signals to the first amount, allowing up to two intervening fields."""
    between=[]
    for j,t,y,c,n in ts[i+1:]:
        if c=='delimiter':
            continue
        if c in NUM:
            full=ts[j+1] if j+1<len(ts) else None
            tail=(full[1] if c=='integer' and full and
                  (full[3]=='fraction_group' or any(0x10740<=ord(a)<0x1076b for a in full[1]))
                  else '')
            return ('later' if between else 'direct',' '.join(between),t+tail,
                    int(y) if c=='integer' and y.isdecimal() and not tail else None)
        if c=='qualified_or_gap' or len(between)==2:
            return 'blocked',' '.join(between),'',None
        between.append(y)
    return 'end',' '.join(between),'',None


def corpus(out):
    words=defaultdict(list)
    names={}
    hits=[]
    twenties=[]
    for k,d in R.items():
        ts=d['tokens']
        for i,t,y,c,n in ts:
            if PASE in t:
                hits.append([k,i,t,y,c,*following(ts,i)])
            if d['site']==HT and c=='integer' and y=='20':
                a=[p[2] for p in ts[:i] if p[3]!='delimiter']
                b=[p[2] for p in ts[i+1:] if p[3]!='delimiter']
                twenties.append([k,i,d['genre'],' '.join(a[-2:]),b[0] if b else ''])
            if len(t)<2 or not set(t)<=VALID:
                continue
            names.setdefault(t,y)
            words[t].append((k,i,d['site'],d['genre'],d['hand_index'] or '',*following(ts,i)))
    write(out,'pase','face x signs label class next intervening amount whole',hits)
    write(out,'twenty','face x carrier previous_two following',twenties)
    assert [r[0] for r in hits]==['HT18','HT27b','HT93a','HTWc3001','HTWc3002']
    assert hits[0][-1]==20 and hits[1][-1]==4 and hits[2][-1]==20
    assert len(words)==524 and sum(map(len,words.values()))==766
    return names,words


def inventory(words):
    # Scan *every* attested one- or two-sign insertion at the edges, and
    # second-position insertion behind any initial (the ZA A vs A-DU case).
    # A 2-sign base is required after any shared initial.
    variants=defaultdict(list)
    for y in words:
        for n in (1,2):
            if len(y)<n+2:
                continue
            if y[n:] in words:
                variants['prefix',y[:n]].append((y[n:],y))
            if y[:-n] in words:
                variants['suffix',y[-n:]].append((y[:-n],y))
        if len(y)>=4:
            x=y[0]+y[2:]
            if x in words:
                variants['inner',y[:2]].append((x,y))
    return variants


def contrast(out,names,words,variants):
    all_links=[]
    focus=[]
    controls=[]
    detail=[]
    canonical={('suffix',JA),('prefix',A),('prefix',DU),('prefix',A+DU),
               ('suffix',QE),('inner',A+DU)}
    for (side,aff),links in sorted(variants.items()):
        local=sites=faces=plus=minus=same=hit=reverse=0
        for x,y in links:
            pairs=list(product(words[x],words[y]))
            if any(r[2]==s[2] for r,s in pairs):
                sites+=1
            if any(r[0]==s[0] for r,s in pairs):
                faces+=1
            left={r[5] for r in words[x] if r[2]==HT and r[3]=='Tablet'}&{'direct','later'}
            right={r[5] for r in words[y] if r[2]==HT and r[3]=='Tablet'}&{'direct','later'}
            if left and right:
                local+=1
                hit+=left=={'later'} and right=={'direct'}
                reverse+=left=={'direct'} and right=={'later'}
            all_links.append([side,aff,names[x],names[y],len(words[x]),len(words[y]),
                              '|'.join(sorted(left)),'|'.join(sorted(right))])
            for u,v in pairs:
                if (side,aff) in canonical:
                    focus.append([side,aff,names[x],names[y],u[0],u[1],v[0],v[1],
                                  int(u[2]==v[2]),int(doc(u[0])==doc(v[0])),
                                  u[5],u[8],v[5],v[8]])
                if (u[0]==v[0] and u[3]=='Tablet' and u[5]==v[5]=='direct'
                        and u[8] is not None and v[8] is not None):
                    plus+=u[8]<v[8]
                    minus+=u[8]>v[8]
                    same+=u[8]==v[8]
            if (side,aff) in canonical:
                for kind,w in [('base',x),('extended',y)]:
                    for row in words[w]:
                        detail.append([side,aff,names[x],names[y],kind,*row])
        controls.append([side,aff,len(links),sites,faces,local,hit,reverse,plus,minus,same])
    # Retain zero-hit controls without printing tens of thousands of null rows.
    null=[]
    for op,length in [('prefix',1),('prefix',2),('suffix',1),('suffix',2),('inner',2)]:
        count=sum(s==op and len(p)==length for s,p in variants)
        null.append([op,length,len(COMMON)**length,count,len(COMMON)**length-count])
    write(out,'opportunities','operation length tried observed none',null)
    write(out,'links','operation added base extended nbase nextended base_HT long_HT',all_links)
    write(out,'controls','operation added types same_site same_face HT_both predicted reversed grows falls equal',controls)
    write(out,'focus','operation added base extended face1 x1 face2 x2 same_site same_object short amount1 long amount2',focus)
    write(out,'tokens','operation added base extended kind face x site carrier hand position between amount whole',detail)
    assert {names[x] for x,y in variants['suffix',JA]}=={'PA-SE','A-SE','KU-PA','JA-SA','A-MA'}
    # Alternative cuts around KU-MI-NA, exact same tail with and without QE.
    joint=[]
    for longer in words:
        for p in (A,DU,A+DU):
            if not longer.startswith(p) or len(longer)<len(p)+2:
                continue
            base=longer[len(p):]
            if base+QE in words:
                joint.append([p,names[longer],names.get(base,''),names[base+QE],
                              ' '.join(r[0] for r in words[longer]),
                              ' '.join(r[0] for r in words[base+QE])])
    write(out,'qe','prefix long base_if_attested suffix_QE long_faces suffix_faces',joint)


def adjudicate(s):
    target=R['HT27b']['tokens']
    assert target[2][1]=='𐛾' and target[26][1]=='𐛽'
    assert [target[i][2] for i in (26,28,29,31,32)]==['VIN+WA','SA','4','RE','70']
    assert target[36][1].endswith('𐙉')
    assert target[39][2]=='4' and target[42][2]=='40'
    assert R['HT18']['tokens'][1][1]=='𐛱'
    assert R['HT115a']['tokens'][21][1]=='𐝂'*4
    assert R['HT110a']['tokens'][5][2]=='1'
    assert [R['HT116a']['tokens'][i][2] for i in (5,6,7)]==['KU-PA-JA','GRA','16']
    h=next(r for r in sigla() if r['document_face']=='HT 115a')
    assert 'A-SE-JA-A718' in [r['form'] for r in h['sequences']]
    obs={'HT18':'(= A 20)','HT27b':'(= B 4)','HT93a':'(= C 20)',
         'HT27b_wine_first':'(= G 0)'}
    s.check('quantity',obs)
    s.pair('heldout',obs,'(= A B)',False,True)
    s.pair('seed',obs,'(= A C)',True,False)
    s.pair('first_grain',obs,'(= G 1)',False,True)
    # 0 for a following field. 1 for a directly assigned quantity.
    role={'KU_PA':'(= A 1)','KU_PA_JA':'(= B 0)',
          'A_SE':'(= C 0)','A_SE_JA_uncertain':'(or (= G 1) (= G 0))'}
    s.check('roles',role)
    s.pair('strong_JA',role,'(and (= A 0) (= B 1) (= C 0) (= G 1))',False,True)
    s.pair('same_positions',role,'(and (= A B) (= C G))',False,True)
    s.pair('weak_A_SE',role,'(and (= C 0) (= G 1))')
    s.pair('reverse_KU_PA',role,'(and (= A 1) (= B 0))',True,False)


def run(out):
    s=Tests(out,'A B C G')
    names,words=corpus(out)
    contrast(out,names,words,inventory(words))
    adjudicate(s)
    s.save()


if __name__=='__main__':
    replay('paforms',run)
