"""Run in the directory containing items.json, using Python 3."""
from pathlib import Path
import json
from collections import Counter
D=json.loads(Path(__file__).with_name('items.json').read_text())
t,= [k for k, row in D.items() if row[-1]=='X']
prefix=D.pop(t)[:-1]
def norm(token): return token.strip('?') or '?'
def LCS(x,y):
    r=[0]*(len(y)+1)
    for a in x:
        s=[0]
        for j,b in enumerate(y):
            s.append(r[j]+1 if a==b else max(r[j+1],s[-1]))
        r=s
    return r[-1]
for skip in (None,'r008'):
    print('Excluding target and', skip)
    for f in (norm, str):
        print(f.__name__)
        windows=[(k,list(map(f,row[:i])),list(map(f,row[i:]))) for k,row in D.items() if k!=skip for i in range(len(row))]
        for pat, n in [('any',0),('number',1),('4',1),('u136 4',2),('u051 u136 4',3),('4 u018',2)]:
            W=[(k,h,s) for k,h,s in windows if n==0 or (h and h[-1].isdigit() if pat=='number' else h[-n:]==pat.split())]
            c=Counter(s[0] for k,h,s in W if s[0].startswith('u') and (f==norm or '?' not in s[0]))
            pairs={(k,s[0]) for k,h,s in W if s[0] in c}
            print(pat, len(W),'positions;',sum(c.values()),'IDs;',c.most_common(6),'distinct records',Counter(b for k,b in pairs).most_common(6))
            if pat=='4':
                print(sorted([(LCS(list(map(f,prefix)),h),k,' '.join(h),' '.join(s[:3])) for k,h,s in W],reverse=True))
