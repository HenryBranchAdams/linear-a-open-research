"""Retrospective audit of the central pair, using only Python standard library."""
import collections as c
import itertools as it
import csv, json, sys, hashlib, re, unicodedata
from pathlib import Path
BASE = Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else BASE.parent/'prior'/'annotated.jsonl'
raw=source.read_bytes()
print('Index digest',hashlib.sha256(raw).hexdigest())
d=[json.loads(l) for l in raw.splitlines()]
def basic(g): return all(0x10600 <= ord(z) < 0x106aa for z in g)
def norm(s):return unicodedata.normalize('NFKC',s).strip('[]')
def scans():
 for r in d:
  for i,g,t,k,m in r['tokens']:
   if t and k not in ('qualified_or_gap','integer','delimiter','fraction_group','qualified_integer') and '𐝫' not in g and '[' not in t:
    yield r['id'],r['genre'],g,norm(t)
aliases=c.defaultdict(set)
words=c.defaultdict(set)
ligs=c.defaultdict(set)
for r,genre,g,t in scans():
 if basic(g) and '+' not in t and len(g)==len(t.split('-')):
  for x,y in zip(g,t.split('-')): aliases[x].add(y)
  words[g].add(r)
 elif len(g)==1 and t.count('+')==1:
  ligs[t].add(r)
glyph={next(iter(y)):x for x,y in aliases.items() if len(y)==1}
def rom(g): return '-'.join(next(iter(aliases[x])) if len(aliases[x])==1 else x for x in g)
print('Unflagged basic types',len(words),'Tokens counted by face at most once per string',sum(map(len,words.values())))
print('Two-component ligature labels',len(ligs),'typed by unambiguous component labels',sum(all(z in glyph for z in t.split('+')) for t in ligs))
print('Basic labels',len(aliases))
G='𐘚𐙕'
def fills(wg):
 P=c.defaultdict(lambda:c.defaultdict(set))
 for w,rs in wg.items():
  for i in range(1,len(w)-2):P[w[i:i+2]][(w[:i],w[i+2:])].update(rs)
 return P
def S(a):return ' '.join(sorted(a))
def profile(p):
 a,b=zip(*p) if p else ([],[])
 return len(p),len(set(a)),len(set(b)),len({x[-1] for x in a}),len({x[0] for x in b})
P=fills(words)
def tocsv(f,head,data):
 with (BASE/f).open('w',newline='',encoding='utf8') as out:
  t=csv.writer(out,lineterminator='\n');t.writerow(head);t.writerows(data)
def present(p):return '; '.join(rom(l)+'__'+rom(r)+' '+S(ids) for (l,r),ids in sorted(p.items()))
tocsv('interiors.csv',['pair','types','prefixes','suffixes','prev_signs','next_signs','instances'],[[rom(k),*profile(p),present(p)] for k,p in sorted(P.items(),key=lambda x:profile(x[1]),reverse=True)])
def ligstudy():
 rows=[]
 for t,rs in sorted(ligs.items()):
  if not all(z in glyph for z in t.split('+')): continue
  k=''.join(glyph[z] for z in t.split('+'))
  for direction,h in [('as-labelled',k),('reversed',k[::-1])]:
   whole=words.get(h,set())
   p=P.get(h,{})
   ext=[rom(w)+' '+S(v) for w,v in words.items() if h in w and w!=h and (w.startswith(h) or w.endswith(h))]
   rows.append([t,S(rs),direction,rom(h),S(whole),*profile(p),present(p),'; '.join(ext)])
 return rows
ligrows=ligstudy()
tocsv('compounds.csv',['ligature','witnesses','order','pair','pair_as_whole','interior_types','prefixes','suffixes','prev_signs','next_signs','interior_instances','edge_examples'],ligrows)
for direction in ['as-labelled','reversed']:
 lr=[row for row in ligrows if row[2]==direction]
 print(direction,'n',len(lr),'independent group',[(x[0],x[4]) for x in lr if x[4]],'internal',[(x[0],x[5]) for x in lr if x[5]])
