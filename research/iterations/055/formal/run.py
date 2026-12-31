"""Crossed hypotheses on HT 123a, and independent material and local-account checks."""
from engine import query,version,Path
import csv,itertools,json
here=Path(__file__).resolve().parent
out=here/'queries';out.mkdir(exist_ok=True)
allres={};calls=0
def solve(name,v,cs,core=False):
 global calls
 ans=query(v,cs,out/(name+'.smt2'));calls+=1
 if core and ans['status']=='unsat':
  cur=cs.copy()
  for key in cs:
   smaller={n:t for n,t in cur.items() if n!=key}
   rr=query(v,smaller);calls+=1
   if rr['status']=='unsat':cur=smaller
  ans['one_irreducible_conflict']=list(cur)
  checks={}
  for key in cur:
   r=query(v,{n:t for n,t in cur.items() if n!=key});calls+=1
   assert r['status']=='sat'
   checks[key]=r['values']
  ans['witness_after_dropping_from_conflict']=checks
 allres[name]=ans
 return ans['status']
vars0='j e x y t h m q'
bounds=dict(J='(and (> j 0) (< j 1))',E='(> e 0)',JE='(< (+ j e) 1)',X1='(and (> x 0) (< x 1))',X2='(and (> y 0) (< y 1))',tail='(and (> t 0) (< t 1))',H='(and (> h 0) (< h 1))',extra='(>= m 0)',whole='(or (= q 0) (= q 1) (= q 2))')
ht104='(= (+ 45 j 20 j 29) 95)'
S='(+ 1 x q y (* 2 (+ j e)))'
close='(= (+ 24 (* 3 e) j t m) (+ 25 h))'
noJ='(= (+ 24 (* 3 e) t m) (+ 25 h))'
ratio=f'(= (+ 93 j {S}) (* 4 (+ 25 h)))'
base=dict(bounds,goods=close,ratio=ratio)
def branches():
 def test(name,d,expect):
  obs=solve(name,vars0,d,True);assert obs==expect,(name,obs)
 test('row4',dict(J='(< j 1)',E='(> e 0)',rule='(= (+ 15 j e) (* 4 (+ 4 e)))'),'unsat')
 test('row4_free_compound',dict(E='(> e 0)',compound='(< x 1)',rule='(= (+ 15 x) (* 4 (+ 4 e)))'),'unsat')
 test('aggregate',dict(base,HT104=ht104),'unsat')
 test('aggregate_bound',dict(base,bound='(<= j (/ 4 7))'),'unsat')
 test('aggregate_near',dict(base,near='(< j (+ (/ 4 7) (/ 1 100000)))'),'sat')
 test('aggregate_no_J',dict(base,goods=noJ,HT104=ht104),'sat')
 test('aggregate_no_J_quarter',dict(base,goods=noJ,HT104=ht104,quarter='(= e (/ 1 4))'),'unsat')
 test('aggregate_same_sign',dict(base,HT104=ht104,oneX='(= x y)'),'unsat')
 test('aggregate_independent',dict(base,HT104=ht104,ratio='(= (+ 93 j 6 x) (* 4 (+ 25 h)))'),'sat')
 test('aggregate_independent_quarter',dict(base,HT104=ht104,quarter='(= e (/ 1 4))',ratio='(= (+ 93 j 6 x) (* 4 (+ 25 h)))'),'unsat')
 test('aggregate_independent_seven',dict(base,HT104=ht104,quarter='(= e (/ 1 4))',ratio='(= (+ 93 j 7 x) (* 4 (+ 25 h)))'),'sat')
 test('aggregate_unclosed',dict(bounds,HT104=ht104,ratio=ratio),'sat')
 test('aggregate_mark_only',dict(bounds,HT104=ht104,ratio='(= (+ 93 j 6 x) (* 4 (+ 25 h)))'),'sat')
 test('aggregate_omitted',dict(base,HT104=ht104,quarter='(= e (/ 1 4))',ratio=f'(= (+ 93 j {S} 1) (* 4 (+ 25 h)))'),'unsat')
 test('aggregate_omitted_more',dict(base,HT104=ht104,quarter='(= e (/ 1 4))',ratio=f'(= (+ 93 j {S} 1.01) (* 4 (+ 25 h)))'),'sat')
