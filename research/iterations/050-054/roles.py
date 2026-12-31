from endings import *
from collections import defaultdict,Counter
from math import comb
stats=defaultdict(Counter); examples=defaultdict(list)
for d in data:
 if d['genre']!='Tablet':continue
 w=[t for t in d['tokens'] if t[1]!='\n']
 for i,t in enumerate(w[:-1]):
  if len(t[1])<2 or not all('𐘀'<=s<='𐜿' for s in t[1]):continue
  dot=w[i+1][1]=='𐄁';j=i+1+dot
  if j==len(w):continue
  g=w[j][1]
  if all('𐘀'<=s<='𐜿' for s in g):kind='label'
  elif all('𐄇'<=s<='𐄳' or '𐝀'<=s<='𐝕' for s in g):kind='amount'
  else:continue
  stats[t[1]][dot,kind]+=1
  examples[t[1]].append((d['id'],d['hand_index'],t[2],dot,kind,w[j][2]))
for k,c in stats.items():
 if sum(n for (dot,kind),n in c.items() if dot)>=2 and sum(n for (dot,kind),n in c.items() if not dot)>=2:print(examples[k][0][2],dict(c))
print('other',sum((z for k,z in stats.items() if k!='𐘸𐘁'),Counter()))
print(examples['𐘸𐘁'])
json.dump(dict(examples),open('roles.json','w'),indent=1,ensure_ascii=False)
