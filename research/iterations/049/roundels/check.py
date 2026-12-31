"""Arithmetic, physical and co-find checks. Python 3 standard library.
Dimensions and counts manually transcribed from Perna HT, pp.113–128,140.
Labels from conventional corpus discovery_snapshot.json. See TEST.md.
"""
import json, hashlib, itertools, sys
from fractions import Fraction as F
from pathlib import Path
D = Path(__file__).resolve().parent
# HT Wc suffix, two dimensions and thickness in hundredths cm, stamp count,
# digital obverse label. 6 and 12 may lack a stamp. 6 first dimension bracketed.
rows = [
(1,200,220,80,3,'PA-SE-JA'),(2,190,180,100,3,'PA-SE-JA'),
(3,230,240,90,3,'KA-RE-RO'),(4,270,220,90,5,'TA-NI-KA'),
(5,230,220,90,2,'TA-NI-KA'),(6,260,260,90,2,'WA-O-MI'),
(7,230,230,70,4,'WA-DI-NI'),(8,300,320,90,3,'WA-DI-NI'),
(9,250,250,90,4,'*333-DI-SU-KA'),(10,250,250,110,4,'*333-DI-NA-SU-KA'),
(11,220,240,110,2,'ZU-DI-RA'),(12,240,270,70,2,'ZU-DI-RA'),
(23,200,180,89,1,None)]
N={i:n for i,a,b,h,n,k in rows}
L={i:k for i,a,b,h,n,k in rows}
A={i:{'face':a*b,'box':a*b*h,'thickness':h} for i,a,b,h,n,k in rows}
def concordance(ids,n):
    result={}
    for key in A[1]:
        vals=[(n[i]-n[j])*(A[i][key]-A[j][key]) for i,j in itertools.combinations(ids,2) if n[i]!=n[j]]
        result[key]=dict(agree=sum(x>0 for x in vals),oppose=sum(x<0 for x in vals),tie=vals.count(0))
    return {'ids':ids,'counts':[n[i] for i in ids], 'order':result}
C=[3,5,7,8,9,10,11]
phys={'core':concordance(C,N),'3001_over_3002':{k:str(F(A[1][k],A[2][k])) for k in A[1]},
      '3007_over_3008':{k:str(F(A[7][k],A[8][k])) for k in A[7]},
      'sensitivity':[concordance(sorted(C+[6,12]+opt),N | {6:u,12:v})
                     for opt in [[],[23]] for u,v in itertools.product([2,3],repeat=2)]}
# Count all distinct reallocations of the fixed frequency multiset to seven blanks.
# Exact enumeration for a null of exchangeability, which is not assured here.
perms=set(itertools.permutations(N[i] for i in C))
ref=[concordance(C,dict(zip(C,ns)))['order'] for ns in sorted(perms)]
def score(q): return q['agree']-q['oppose']
phys['core_exchangeability_sensitivity']={'possible':len(ref),'at_least_as_concordant':{
  k:sum(score(v[k])>=score(actual) for v in ref)
  for k,actual in phys['core']['order'].items()}}
def predict(n,marks,plus):
    assert len(marks)<=n
    return n-len(marks)+sum(marks)+plus*len(marks)
def tab(n,marks,q):
    return {op:{'prediction':str(pred),'observed_over_prediction':str(F(q,pred))} for op,pred in
            [('replace',predict(n,marks,0)),('add',predict(n,marks,1)),('ignore',n)]}
j=F(1,2)
model={'PH41_if_face_adjusts_one_stamp':tab(2,[j],1+j),
       'PH41_counterfactual_old_count_only':tab(1,[j],1+j),
       'PH41_if_face_is_rate':str(2*(1+j)),
       'GO3_if_vertical_2_same_unit':tab(2,[1,1],2),
       'HT3001':{op:str(predict(3,[j],p)) for p,op in enumerate(['replace','add'])},
       'HT3002':str(N[2])}
early=[2,5,7,9,10]
other=[1,3,4,6,8,11,12]
pairs=[(a,b) for a in early for b in other if L[a]==L[b]]
subs=[list(x) for r in range(1,6) for x in itertools.combinations(early,r)]
sums={q:[g for g in subs if sum(N[i] for i in g)==q] for q in [17,3,20]}
context={'shared_obverses':pairs,'HT2_subsets_if_same_unit':sums,'disjoint_17_3':[(g,h) for g in sums[17] for h in sums[3] if set(g).isdisjoint(h)]}
P=Path(sys.argv[1]) if len(sys.argv)>1 else D.parent/'recovered/Linear_A_Research_Current/corpus/discovery_snapshot.json'
if P.exists():
    raw=P.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    assert digest=='9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
    X={i:r['transliteratedWords'] for i,r in json.loads(raw).items()}
    for i,k in L.items():
        if k: assert X['HTWc'+str(3000+i)][0]==k
    context['source_SHA256']=digest
    context['exact_obverse_matches_1902']={3000+i:[t for t in ('HT1','HT2','HT3','HT4','HT5') if L[i] in X[t]] for i in early}
    assert X['HT2'][2:10]==['OLE+U','20','\n','OLE+A','17','\n','OLE+E','3']
else: print('Snapshot absent. Skipped exact token check only.', file=sys.stderr)
R={'models':model,'geometry':phys,'context':context}
print(json.dumps(R,indent=2))