def shape():
 cols='second_KI second_goods schedule conversion scope direction result id'.split()
 rows=[]
 for q,wrap,fn,D,scope,orient in itertools.product([0,1,2],['EJ','E'],['proportional','affine','concave','increasing'],['rank','identity'],['rows','subtotal','bounded','both'],['short','over']):
  # G = expected *308. Compare readings without assuming any translation.
  cs=dict(bounds,HT104=ht104,quarter='(= e (/ 1 4))',choice=f'(= q {q})')
  if scope!='rows':cs.update(sumM=close if wrap=='EJ' else noJ)
  if scope in ('bounded','both'):cs.update(ceiling='(<= (+ j h) 1)')
  if scope=='both':cs.update(sumK=f'(>= {S} 6)')
  kk=['(+ 1 x)','(+ q y)','(+ j e)','(+ j e)']
  mm=['(+ 8 e)','(+ 8 e j)' if wrap=='EJ' else '(+ 8 e)','(+ 4 t)','(+ 4 e)']
  for i in range(4):
   u=i+1
   cs[f'K{u}']=f'(= k{u} {kk[i]})'
   cs[f'D{u}']=f'(> d{u} 0)' if D=='rank' else f'(= d{u} k{u})'
   op='+' if orient=='short' else '-'
   cs[f'F{u}']=f'(= f{u} ({op} {mm[i]} d{u}))'
   if D=='rank':
    for v in range(1,u):
     cs[f'order{u}{v}']=f'(and (= (< k{u} k{v}) (< d{u} d{v})) (= (= k{u} k{v}) (= d{u} d{v})))'
  cs['positive']='(> f4 0)'
  cs['increasing']='(and (< f4 f3) (< f3 f1) (< f1 f2))'
  if fn!='increasing':
   op='>=' if fn=='concave' else '='
   cs['early']=f'({op} (* 15 (- f3 f4)) (- f1 f3))'
   cs['late']=f'({op} (- f1 f3) (* 30 (- f2 f1)))'
  if fn=='proportional':cs['origin']='(= f4 (* 15 (- f3 f4)))'
  name='_'.join(map(str,['fit',q,wrap,fn,D,scope,orient]))
  obs=solve(name,vars0+' k1 k2 k3 k4 d1 d2 d3 d4 f1 f2 f3 f4',cs)
  rows.append([q,wrap,fn,D,scope,orient,obs,name])
 with (here/'matrix.csv').open('w') as f:
  w=csv.writer(f);w.writerow(cols);w.writerows(rows)
 for r in rows:
  if r[3]=='rank' and r[4] in ['rows','bounded'] and r[-2]=='sat': print(*r[:-2])
