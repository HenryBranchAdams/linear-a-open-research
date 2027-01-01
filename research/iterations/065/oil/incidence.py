"""C065. Repetition, uninterrupted agricultural runs and quantity controls.

Labels, signs and amounts are literal C049 index observations. A marked gap
interrupts the strict run. Agrarian products are a declared search vocabulary,
not a universal claim about the referent of a sign in every position.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product, combinations
from pathlib import Path
import json
import runpy

HERE=Path(__file__).resolve().parent
R=runpy.run_path(str(HERE.parents[1]/'049/reader/read.py'))
D={k:v for k,v in R['d'].items() if k.startswith('HT') and v['support']=='Tablet'}
VOCAB={'NI','VIN','*304','OLIV','*OLIV+TU','*23M','*308','CYP'}
OILS={w for v in D.values() for w in v['transliteratedWords']
      if w=='OLE' or w.startswith('OLE+')}
GRAIN={w for v in D.values() for w in v['transliteratedWords']
       if w=='GRA' or w.startswith('GRA+')}
VOCAB |= OILS | GRAIN
SELECTED=['HT14','HT21','HT28a','HT28b']
Q={'𐝆':'J','𐝉':'L','𐝕':'JE','𐝃':'E','𐝀':'A','𐝎':'X'}
GAP='𐝫'


def tokens(k):
    d=D[k]
    return [(i,w,t) for i,(w,t) in enumerate(zip(d['words'],d['transliteratedWords'],strict=True))
            if not R['sep'](w)]


def scan(k,damaged=False):
    ts=tokens(k)
    blocks=[]
    current=[]
    def close():
        if current:
            blocks.append(current.copy())
            current.clear()
    i=0
    while i<len(ts):
        start,w,label=ts[i]
        i+=1
        if label not in VOCAB:
            close()
            continue
        whole=None
        tail=''
        raw=w
        if i<len(ts) and R['whole'](ts[i][1].replace(GAP,'')):
            raw+=ts[i][1]
            whole=R['num'](ts[i][1].replace(GAP,''))
            i+=1
        while i<len(ts) and R['frac'](ts[i][1]):
            raw+=ts[i][1]
            tail+=ts[i][1].replace(GAP,'')
            i+=1
        if (whole is None and not tail) or (GAP in raw and not damaged):
            close()
            continue
        # Distinguish A617 from A618 despite a common index alias.
        if label=='OLE+KI' and '𐜒' in w:
            label='OLE+A617'
        current.append((start,label,whole or 0,Q.get(tail,tail),GAP in raw))
    close()
    return blocks


def spell(row,broad):
    _,t,*_=row
    if broad and t in GRAIN: return 'G'
    if broad and t.startswith('OLE'): return 'O'
    return t


def lcs(a,b):
    dp=[0]*(len(b)+1)
    for x in a:
        prev=dp
        dp=[0]
        for j,y in enumerate(b):
            dp.append(max(dp[-1],prev[j+1],prev[j]+int(x==y)))
    return dp[-1]


def rank(blocks,broad):
    def forms(b):
        return [spell(r,broad) for r in b]
    def rank_pair(a,b):
        x=Counter(forms(a))
        y=Counter(forms(b))
        overlap=len(x & y)
        return (overlap,lcs(forms(a),forms(b)))
    out={}
    for f in SELECTED:
        for a in blocks[f]:
            if len(a)<2:continue
            ranks=defaultdict(list)
            for k,rows in blocks.items():
                for b in rows:
                    if k==f and b==a:continue
                    s=rank_pair(a,b)
                    if s[0]>=2:ranks[s].append([k,b[0][0]])
            out[f+'@'+str(a[0][0])]=[
                [p,q,sorted(ranks[p,q])] for p,q in sorted(ranks,reverse=True)]
    return out


def candidates(blocks):
    out=[]
    for k,runs in blocks.items():
        for b in runs:
            grain=[j for j,row in enumerate(b) if row[1] in GRAIN]
            oil=[j for j,row in enumerate(b) if row[1].startswith('OLE')]
            other=[j for j,row in enumerate(b) if row[1]=='*304']
            if not ((grain and (oil or other)) or (oil and other)):
                continue
            x={'k':k,'rows':b,'grain':grain,'oil':oil,'a304':other}
            # No free selection by quantity. Report every apparent subset as
            # a control. Never impute a lost number or a fractional value.
            checks=[]
            allwhole=all(not r[3] and not r[4] for r in b)
            x['observed_whole_run']=allwhole
            if allwhole:
                groups=[('all',oil),('marked',[j for j in oil if b[j][1]!='OLE'])]
                for n in (1,2):
                    groups.extend(('subset',list(js)) for js in combinations(oil,n))
                for tag,js in groups:
                    if not js:continue
                    total=sum(b[j][2] for j in js)
                    signs=[b[j][1] for j in js]
                    exact=sorted(signs)==['OLE+DI','OLE+MI']
                    checks.append(dict(set=tag,positions=js,exact=exact,
                         residual5=[b[j][2]-5*total for j in grain],
                         residual15=[total+b[j][2]-15 for j in other]))
                x['residual75']=[b[j][2]+5*b[h][2]-75 for j in grain for h in other]
            x['oil_checks']=checks
            out.append(x)
    return out


def labels():
    wanted={w:t for k in SELECTED for _,w,t in tokens(k)
            if len(w)>1 and R['sign'](w)}
    hit={v:[] for v in wanted.values()}
    for k in D:
        for i,w,t in tokens(k):
            if w.replace(GAP,'') in wanted:
                hit[wanted[w.replace(GAP,'')]].append([k,i,GAP in w])
    return hit


def ratios(blocks):
    events=defaultdict(list)
    for k,runs in blocks.items():
        for b in runs:
            intact=[r for r in b if not r[3] and not r[4]]
            for a,v in combinations(intact,2):
                if a[1]==v[1]:continue
                r=F(a[2],v[2])
                if r.denominator==1 or r.numerator==1:
                    events[f'{a[1]}/{v[1]}={r}'].append([k,a[0],v[0]])
    return dict(events)


def whole_face(blocks):
    out={}
    for f in SELECTED:
        a=[r for b in blocks[f] for r in b]
        comparable={}
        for k,rows in blocks.items():
            if k==f:continue
            b=[r for sub in rows for r in sub]
            if not b:continue
            for broad in (False,True):
                key='pooled_types' if broad else 'strict'
                sa,sb=([spell(r,broad) for r in seq] for seq in (a,b))
                n=len(set(sa)&set(sb))
                if n>=2:
                    comparable.setdefault(key,[]).append([n,lcs(sa,sb),k])
        out[f]={k:sorted(vals,reverse=True) for k,vals in comparable.items()}
    return out


def ht14():
    # Column switches preserve every product total. A free relabeling
    # preserves the entire multiset in each row.
    r,s=((30,3,3,9,13),(45,5,4,6,14))
    def eq(v):
        g,m,d,x,z=v
        t=m+d
        return {'ratio':g==5*t,'complement':t+x==15,
                'both':g==5*t and t+x==15,'reciprocal':g*x==270,
                'both_evensplit':g==5*t and t+x==15 and 0<=m-d<=1,
                'consequence':g+5*x==75,'mi_only':g==10*m,
                'di_only':g==10*d}
    def counts(pairs):
        c=Counter()
        for a,b in pairs:
            c['n']+=1
            for name,ok in eq(a).items():
                c[name]+=int(ok and eq(b)[name])
            c['same_change']+=int(len(set(y-x for x,y in zip(a,b)))==1)
            c['proportional']+=int(len({F(y,x) for x,y in zip(a,b)})==1)
            c['one_way']+=int(all(x<=y for x,y in zip(a,b)) or all(x>=y for x,y in zip(a,b)))
            # Any positive integer common factor g / sum of any two
            # positions in both, and any constant with one other position.
            discoveries=[]
            for j in range(5):
                for u,v in combinations([i for i in range(5) if i!=j],2):
                    aa,bb=a[u]+a[v],b[u]+b[v]
                    if a[j]*bb!=b[j]*aa or a[j]%aa:continue
                    discoveries.append((j,u,v,any(aa+a[h]==bb+b[h] for h in range(5)
                                                   if h not in (u,v,j))))
            c['any_ratio']+=int(bool(discoveries))
            c['any_both']+=int(any(t[3] for t in discoveries))
        return c
    def split():
        for pattern in product([0,1],repeat=5):
            yield tuple((r,s)[bit][i] for i,bit in enumerate(pattern)),tuple(
                 (s,r)[bit][i] for i,bit in enumerate(pattern))
    return dict(first=eq(r),second=eq(s),old47=eq((47,)+s[1:]),
                column_swap=counts(split()),
                labels_second=counts((r,x) for x in sorted(set(permutations(s)))),
                labels_free=counts(product(sorted(set(permutations(r))),sorted(set(permutations(s))))))


def run():
    strict={k:scan(k) for k in D}
    loose={k:scan(k,True) for k in D}
    selected=candidates(strict)
    assert [r[2] for r in strict['HT14'][1]]==[45,5,4,6,14]
    assert sum({'OLE+DI','OLE+MI'}<={row[1] for row in b}
               for lists in loose.values() for b in lists)==2
    assert [r[2] for r in strict['HT28b'][0]]==[20,5,2,4]
    return dict(ht_tablets=len(D),any_numeric=sum(any(R['whole'](w) or R['frac'](w)
             for _,w,_ in tokens(k)) for k in D),with_blocks=sum(map(bool,strict.values())),
           strict_runs=sum(map(len,strict.values())),labels=labels(),
           strict_rank=rank(strict,False),broad_rank=rank(strict,True),
           whole_face=whole_face(strict),strict=selected,
           damaged_controls=[v for v in candidates(loose) if any(r[4] for r in v['rows'])],
           integer_ratios=ratios(strict),permutations=ht14())


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,indent=1))
