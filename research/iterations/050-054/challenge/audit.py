"""Reproduce with Python 3, no dependencies. All calculations are exact."""
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json

def candidates(m=87,n=97,t=Q(11,4),u=Q(21,4)):
    # Two real rates low and low+step. The observed means are unequal.
    assert m*u>n*t
    for a,b in product(range(m+1),range(n+1)):
        det=m*b-n*a
        if det<=0:continue
        step=(m*u-n*t)/det
        low=(b*t-a*u)/det
        if low>0:yield low,step,a,b

def distribution(P,v):
    hist=Counter()
    nearest=(1,)
    for low,step,a,b in P:
        base=v*low-Q(39,4)
        c=max(0,(-base)//step+1)
        while c<=v and base+c*step<Q(1,4):
            B=base+c*step
            hist[B]+=1
            nearest=min(nearest,(abs(B-Q(1,5)),B,low,low+step,a,b,c))
            c+=1
    return dict(distinct=len(hist),select={str(x):hist[x] for x in (Q(1,5),Q(1,6),Q(1,7),Q(1,8),Q(1,9),Q(5,36),Q(7,36),Q(2,9))},nearest=nearest)

def witness(P,v):
    for low,step,a,b in P:
        c=(Q(199,20)-v*low)/step
        if c.denominator==1 and 0<=c<=v:return (low,low+step,a,b,int(c))

def perturb():
    cases={}
    for par in (dict(),dict(n=99),dict(t=Q(5,2)),dict(t=Q(9,4)),dict(m=86),dict(m=88),dict(n=96),dict(n=98)):
        P=list(candidates(**par))
        cases[str(par)]={v:q for v in range(330,361) if (q:=witness(P,v))}
        if not par or par==dict(n=99):
            assert not any(witness(P,v) for v in [335,355])
    return cases

def det(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in A[1:]]) for i,a in enumerate(A[0]))

def rank_checks():
    # Endpoint certificates. D is the only possible degree-two variable.
    args=[(349,355),(97,99),(0,Q(1,4)),(Q(1,6),Q(1,4)),(Q(9,4),Q(5,2))]
    data={key:[] for key in ['denNI225','num1','slope1','num2','slope2','quad1','quadslope1']}
    for v,n,B,D,Y in product(*args):
        def rows(d,w):
            return [[v,Q(39,4)+B,10+B,7],[87,Q(11,4),Y,w],[n,Q(21,4),2+2*d,Q(5,2)]]
        if Y==Q(9,4):data['denNI225'].append(det([r[:3] for r in rows(D,6)]))
        def num(i,d,w):
            extra=[11,2*d,2*d,0] if i==1 else [11,Q(1,2),d,0]
            return -det(rows(d,w)+[extra])
        for i in (1,2):
            data['num'+str(i)].append(num(i,D,6))
            data['slope'+str(i)].append(num(i,D,7)-num(i,D,6))
        def quad(w):return num(1,0,w)+num(1,2,w)-2*num(1,1,w)
        data['quad1'].append(quad(6))
        data['quadslope1'].append(quad(7)-quad(6))
    for key,vals in data.items():
        if key in ['num1','slope1']:assert max(vals)<0
        else:assert min(vals)>0
    return {k:[min(v),max(v)] for k,v in data.items()}

def point(v):
    M=[[v,Q(199,20),Q(51,5),7],[87,Q(11,4),Q(9,4),6],[97,Q(21,4),Q(7,3),Q(5,2)]]
    return -det(M+[[11,Q(1,3),Q(1,3),0]])/det([r[:3] for r in M])

if __name__=='__main__':
    res=dict(candidates={str((n,v)):distribution(list(candidates(n=n)),v) for n,v in product([97,99],[335,355])},sensitivity=perturb(),rank=rank_checks(),projected_first_eleven={v:point(v) for v in [335,355]})
    print(json.dumps(res,default=str,indent=2))
