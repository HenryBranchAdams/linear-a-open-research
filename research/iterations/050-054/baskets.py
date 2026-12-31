import json,itertools
from collections import defaultdict
m=json.load(open("phrases.json"))
from math import comb
matches=defaultdict(set)
for r in m['runs']:
 groups=defaultdict(set)
 for label,amount,_ in r['rows']:
  if all('𐝀'<=c<='𐝕' for c in amount):groups[amount].add(label)
 for qty,group in groups.items():
  for triple in itertools.combinations(sorted(group),3):
   matches[triple].add((r['obj'],qty))
print([(list(map(m['aliases'].get,k)),sorted(v)) for k,v in matches.items() if len(set(o for o,q in v))>1])
print('conditional permutations, arbitrary slots',comb(5,3)/comb(14,3)/4,'fraction positions',comb(5,3)/comb(8,3),'local',comb(5,3)/comb(6,3))
