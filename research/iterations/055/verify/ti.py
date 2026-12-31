import collections,json
from pathlib import Path
for replace in [False,True]:
 words=collections.defaultdict(list)
 for d in map(json.loads,(Path(__file__).resolve().parent.parent/'prior'/'annotated.jsonl').open()):
  for _,w,t,ty,a in d['tokens']:
   if not (len(w)>=2 and all(0x10600<=ord(c)<=0x1066f for c in w)):continue
   if replace and d['id']=='HT104' and t=='PA-DA-SU-TI':
    w=w[0]+chr(0x10601)+w[2:];t='PA-RO-SU-TI'
   words[w].append((d['id'],t))
 print('HT 104 reading', 'RO' if replace else 'DA')
 for w in sorted(words):
  if w[-1]=='𐘠' and w[:-1] in words:print(words[w[:-1]],words[w])
