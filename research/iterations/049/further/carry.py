"""Replay arithmetic from printed readings. Optionally screen both archived indexes.
Run python carry.py PATH_TO_Linear_A_Research_Current. See REPORT.md.
"""
import collections, hashlib, json, re, sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import product

def scenario(j,e,f,n=1,u=0,s=0):
    # n terminal J marks counted in total. u is extra unit near b.3 PA3.
    # s relocates one unit from b.3-4 to a.3, as displayed on Montecchi p.129.
    assert 0<f<e<j<1 and e+j<1
    d=2*j+e
    a=[1+j,3+j,2+s,j+e,e,j,1]
    b=[2,1-s+e+f,j,1+f]+[j]*n+[Q(u)]
    assert sum(a)==7+s+2*d
    assert sum(b)==4-s+u+d+2*f+(n-1)*j
    assert sum(a)+sum(b)==11+3*d+2*f+(n-1)*j+u
    old_a=sum(a)+1-j
    old_b=sum(b)-n*j
    if sum(a)+sum(b)==15 and n in (1,2):
        assert (4-u)/Q(4) < d < (4-u)/Q(3)
        assert (10-sum(a)).denominator!=1
    return dict(J=j,E=e,F=f,n_end_counted=n,u_extra=u,s_shift=s,d=d,A=a,B=b,
                A_sum=sum(a),B_sum=sum(b),sum=sum(a)+sum(b),crossing=10-sum(a),
                earlier_if_4_and_no_final_Js=[old_a,old_b],
                row_floor_total=sum(map(int,a+b)),
                block_floor_total=int(sum(a))+int(sum(b)),
                pooled_floor_total=int(sum(a+b)))

def geometric():
    """Require a common but unspecified rational ratio on HT Zd 156.
    1, 1+J, 2+E, 3+E+F. Marginalize the two HT 8 scopes.
    """
    # Hide every HT 8 integer, including both potential headings. Only the
    # fractional sum is integral. The leading coefficient is always 2.
    j=Q(1,2)
    e=(1+j)**2-2
    f=(1+j)**3-3-e
    blind=[]
    for n in (0,1,2):
        tails=[j,j,j+e,e,j,e+f,j,f]+[j]*n
        m=sum(tails)
        assert m==2*j**3+7*j**2+(13+n)*j-5
        blind.append(dict(n=n,J=j,E=e,F=f,tails=tails,tail_sum=m,whole=m.denominator==1))
    assert [(r['n'],r['tail_sum']) for r in blind if r['whole']]==[(1,4)]
    branches=[]
    for n,u in product(range(3),range(2)):
        c=n-1
        # Rational root theorem. Reduced denominator divides leading 2.
        # Numerator is positive and smaller than denominator, so at most 1.
        roots=[]
        for den in (1,2):
            for num in range(1,den):
                j=Q(num,den)
                e=(1+j)**2-2
                f=(1+j)**3-3-e
                a=scenario(j,e,f,n,u)
                error=2*j**3+7*j**2+(14+c)*j+u-9
                assert a['sum']-15==error
                if not error:
                    roots.append(a)
        branches.append(dict(n=n,u=u,polynomial=[2,7,14+c,u-9],proper_rational_roots=roots))
    assert [(b['n'],b['u']) for b in branches if b['proper_rational_roots']]==[(1,0)]
    # Two pairs, a common multiplier, but no step joining the unlike labels.
    pairs=[]
    for n in (0,1,2):
        j=Q(1,2)
        e=Q(3-n,8)
        f=e/2
        r=scenario(j,e,f,n)
        assert r['sum']==15 and (2+e)*(1+j)==3+e+f
        assert ((1+j)**2==2+e)==(n==1)
        tail=e+f
        d=2*j+e
        assert 1<d==(2+2*tail+e*e)/(2+e)<2
        assert d-1==(2*tail-e+e*e)/(2+e)
        assert 2-d==(2-2*tail+2*e-e*e)/(2+e)
        pairs.append(dict(n=n,labels=[1,1+j,2+e,3+e+f],E=e,F=f,HT8_sum=r['sum'],
                          HT9_uncancelled_tails=d,middle_difference=2+e-(1+j)**2))
    # Exact progression, but a close rather than exact agreement on HT 8.
    j=Q(12,25)
    e=(1+j)**2-2
    f=(1+j)**3-3-e
    near=scenario(j,e,f,2)
    assert 0 < near['sum']-15 < Q(1,25)
    return dict(hidden_integers=blind,global_ratio=branches, within_pair_only=pairs, near_miss=near)

