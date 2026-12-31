import json, csv, sys, collections, unicodedata as u, re
a=list(map(json.loads,open(sys.argv[1])))
m=collections.defaultdict(collections.Counter)
for x in a:
 for idx,g,w,k,l in x['tokens']:
  if not w or k=='qualified_or_gap':continue
  if len(g)==len(w.split('-')):
   for h,s in zip(g,w.split('-')):m[h][s]+=1
sg={h:d.most_common(1)[0][0] for h,d in m.items() if 0x10600<=ord(h)<0x10647 and re.match(r".+AB\d+$",u.name(h))}
sg['𐘒']='*22'
sg['𐘰']='*56'
with open('ab.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['glyph','id','label'])
 for h,s in sorted(sg.items()):w.writerow([h,u.name(h).split()[-1],s])
with open('a.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['id','pos','glyphs','labels','source','object'])
 for x in a:
  for idx,g,word,k,l in x['tokens']:
   if not word or k=='qualified_or_gap' or not all(h in sg for h in g) or len(g)<3:continue
   w.writerow([x['id'],idx,g,'-'.join(sg[h] for h in g),x['source'],x['genre']])
with open('shapes.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['id','pos','glyphs','signs','hand','source','object'])
 for x in a:
  for idx,g,word,k,l in x['tokens']:
   if k=='qualified_or_gap' or len(g)<3 or not all(0x10600<=ord(h)<0x10740 for h in g):continue
   w.writerow([x['id'],idx,g,' '.join(u.name(h).split()[-1] for h in g),x.get('hand_index') or '',x['source'],x['genre']])
