"""A wine label between sites. Recompute graphic controls and rival row splits."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kh import R
from paforms import NUM,VALID,GAP,following,doc
from paseja import write
from stampcheck import Tests,replay

DINAU='𐘆𐘅𐘉'
KADI='𐘾𐘆'
KURO='𐙂𐘁'
VIN='𐙍'
BAR='𐄁'


def scan(out):
    possible=[]
    words=defaultdict(list)
    structured=[]
    headers=[]
    for k,d in R.items():
        ts=[[i,t,y or '?',c,n] for i,t,y,c,n in d['tokens']]
        first=next((j for j,x in enumerate(ts) if x[3] in NUM),len(ts))
        closes=next((j for j,x in enumerate(ts) if x[1]==KURO),len(ts))
        head=any(x[1]==VIN for x in ts[:first])
        if head and closes<len(ts) and d['genre']=='Tablet':
            headers.append(k)
        for i,t,y,c,_ in ts:
            if t==VIN and i+1<len(ts) and ts[i+1][3] in NUM:
                # Keep the predecessor even when it fails the form rule.
                j=i-1
                bar=j>=0 and ts[j][1]==BAR
                if bar:
                    j-=1
                pred=ts[j] if j>=0 and ts[j][3]!='delimiter' else None
                usable=bool(pred and len(pred[1])>=2 and set(pred[1])<=VALID)
                structured.append([k,i,pred[2] if pred else '',int(bar),int(usable),
                                   ts[i+1][2],int(GAP in ts[i+1][1])])
            if not t or c in NUM or c=='delimiter':
                continue
            how,between,amt,whole=following(ts,i)
            if len(t)>=2 and set(t)<=VALID:
                words[t].append((k,i,y,how,between,amt,whole,int(head and i<closes),
                                 int(head and i<closes<len(ts))))
            same=len(t)==3 and sum(x==y for x,y in zip(t,DINAU))>=2
            damaged=GAP in t and ((DINAU[:2] in t or DINAU[1:] in t) or
                                 (DINAU[0] in t and DINAU[2] in t))
            edge=len(t)==3 and (DINAU[:2] in t or DINAU[1:] in t)
            if t in {DINAU,KADI} or DINAU in t or same or damaged or edge or 'DI-NA-U' in (y or ''):
                status=('exact' if t in {DINAU,KADI} else
                        'extended' if DINAU in t else 'damaged' if GAP in t else 'other')
                possible.append([k,d['hand_index'],i,t,y,status,how,between,amt,whole])
    assert [r[0] for r in words[DINAU]]==['HT9a','HT9b','HT16','HT25a','KNZb<27>']
    assert [r[0] for r in words[KADI]]==['ZA4a','ZA15b']
    write(out,'neighbours','face hand position token label status path intermediate raw_amount whole',possible)
    write(out,'wine','face VIN_index before divider clean_group raw_next damaged_next',structured)
    rows=[]
    for t,contexts in sorted(words.items()):
        if len(t)!=3:
            continue
        tablet=[v for v in contexts if R[v[0]]['genre']=='Tablet' and v[3]=='direct']
        if not tablet:
            continue
        vessels=[v for v in contexts if R[v[0]]['genre'].lower()=='clay vessel']
        faces=lambda parts:' '.join(v[0] for v in parts)
        rows.append([t,contexts[0][2],len({doc(v[0]) for v in tablet}),faces(tablet),
                     faces([v for v in tablet if v[-2]]),faces([v for v in tablet if v[-1]]),
                     faces(vessels),faces([v for v in vessels if v[4]=='VIN'])])
    write(out,'controls','token label direct_objects direct_faces prior_VIN prior_VIN_KURO vessels vessel_VIN',rows)
    write(out,'headings','face labels_before_close',[[k,' '.join(
        str(v[2]) for rows in words.values() for v in rows
        if v[0]==k and v[3]=='direct' and v[-1])] for k in headers])
    assert len(rows)==103 and [v[0] for v in rows if v[6]]==[DINAU]


def dinau(s,out):
    ts=R['HT9b']['tokens']
    values=[(ts[i][2],int(ts[i+1][2])) for i in (10,13,16,19,22,25,28)]
    assert sum(v for _,v in values)==int(ts[32][2])==24
    assert values[-1]==('DI-NA-U',4)
    assert R['HT9a']['tokens'][16][2]=='4'
    assert R['HT25a']['tokens'][13][2]=='1'
    assert R['HT16']['tokens'][4][1]=='𐝄'
    direct={'a':'(= A 4)','b':'(= B 4)','c':'(= C 1)','f':'(and (> F 0) (< F 1))'}
    s.check('rows',direct)
    s.pair('uniform_repetition',direct,'(and (= A B) (= B C) (= C F))',False,True)
    s.pair('copy',direct,'(= A B)',True,False)
    s.pair('reverse_necessity',{'others':'(= A 20)','total':'(= (+ A B) 24)'},
           '(= B 4)',True,False)
    s.pair('reverse_loss',{'others':'(= A 20)','total':'(= (+ A B C) 24)','loss':'(>= C 0)'},
           '(= B 4)')
    for raw in (17,117):
        obs=direct|{'jar':f'(= Z {raw})'}
        s.pair(f'same_unit_{raw}',obs,'(<= Z (+ A B C F))',False,True)
        s.pair(f'conversion_{raw}',obs|{'positive':'(> T 0)'},'(= Z (* 4 T))')
    # Orientation applies to the role of the label, not to the travel of HM 5194.
    history=direct|{'stock':'(= X 200)','goods':'(= Z 117)',
                    'role':'(or (= T 0) (= T 1))',
                    'balance':'(= Y (ite (= T 1) (+ X Z) (- X Z)))',
                    'valid':'(>= Y 0)'}
    s.check('orientation',history)
    s.pair('party_role',history,'(= T 1)')
    s.pair('sealed_stock',history|{'independent':'(> Y X)'},'(= T 1)',True,False)


def comparison(s,out):
    # Both other three-sign labels under a plain VIN heading with KU-RO.
    # HT13's KU-ZU-NI upper unit is qualified in GORILA I 27.
    controls=[]
    for k,x,y in [('HT13',20,17),('HT85a',16,19)]:
        d=R[k]
        ts=d['tokens']
        assert ts[x][2]=='DA-SI-*118' and ts[y][2]=='KU-ZU-NI'
        controls.append([k,d['hand_index'],ts[1 if k=='HT13' else 4][1],
                         x,int(ts[x+1][2]),y,int(ts[y+1][2])])
    assert [(r[4],r[6]) for r in controls]==[(19,18),(24,5)]
    write(out,'comparators','face hand heading DA_i DA_amount KU_i KU_amount',controls)
    # No constant conversion links both rows, even without deciding 17/18.
    obs={'da_si':'(= (* 24 T) 19)','ku_zu_ni':'(= C (* 5 T))'}
    s.check('other_labels',obs)
    s.pair('other_double_digit',obs,'(>= C 10)',False,True)
    s.pair('other_tally',obs,'(= C (/ 95 24))',True,False)
    s.pair('different_units',{'da_si':'(= (* 24 T) 19)','ku_zu_ni':'(= C (* 5 F))'},
           '(>= C 10)')


def zakros(s,out):
    a,b=R['ZA15a']['tokens'],R['ZA15b']['tokens']
    ordered=[(a[i][2],int(a[i+1][2])) for i in (3,6,11,14,17,21,24,27)]
    ordered.append((b[0][2],int(b[3][2])))
    q=[n for _,n in ordered]
    assert q==[57,10,3,6,2,5,4,5,3] and a[19][1]=='𐝆'
    assert b[0][1]==KADI and b[2][1]==VIN and b[7][1]==KURO
    assert (b[10][2],b[12][2],b[13][2])==('78','VIN+RA','17')
    write(out,'order','row raw_group whole',[[j,name,v] for j,(name,v) in enumerate(ordered)])
    valid=[]
    for bits in product((0,1),repeat=9):
        second=sum(v*f for v,f in zip(q,bits))
        if second!=17:
            continue
        transitions=sum(f!=g for f,g in zip(bits,bits[1:]))
        valid.append([bits,transitions,int(bits[0]==0),int(bits[8]==0),
                      int(bits[:2]==(0,0) and bits[2:8]==(1,)*6 and bits[8]==0)])
    assert len(valid)==12
    write(out,'solutions','mask switches first_plain last_plain ME_block',[
        [''.join('PR'[f] for f in bits),*r] for bits,*r in valid])
    def spec(bits):
        return '(and '+' '.join(f'(= U{i} {n})' for i,n in enumerate(bits))+')'
    variables={f'category_{i}':f'(or (= U{i} 0) (= U{i} 1))' for i in range(9)}
    score='(+ '+' '.join(f'(* {n} U{i})' for i,n in enumerate(q))+')'
    totals={'sum':f'(= {score} 17)','plain':f'(= (- 95 {score}) 78)'}
    base=variables|totals
    s.check('zakros',base)
    for i,(bits,*_) in enumerate(valid):
        s.check(f'candidate_{i:02d}',base|{'mask':spec(bits)})
    alternatives='(or '+' '.join(spec(z[0]) for z in valid)+')'
    s.pair('all_candidates',base,alternatives,True,False)
    switches='(+ '+' '.join(f'(ite (= U{i} U{i+1}) 0 1)' for i in range(8))+')'
    for k,n in [('all',8),('one',1),('two',2)]:
        subset=[x for x in valid if x[1]<=n]
        obs=base|{'order':f'(<= {switches} {n})'}
        s.check('restricted_'+k,obs)
        s.pair(k+'_KADI',obs,'(= U8 0)',any(r[3] for r in subset),any(not r[3] for r in subset))
        if len(subset)==1:
            s.pair(k+'_unique',obs,spec(subset[0][0]),True,False)
        plain=[r for r in subset if r[3]]
        if len(plain)==1:
            s.pair(k+'_plain_unique',obs|{'KA_DI':'(= U8 0)'},spec(plain[0][0]),True,False)
    s.pair('ME_scope',base,spec((0,0,1,1,1,1,1,1,0)),False,True)
    s.pair('starts_at_ME',base,'(and (= U0 0) (= U1 0) (= U2 1) (= U8 0))')
    exact={'rows':'(= A 95)','closing':'(= B (+ 78 17))','tail':'(and (> J 0) (< J 1))'}
    s.check('fraction',exact)
    s.pair('exact',exact,'(= (+ A J) B)',False,True)
    s.pair('whole',exact,'(and (<= B (+ A J)) (< (+ A J) (+ B 1)))',True,False)
    s.pair('excluded_last',exact,'(>= (- (+ A J) 3) B)',False,True)
    # KA-DI's amount withheld in this arithmetic reconstruction, exposed historically.
    subtotal=sum(q[:-1])
    assert subtotal==92
    masked={'posted':'(= A 92)','closing':'(= B (+ 78 17))','exhaustive':'(= (+ A C) B)'}
    s.pair('needed',masked,'(= C 3)',True,False)
    s.pair('allow_extra',{'posted':'(= A 92)','closing':'(= B (+ 78 17))',
                          'allow':'(and (>= F 0) (>= C 0) (= (+ A C F) B))'},'(= C 3)')
    z4=R['ZA4a']['tokens']
    observed=[int(y) for i,t,y,c,n in z4 if y.isdecimal()]
    assert observed==[5,3,4,1,18,4,13,5,50,3] and sum(observed)==106
    assert sum(int(y) for _,_,y,c,_ in z4 if c=='integer')==97
    s.pair('damaged_reopened',{'undamaged':'(= A 97)','uncertain':'(>= C 0)'},'(= (+ A C) 104)')
    base={'observed':'(= A 106)','missing':'(>= C 0)','back':'(>= B 104)'}
    s.pair('broken',base,'(= (+ A C) B)')
    s.pair('minimum',base|{'exhaustive':'(= (+ A C) B)'},'(>= B 106)',True,False)
    s.pair('exact_104',base|{'end':'(= B 104)'},'(= (+ A C) B)',False,True)


def run(out):
    s=Tests(out,'A B C F J T X Y Z '+' '.join(f'U{i}' for i in range(9)))
    scan(out)
    dinau(s,out)
    comparison(s,out)
    zakros(s,out)
    s.save()


if __name__=='__main__':
    replay('containers/dinau',run)