print('Standalone pair',words.get(G,set()))
print('Internal pair',profile(P[G]),present(P[G]))
print('All internal pair types',len(P),'both contexts variable',sum(min(profile(p)[1:3])>=2 for p in P.values()))
print('All >= 2 x 2 flanks',[(rom(k),profile(p)) for k,p in P.items() if min(profile(p)[1:3])>=2])
print('Cases with two compound glyphs or separate variants anywhere in index:')
for r in d:
 rawhit=r['copy_AB28_A301']
 has520=r['copy_A520'] or any('𐛁' in g for _,g,*_ in r['tokens'])
 hit=any(G in g for _,g,*_ in r['tokens'])
 if rawhit or has520 or hit:
  print(r['id'],'copy_AB28_A301' if rawhit else '-', 'A520' if has520 else '-', 'pair_in_token' if hit else '-', [t for _,g,t,k,m in r['tokens'] if '𐛁' in g or '𐙕' in g])
print('Within-word swaps held constant for at least two signs on each side, same length, 2 interior signs changed:')
def contrasts(words):
 by=c.defaultdict(set)
 for w,rs in words.items():
  for i in range(2,len(w)-3):
   by[w[:i],w[i+2:]].add(w[i:i+2])
 return [([rom(l),rom(r)],[(rom(h),S(words[l+h+r])) for h in sorted(m)]) for (l,r),m in by.items() if len(m)>1 and any(a!=c and b!=d for (a,b),(c,d) in it.combinations(m,2))]
print(contrasts(words))
print('Same query limited to identical affixes ≥1 each:')
for x in range(1,3):
 by=c.defaultdict(set)
 for w,rs in words.items():
  for i in range(x,len(w)-1-x):by[w[:i],w[i+2:]].add(w[i:i+2])
 print('min',x,[(rom(l)+'__'+rom(r),[rom(h) for h in sorted(m)]) for (l,r),m in by.items() if len(m)>1 and any(a!=c and b!=d for (a,b),(c,d) in it.combinations(m,2))])
print('\nCOMPARATIVE CHECKS')
sited={r['id']:r['site'] for r in d}
def narrow(W,side=2):
 p=c.defaultdict(lambda:c.defaultdict(set))
 for w,rs in W.items():
  for i in range(side,len(w)-1-side):
   p[w[i:i+2]][(w[:i],w[i+2:])].update(rs)
 return p
def summary(W,k,side=2):
 p=narrow(W,side)
 ranked=sorted([(len(x),rom(h)) for h,x in p.items()],reverse=True)
 print(k,'width',side,'eligible strings',sum(len(w)>=2+2*side for w in W),'windows',sum(map(len,p.values())),'dyads',len(p),'recurrent',[(r,n) for n,r in ranked if n>=2][:12])
def keep(W,ok):
 return {w:x for w,rs in W.items() if (x:={r for r in rs if ok(r)})}
summary(words,'All')
noIO=keep(words,lambda r:sited[r]!='Iouktas')
for i in (1,2):summary(noIO,'No Iouktas',i)
for cut in [{'ZAZb3'},{'ZAZb3','APZa1'},{'ZAZb3','APZa1','PKZa11'}]:
 summary(keep(noIO,lambda r:r not in cut),'No IO or '+' '.join(sorted(cut)))
def variants(W):
 v=[]
 for a,b in it.combinations(sorted(W),2):
  if len(a)<5 or len(b)<5 or a[:2]!=b[:2] or a[-2:]!=b[-2:]: continue
  v.append([rom(a),rom(b),S(W[a]),S(W[b])])
 return v