def checks():
 def test(name,vs,cs,expect):
  r=solve(name,vs,cs,True);assert r==expect,(name,r)
 for key,claim in [('low_q','(<= q 1)'),('shared','(or (<= x t) (<= y t))')]:
  test('aggregate_'+key,vars0,dict(base,challenge=claim),'unsat')
 # q=2, common X, possible continuation of a.5, the X amount cannot be larger than the entire tail.
 for wrap,g in [('EJ',close),('E',noJ)]:
  parts=dict(bounds,HT104=ht104,E_quarter='(= e (/ 1 4))',goods=g,H_cap='(<= (+ j h) 1)',sumK=f'(>= {S} 6)',common='(and (= x y) (<= x t))')
  test('common_'+wrap,vars0,parts,'sat' if wrap=='E' else 'unsat')
  test('common_escape_'+wrap,vars0,dict(parts,other='(not (and (= x (/ 3 4)) (= h (/ 1 2)) (= q 2) (= m 0) (= t x)))'),'unsat')
 def signed(v,nums,total):
  c={s:f'(or (= {s} 0) (= {s} 1) (= {s} (- 1)))' for s in v}
  c['closure']='(= (+ '+' '.join(f'(* {n} {s})' for s,n in zip(v,nums))+f') {total})'
  return c
 for tag,xs,n,allowed in [('HT1',[70,52,109,105],197,0),('HT94a',[62,20,7,18,4],110,0),('HT119',[34,68,13,10,7,7,10,2,8],160,0),('HT88',[1]*6,6,1),('HT117a',[1]*10,10,1),('HT89',[23,22,24,13,5],87,1)]:
  v='abcdefghijkl'[:len(xs)];cs=signed(v,xs,n)
  test(tag,' '.join(v),cs,'sat' if allowed else 'unsat')
  if allowed:test(tag+'_not_all',' '.join(v),dict(cs,challenge='(< (+ '+' '.join(v)+f') {len(v)})'),'unsat')
 test('HT118_HT100','r g d',dict(HT118='(= (+ d (* 15 r)) 0)',HT100='(= (+ g (* 2 r)) 6)',options='(or (= d 5) (= d 6))',gap='(and (>= g 4) (< g 5))'),'unsat')
 test('HT118_HT100_free','r g d',dict(HT118='(= (+ d (* 15 r)) 0)',HT100='(= (+ g (* 2 r)) 6)',options='(or (= d 5) (= d 6))'),'sat')
 c=dict(ten='(and (>= t 10) (< t 20))',proper='(and (> j 0) (< j 1))')
 for s in 'abc':c['choose_'+s]=f'(or (= {s} 1) (= {s} (- 1)))'
 c['equal']='(= (+ 6 (ite (= a 1) t (- t)) (ite (= b 1) (+ 9 j) (- (+ 9 j))) (* 6 c)) 0)'
 test('HT24_equal','a b c t j',c,'unsat')
 test('HT24_hidden_ten','a b c t j',dict(c,equal=c['equal'].replace('(+ 6 (ite','(+ 16 (ite')),'sat')
def mapping():
 import re
 with (here.parent/'names/shapes.tsv').open() as f:
  rows=list(csv.DictReader(f,delimiter='\t'))
 for size in [3,4,6]:
  words='SE-TO-I-JA DA-I-PI-TA I-TA-JA PA-I-TO SU-KI-RI-TA KI-DA-RO'.split()[:size]
  index={tuple(ord(x) for x in r['glyphs']) for r in rows if size!=3 or re.sub(r'(?<=\d)[ab]$','',r['id']) not in ('HT97','HT120')}
  signs=sorted(set('-'.join(words).split('-')));v=' '.join(signs)
  c={'distinct':'(and '+' '.join(f'(not (= {a} {b}))' for a,b in itertools.combinations(signs,2))+')'}
  for w in words:
   chars=w.split('-')
   c[w]='(or '+' '.join('(and '+' '.join(f'(= {a} {i})' for a,i in zip(chars,t))+')' for t in sorted(index) if len(chars)==len(t) and len(t)==len(set(t)))+')'
  maps=[]
  for it in range(3):
   label=f'chart_{size}_{it}'
   obs=solve(label,v,c)
   if obs=='unsat':break
   vals=allres[label]['values'];maps.append(vals)
   c[f'block{it}']='(not (and '+' '.join(f'(= {s} {vals[s]})' for s in signs)+'))'
  assert obs=='unsat' and len(maps)==(2 if size==6 else 1)
  lookup={ord(g):q for r in rows for g,q in zip(r['glyphs'],r['signs'].split())}
  print('SMT',size,[{s:lookup[int(i)] for s,i in m.items()} for m in maps])
if __name__=='__main__':
 branches();shape();checks();mapping()
 from collections import Counter
 print('Z3',version,Counter(o['status'] for o in allres.values()),'including internal tests',calls)
 (here/'results.json').write_text(json.dumps(dict(z3=version,n_queries=calls,results=allres),indent=2)+'\n')
