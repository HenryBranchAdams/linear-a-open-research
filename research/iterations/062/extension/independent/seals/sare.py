"""Does the SA/RE allocation syntax outside HT 27 preserve order and size?"""
from collections import Counter,defaultdict
from kh import R
from paforms import COMMON,NUM,HT,GAP,following,doc
from paseja import write
from stampcheck import Tests,replay

SA,RE='𐘞𐘙'


def evidence(out):
    selected=[]
    graph=[]
    controls=defaultdict(list)
    grouped=defaultdict(list)
    other=Counter()
    for k,d in R.items():
        ts=d['tokens']
        for i,t,y,c,n in ts:
            if d['genre']!='Tablet':
                if t in (SA,RE):
                    other[d['genre'],y]+=1
                continue
            exact=t in COMMON
            if exact:
                how,between,amt,whole=following(ts,i)
                controls[t].append((k,i,y,how,whole))
                if how=='direct' and whole is not None:
                    grouped[k].append((i,t,whole))
            if not ({SA,RE}&set(t)):
                continue
            if t not in (SA,RE) and t.strip(GAP) not in (SA,RE):
                graph.append([k,i,y,'SA' if SA in t else '','RE' if RE in t else ''])
                continue
            how,between,amt,whole=following(ts,i)
            prev=' '.join(x[2] for x in ts[:i] if x[3]!='delimiter')
            strict=exact and how=='direct' and whole is not None
            prediction='none'
            if strict:
                prediction='pass' if (1<=whole<=7 if t==SA else whole>=10) else 'fail'
            note={'ARKH4a':'dotted RE, III p.13','HT41a':'*304 before number',
                  'GO2v':'broken numeral','HT27a':'damaged numeral',
                  'HT27b':'b.1 and final field qualified'}.get(k,'')
            selected.append([k,i,d['site'],d['hand_index'] or '',y,
                             'exact' if exact else 'edge',prev[-28:],how,between,
                             amt,whole,prediction,note])
    write(out,'standalone','face x site hand sign reader before order intervening amount integer forecast note',selected)
    write(out,'inside','face x group has_SA has_RE',graph)
    write(out,'outside','carrier sign count',[[a,b,n] for (a,b),n in sorted(other.items())])
    profiles=[]
    for t in COMMON:
        words=controls[t]
        ht=[w for w in words if doc(w[0])!='HT27']
        vals=[n for _k,_i,_y,how,n in ht if how=='direct' and n is not None]
        profiles.append([t,words[0][2] if words else '',len(words),len(ht),len(vals),
                         sum(1<=n<=7 for n in vals),sum(8<=n<=9 for n in vals),
                         sum(n>=10 for n in vals)])
    write(out,'singles','sign label hits other_hits whole low middle high',profiles)
    # All ordered adjacent complete one-sign/whole-amount pairs on a
    # single face. Allow only delimiters between amount and second sign.
    pairs=[]
    for k,items in grouped.items():
        ts=R[k]['tokens']
        for (i,t,n),(j,v,m) in zip(items,items[1:]):
            if t==v:
                continue
            gap=[z[3] for z in ts[i+1:j] if z[3]!='delimiter']
            if gap==['integer']:
                pairs.append([k,i,j,ts[i][2],ts[j][2],n,m,int(1<=n<=7 and m>=10)])
    write(out,'pairs','face first second left right n m scale',pairs)
    assert {k for k,i,j,l,r,n,m,v in pairs if {l,r}=={'SA','RE'}}=={'HT27b'}
    assert [(r[0],r[4],r[10]) for r in selected if r[11]!='none'
            and doc(r[0])!='HT27']==[('ARKH4a','RE',5)]
    assert not any(r[0]!='HT27b' and r[4]=='SA' and r[5]=='exact' for r in selected)
    assert [R['HT27b']['tokens'][i][2] for i in (11,12,14,15,28,29,31,32,38,39,41,42)]==[
        'SA','1','RE','14','SA','4','RE','70','SA','4','RE','40']


def run(out):
    s=Tests(out,'X Y Z K J')
    evidence(out)
    base={'WA_SA':'(= X 4)','WA_RE':'(= Y 70)','second_RE':'(= Z 40)'}
    s.check('PA',base)
    s.pair('RE_same_SA',base,'(= Y Z)',False,True)
    # Constants are the local SA amounts 1,4,4. Fix only visible pairs.
    marks={'first_grain':'(= K 14)','WA':'(= (* 4 K) 70)','last_grain':'(= (* 4 K) 40)'}
    for key in marks:
        s.check(key,{key:marks[key]})
        s.check('without_'+key,{k:v for k,v in marks.items() if k!=key},False)
    s.check('global_rate',marks,False)
    disputed={'prior_grain':'(= K 14)','RE_broken':'(and (>= Z 10) (<= Z 90))'}
    s.check('reopen',disputed)
    s.pair('needed_RE',disputed,'(= Z (* 4 K))')
    s.pair('needed_RE_56',disputed|{'link':'(= Z (* 4 K))'},'(= Z 56)',True,False)
    tens='(or '+' '.join(f'(= Z {i})' for i in range(10,100,10))+')'
    s.pair('only_tens',disputed|{'tens':tens},'(= Z (* 4 K))',False,True)
    s.check('ARKH',{'five':'(= Y 5)'})
    s.pair('ARKH_large',{'five':'(= Y 5)'},'(>= Y 10)',False,True)
    s.pair('ARKH_uncertain',{'five':'(= Y 5)','RE_or_other':'(or (= J 0) (= J 1))'},
           '(=> (= J 1) (>= Y 10))')
    s.save()


if __name__=='__main__':
    replay('sare',run)
