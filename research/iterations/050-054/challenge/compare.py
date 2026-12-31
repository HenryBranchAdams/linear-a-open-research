from parallel import *
import json
def ok(row,amt):
    low,high,*_=row
    k=(amt-11*low)/(high-low)
    return k.denominator==1 and 0<=k<=11
def project(x):
    for b in x:
        for row in x[b]:
            low,high,*_=row
            for p in range(11):
                m=2*(10*low+p*(high-low))
                q=(m*b-4*low)/(high-low)
                if q.denominator==1 and 0<=q<=4:yield b,row,m,p,int(q)

def run(n,v,d,e=Q(9,4)):
    x,y,z=both(n,v,d,e)
    C=defaultdict(set)
    for b in z:
        C['both_goods'].add(b)
        X=any(ok(r,2*d) for r in x[b])
        Y=any(ok(r,2*d) for r in y[b])
        if X and Y:C['first_eleven'].add(b)
        if any(ok(r,2*d) and ok(r,Q(1,2)) for r in x[b]) and any(ok(r,2*d) and ok(r,d) for r in y[b]):C['two_elevens'].add(b)
    for b,row,m,p,q in project(x):
        if not ok(row,2*d):continue
        C['X_KH_first'].add(b)
        if b in y:
            C['add_Y_three'].add(b)
            if any(ok(r,2*d) for r in y[b]):
                C['add_Y_four'].add(b)
                C['witnesses'].add((b,row[0],row[1],m,p,q))
    return dict(n=n,v=v,d=d,e=e,**{k:sorted(C[k]) for k in ['both_goods','first_eleven','two_elevens','X_KH_first','add_Y_three','add_Y_four','witnesses']})
if __name__=='__main__':
    cases=[run(n,v,d,e) for n in (97,99) for v in (335,355) for d,e in ((Q(1,6),Q(9,4)),(Q(1,5),Q(9,4)),(Q(1,6),Q(5,2)))]
    print(json.dumps(cases,default=str,indent=2))
