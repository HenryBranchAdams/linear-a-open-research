"""Sign equality only. No paired word labels nor sound values in the primary inference."""
from topology import read,here,json,defaultdict
import itertools,sys,re,hashlib,unicodedata
from engine import query
reserved={'HT97','HT120','HT117','PHWa32','PHZb4','PRZa1'}
def base(k):return re.sub('(?<=\\d)[ab]$','',k.replace(' ',''))
def groups(rows):
 d=defaultdict(list)
 for w,tag in rows:d[tuple(w)].append(tag)
 return d
def train(d):return [w for w in d if any(base(i) not in reserved for i in d[w])]
def analyse(d,tag,details=False):
 words=train(d)
 quads=[a for a in words if len(a)==len(set(a))==4]
 tris=[a for a in words if len(a)==len(set(a))==3]
 longer=[w for w in words if len(w)>=5]
 pairs=[(a,b) for a in quads for b in tris if b[:2]==(a[1],a[3]) and b[2] not in a]
 def fits(k=3,inj=True):
  return [(a,b,c) for a,b in pairs for c in longer if c[-2:]==(a[1],b[2]) and (not inj or len(set(a+b+c[:k]))==5+k)]
 wins=fits()
 print(tag,len(words),'pairs',len(pairs),'long forms',len(longer),'triples',len(wins))
 for a,b,c in wins[:4]:
  z=a+b+c[:3]
  print(' support',[(w,d[w]) for w in (a,b,c)])
  queries={'stem + TA':c[:3]+(a[3],),'KI-DA-?':(c[1],a[0],None),'?-?-I-JA':(None,None,a[1],b[2])}
  if len(c)==6:queries['I-JA + bridge']=(a[1],b[2],c[3])
  for label,pat in queries.items():
   found=[(w,d[w]) for w in d if len(w)==len(pat) and all((j==v if v else j not in z) for j,v in zip(w,pat)) and len(set(w))==len(w)]
   print(label,found)
 if details:
  for keep in [1,2,3]:
   print('distinct initial signs required',keep,'solutions',len(fits(keep)))
  print('no restrictions on prefix',len(fits(inj=False)))
  for p in [0,1,2,3,4]:
   for q in [0,1,2,3,4]:
    if p==q:continue
    v=[(a,b,c) for a,b in pairs for c in longer if c[-2:]==((a+b[2:])[p],(a+b[2:])[q]) and len(set(a+b+c[:3]))==8]
    print('alternate suffix', 'abcde'[p]+'abcde'[q],len(v))
  assert len(wins)==1
  for a,b,c in wins:
   out=[(k,v) for k,v in d.items() if len(k)==3 and k[0]==c[1] and k[1]==a[0]]
   print('KI-DA-X no uniqueness condition',out)
   print('any A endings I-JA in the main index, len 3+',[(k,d[k]) for k in d if k[-2:]==c[-2:]])
  # All choices of two shared positions among the four, in either order, linked to the first two of the triple.
  # b and d always in their order in the three-sign word. Long suffix uses any two distinct symbols among a..e.
  count=defaultdict(int)
  examples=[]
  for u,v in itertools.permutations(range(4),2):
   for p,q in itertools.permutations(range(5),2):
    n=0
    for aa in quads:
     for bb in tris:
      if bb[:2]!=(aa[u],aa[v]) or bb[2] in aa: continue
      sig=aa+bb[2:]
      for cc in longer:
       if cc[-2:]!=(sig[p],sig[q]) or len(set(sig+cc[:3]))!=8:continue
       n+=1
       pre=cc[:3]+(aa[v],)
       kd=[w for w in d if len(w)==3 and w[:2]==(cc[1],aa[0]) and w[2] not in sig+cc[:3]]
       if pre in d and kd: examples.append((u,v,p,q,aa,bb,cc,pre,kd))
    count[n]+=1
  print('240 templates: matches per template and counts',sorted(count.items()))
  print('stem+position and KI-DA-? together, corpus-wide',len(examples),examples[:4])
  names='a b c d e f g h'
  clauses=['(not (= %s %s))'%x for x in itertools.combinations(names.split(),2)]
  for pat,items in [('abcd',quads),('bde',tris),('fghbe',[w[:3]+w[-2:] for w in longer])]:
   clauses.append('(or '+' '.join('(and '+' '.join(f'(= {x} {int(g)})' for x,g in zip(pat,w))+')' for w in sorted(set(items)))+')')
  out=here/'queries'
  cs={f'condition{i}':v for i,v in enumerate(clauses)}
  r=query(names,cs,out/'jar_fit.smt2')
  a,b,c=wins[0]
  assert list(map(int,a+b[2:]+c[:3]))==[int(r['values'][v]) for v in names.split()]
  cs['forbid_fit']='(not (and '+' '.join(f'(= {k} {v})' for k,v in r['values'].items())+'))'
  alt=query(names,cs,out/'jar_rival.smt2');assert alt['status']=='unsat'
  print('SMT first',r,'blocked',alt)
rows=read(here.parent/'names/shapes.tsv')
d=groups([(tuple(map(ord,r['glyphs'])),r['id']) for r in rows])
signs={ord(c):v for r in rows for c,v in zip(r['glyphs'],r['signs'].split())}
analyse(d,'unicode',True)
print('glyphs in solution',[(x,signs[x]) for x in [67072,67098,67106,67123,67121,67122,67128,67117]])
if len(sys.argv)>1:
 raw=open(sys.argv[1],'rb').read()
 assert hashlib.sha256(raw).hexdigest()=='1fc20814f4030f190704dff1d1ab81a25ee2d75dd1658657c8df56e6600524a8'
 for sel in ['sigla','all']:
  records=[]
  for k,v in json.loads(raw).items():
   if sel=='sigla' and v.get('word_source')!='sigla':continue
   for w in v.get('words',[]):
    seq=unicodedata.normalize('NFKC',w.upper()).split('-')
    if len(seq)>=3 and all(re.fullmatch(r'\*?[A-Z0-9]+',s) for s in seq):records.append((seq,k))
  analyse(groups(records),sel)
