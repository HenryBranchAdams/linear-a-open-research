"""Test contiguous sum reconstruction on Campaign 049 annotated.jsonl. Python 3.10+.
Run python scope.py [path to annotated.jsonl]. Subset frozen by first run."""
import json,sys,unicodedata as ud
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
if len(sys.argv)>1:
 rows=[d for d in map(json.loads,open(sys.argv[1])) if d["genre"]=="Tablet" or any("𐝁" in t[1] for t in d['tokens'])]
 Path('scope_inputs.json').write_text(json.dumps([[d['id'],d['source'],[t[:4] for t in d['tokens']]] for d in rows],ensure_ascii=False))
if not Path('scope_inputs.json').exists():
 data=Path(__file__).resolve().parent.parent/'annotated.jsonl'
 if not data.exists():sys.exit('Run python3 -B research/iterations/build_reader.py from the repository root first.')
 rows=[[d['id'],d['source'],[t[:4] for t in d['tokens']]] for d in map(json.loads,data.open()) if d['genre']=='Tablet' or any('𐝁' in t[1] for t in d['tokens'])]
else:
 rows=json.loads(Path('scope_inputs.json').read_text())
signs={chr(i):ud.name(chr(i)).split()[-1] for i in range(0x10740,0x10750)}
signs.update({'𐝓':'DD','𐝕':'JE'})
def runs(tokens,loose=False):
 # Do not infer a sign across a break. Strictly cut where any token touches one.
 # Loose check keeps surviving portions of damaged tokens, but never crosses section rule.
 parts=[]; names=[]; link=False
 for i,g,a,t in tokens:
  if a=='\n':continue
  if a=='—' or '[[' in str(a) or (not loose and '𐝫' in g):
   if parts:yield parts
   parts=[]; names=[]; link=False
   continue
  if a=='𐄁':link=False;continue
  g=g.replace('𐝫','')
  if not g:continue
  if all(0x10107<=ord(c)<=0x10133 for c in g):
   n=sum(int(ud.numeric(c)) for c in g)
   parts.append([i,n,[],names]); names=[];link=True
  elif all(c in signs for c in g):
   if not link:parts.append([i,0,[],names]);names=[]
   for c in g:parts[-1][2].extend(list(signs[c]) if signs[c] in ('DD','JE') else [signs[c]])
   link=True
  elif any(0x10740<=ord(c)<=0x1075f for c in g):
   if parts:yield parts
   parts=[];names=[];link=False
  else:names.append(str(a));link=False
 if parts:yield parts
def windows(loose):
 for face,url,tokens in rows:
  for run in runs(tokens,loose):
   for start,end in combinations(range(len(run)),2):
    if end-start<2:continue
    for target in ('last','first'):
     win=run[start:end+1]
     goal=win[-1 if target=='last' else 0]
     terms=Counter()
     for a in win:
      direction=-1 if a is goal else 1
      terms['units']+=direction*a[1]
      for s in a[2]:terms[s]+=direction
     yield {'face':face,'offsets':[win[0][0],win[-1][0]],'mode':target,'goal':' '.join(goal[-1]),'eq':{s:k for s,k in terms.items() if k}, 'full':len(win)==len(run),'amounts':[''.join([str(a[1]) if a[1] else '',*a[2]]) for a in win]}
def root(w,z,vals):
 eq=w['eq']
 if not eq.get(z) or set(eq)-{z}-set(vals):return None
 return -sum((F(i)*vals[s] for s,i in eq.items() if s!=z),F())/eq[z]
base=dict(units=1,J=F(1,2),E=F(1,4),F=F(1,8),D=F(1,6),K=F(1,10),L2=F(1,20),L3=F(1,30),L4=F(1,40),L6=F(1,60),A=F(1,24),H=F(1,16))
def isclose(w):return "KU-RO" in w['goal'].split()
if __name__=='__main__':
 for loose in [False,True]:
  ws=list(windows(loose))
  print('loose',loose)
  print('first or last',len(ws))
  b=[w for w in ws if any('B' in a for a in w['amounts'])]
  print('B windows',len(b),'B active',sum('B' in w['eq'] for w in b),'B active KU-RO',sum('B'in w['eq'] and isclose(w) for w in b))
  for w in b:
   v=root(w,'B',base)
   if v!=None and 0<v<=F(1,2): print('root',v,w)
  for k in [True,False]:
   for mode in ['first','last']:
    lst=[w for w in ws if isclose(w)==k and w['mode']==mode]
    print(k,mode,len(lst),'identities',sum(not w['eq'] for w in lst),'solves J only',Counter(root(w,'J',dict(units=1)) for w in lst if root(w,'J',dict(units=1)) is not None and 0<root(w,'J',dict(units=1))<1))
  print('full backward totals')
  for w in ws:
   if w['full'] and isclose(w) and w['mode']=='last':print(w['face'],w['amounts'],w['eq'])
  Path(('loose' if loose else 'strict')+'.json').write_text(json.dumps([w for w in ws if any('B'in a for a in w['amounts']) or isclose(w)],ensure_ascii=False,indent=1))
