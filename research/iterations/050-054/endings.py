import json,sys,unicodedata as u
from fractions import Fraction as F
from collections import defaultdict,Counter
data=list(map(json.loads,open('annotated.jsonl')))
def extract(d):
 groups=[];label='';gaps=False;blocked=False;link=False
 for _,g,a,t,*extra in d['tokens']:
  if g=='\n': continue
  if '𐝫' in g:gaps=True
  g=g.replace('𐝫','')
  if not g:continue
  if a=='—' or '[[' in str(a):blocked=True
  if g=='𐄁':link=False;continue
  if all('𐄇'<=c<='𐄳' for c in g):
   groups.append([label,int(sum(u.numeric(c) for c in g)),[]]);label='';link=True
  elif all('𐝀'<=c<='𐝕' for c in g):
   if not link:groups.append([label,0,[]]);label=''
   for c in g:
    s=u.name(c).split()[-1]
    groups[-1][2].extend(list(s) if s in ('BB','JE','DD') else [s])
   link=True
  else:
   label=a;link=False
 return groups,gaps,blocked,label
values={k:F(1,i) for k,i in zip('JEFBDKHAX',[2,4,8,5,6,10,16,24,3])}
values.update(L2=F(1,20),L3=F(1,30),L4=F(1,40),L6=F(1,60))
def calc():
 for d in data:
  if d['genre']!='Tablet':continue
  g,gap,stop,trail=extract(d)
  if len(g)<3 or g[-1][2] or stop:continue
  label,n,_=g[-1]
  known=all(s in values and s!='X' for _,_,ss in g for s in ss)
  delta=sum(x for _,x,_ in g[:-1])-n
  tails=[s for _,x,ss in g[:-1] for s in ss]
  residual=delta+sum((values[s] for s in tails),F()) if known else None
  yield dict(face=d['id'],label=label,gap=gap,trail=trail,whole_delta=delta,signs=tails,residual=residual)
if __name__=='__main__':
 out=list(calc())
 json.dump(out,open('endings.json','w'),default=str,ensure_ascii=False,indent=1)
 print(len(out))
 for row in out:
  r=row['residual']
  if r!=None and -1<=r<=1: print(row['face'],row['label'],row['gap'],row['trail'],r)
 print('no trailing',sum(not r['trail'] and r['residual']!=None for r in out))