def algebra():
    j,e,f=Q(1,2),Q(1,4),Q(1,8)
    cases=[scenario(j,e,f,n=n,u=u,s=s) for n,u,s in product((0,1,2),(0,1),(0,1))]
    matched=[]
    # Witnesses for the whole range of qualification branches.
    for ji,ei,fi,n,u in [(j,e,f,1,0),(j,Q(1,8),Q(1,16),2,0),
                         (Q(3,8),Q(1,6),f,1,1),(Q(1,3),Q(1,6),Q(1,12),2,1),
                         (Q(3,5),Q(3,10),Q(1,20),0,0)]:
        r=scenario(ji,ei,fi,n=n,u=u)
        assert r['sum']==15
        matched.append(r)
    assert matched[-1]['crossing']==0
    # Closing both blocks independently before an exchange of 1-J for nJ.
    # Solve each linear equation in order, no fixed domains or rounding.
    revisions=[]
    for n,u,s in product((1,2),(0,1),(0,1)):
        ji=Q(1,n+1)
        ei=(2-s-3*ji)/2
        fi=(1+s-u-ji-ei)/2
        valid=0<fi<ei<ji and ei+ji<1
        if valid:
            r=scenario(ji,ei,fi,n=n,u=u,s=s)
            assert r['earlier_if_4_and_no_final_Js']==[10,5] and r['sum']==15
        revisions.append(dict(n=n,u=u,s=s,J=ji,E=ei,F=fi,proper_ordered=valid))
    assert [r for r in revisions if r['proper_ordered']]==[
        dict(n=1,u=0,s=0,J=j,E=e,F=f,proper_ordered=True)]
    a9=[5+j+e,10,4,2,2+j,2+j,4+e]
    early=30+j+e
    assert sum(a9)==31 and sum(a9)-e==early and j+2*e==1
    a13=[dict(first=q,extra=extra,other=k,full=(q+56+27+k+19+5+2*j+extra),
              omit_one_J_match=(q+56+27+k+19+5+j+extra==130+j))
         for q,k,extra in product([5,6],[17,18],[0,e])]
    return dict(HT8_conventional=cases, HT8_rebalances=matched,HT8_revision_solutions=revisions,
                HT9=dict(entries=a9,computed=sum(a9),without_last_E=early,written=early+1),
                HT13=a13)

def screen(path,sha):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==sha
    records=json.loads(raw)
    docs=collections.defaultdict(list)
    categories=collections.Counter()
    for k,r in records.items():
        if r['support'].lower()=='stone vessel' or k.startswith(('KNZg57','KNZg58','KH105','HT123','HT93','HT104','HT116')):
            continue
        t=r['transliteratedWords']
        f=sum(bool(re.search('[𐝀-𐝕]',w)) for w in r['words'])
        integer=sum(bool(re.fullmatch('[0-9]+',x)) for x in t)
        # Fraction runs by glyph-bearing token, not values normalized in the index.
        cats=('HT' if k.startswith('HT') else 'other')+('_tablet' if r['support']=='Tablet' else '_other')
        categories[cats]+=1
        name=re.sub('[abcde]$','',k)
        docs[name].append(dict(face=k,frac=f,ints=integer,cat=cats,
                        ku=sum(x in ('KU-RO','PO-TO-KU-RO') for x in t),
                        ki=t.count('KI-RO'),short=t.count('KI'),
                        a308=t.count('*308'),pa=sum('PA₃' in x.split('-') for x in t)))
    hits=collections.defaultdict(list)
    for name,rows in docs.items():
        def n(field):
            return sum(x[field] for x in rows)
        c=rows[0]['cat']
        if n('frac') and (n('ki') or n('short')):hits['any_fraction_and_KI_or_KIRO'].append(name)
        if n('frac') and n('ku'): hits['any_fraction_and_total'].append(name)
        if n('frac')>=2 and n('ku') and (n('ki') or n('short')):hits['possible_joint'].append(name)
        if n('frac')>=2 and n('a308'):hits['multi_fraction_explicit_308'].append(name)
        if n('frac')>=2 and n('pa'):hits['multi_fraction_PA3_including_bound'].append(name)
        if n('frac') and c.endswith('_other'):hits['non_tablet_fraction'].append([name,n('frac'),n('ints')])
        if n('frac')>=2 and n('ints')>=2: hits['multi_fraction_and_multi_integer_'+c].append(name)
    hits.setdefault('possible_joint',[])
    return dict(sha256=sha,n_faces=sum(categories.values()),groups=len(docs),counts=categories,
                hits=hits,records={n:v for n,v in docs.items() if any(r['frac'] for r in v)})
if __name__=='__main__':
    out=algebra()
    out['HT_Zd_156']=geometric()
    if len(sys.argv)>1:
        p=Path(sys.argv[1])
        out['raw']=screen(p/'corpus/discovery_snapshot.json','9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b')
        out['working']=screen(p/'iterations/047/analysis/overlays/working_discovery_snapshot.json',
                              '85c4486ee9410617504c2c1411cdc6bddd8c2e676ce491b82fe2f84453762ed0')
    print(json.dumps(out,default=str,indent=2,ensure_ascii=False))