print('Any middle, same first 2 & final 2', variants(words))
print('Count of eligible types by length',sorted(c.Counter(len(w) for w in words if len(w)>=6).items()))
print('All pair predictions using maximum pair frequency across distinct flanking contexts, training without each site')
sites=sorted(set(sited.values()))
bench=[]
for loc in sites:
 training=keep(words,lambda r:sited[r]!=loc)
 test=keep(words,lambda r:sited[r]==loc)
 # target windows before and after removing items with an identical string elsewhere
 trainp=narrow(training); maxf=max(map(len,trainp.values()))
 best=sorted(h for h,v in trainp.items() if len(v)==maxf)
 for w,rs in sorted(test.items()):
  for i in range(2,len(w)-3):
   k=w[i:i+2]
   bench.append([loc,S(rs),rom(w),i+1,rom(k),int(w in training),maxf,' / '.join(rom(h) for h in best),int(k in best),len(best)])
tocsv('masked.csv',['test_site','ids','string','offset1','middle','same_string_elsewhere','max_training_types','training_top','hit','ties'],bench)
for novel in [False,True]:
 sub=[row for row in bench if not novel or not row[5]]
 print('novel strings only',novel,'hit',sum(x[8] for x in sub),'of',len(sub),'tied predictions',sum(x[-1]>1 for x in sub))
 print('Cautions: recurring string types count once per test site, multiple windows in a string are correlated.')
print('Wholly separate A520-component letters, if raw copy differs from token inventory')
for r in d:
 if r['copy_A520'] or any('𐛁' in g for _,g,*_ in r['tokens']):
  print(r['id'],'[source excerpt omitted]',[g for _,g,t,k,m in r['tokens'] if k!='delimiter'])
print('Expansion check on extra ligatures and gapped fragments')
extra=c.defaultdict(set)
for r in d:
 for i,g,t,k,m in r['tokens']:
  if not t:continue
  for piece in norm(t).split('-'):
   if piece.count('+')==1 and all(z in glyph for z in piece.split('+')):extra[piece].add(r['id'])
print('Expanded compounds n',len(extra),'beyond primary',sorted(set(extra)-set(ligs)))
print('As labelled cooccurring with >1 interior types',[(t,len(P.get(h,{}))) for t in sorted(extra) if len(P.get((h:="".join(glyph[z] for z in t.split('+'))),{}))>1])
# Independent of aliases, include every indexed token with only basic Unicode glyphs through A418. Trim edge gaps only in relaxed run.
for trim in [False,True]:
 wg=c.defaultdict(set)
 for r in d:
  for i,g,t,k,m in r['tokens']:
   if trim:g=g.strip('𐝫')
   if g and all(0x10600<=ord(z)<=0x106b2 for z in g):wg[g].add(r['id'])
 print('Unicode only, edge gaps trimmed',trim,'n',len(wg),contrasts(wg))
 summary(wg,'Unicode')
def flank_test(width):
 rows=[]
 for loc in sites:
  tr=keep(words,lambda r:sited[r]!=loc)
  te=keep(words,lambda r:sited[r]==loc)
  for w,rs in sorted(te.items()):
   if w in tr:continue
   for i in range(2,len(w)-3):
    k=w[i:i+2]
    key=w[:i]
    rest=w[i+2:]
    candidates=sorted(t for t in tr if t.startswith(key) and len(t)>=i+2+width)
    cnt=c.Counter(t[i:i+2] for t in candidates)
    pred=[z for z,v in cnt.items() if v==max(cnt.values())]
    rows.append([loc,S(rs),rom(key),rom(rest),rom(k),len(candidates),'/'.join(rom(q) for q in pred),int(pred==[k]),len(pred),'; '.join(rom(t) for t in candidates)])
 tocsv('prefix'+str(width)+'.csv',['site','test','left','right','actual','candidates','prediction','sole_hit','n_top','training'],rows)
 print('Match entire prefix, train with at least',width,'successor signs after target pair, novel only',sum(q[7] for q in rows),'of',sum(q[8]==1 for q in rows),'sole predictions in',len(rows),'candidates, ties',sum(q[8]>1 for q in rows))
for w in [0,1,2]:flank_test(w)
