from nodule import *
import numpy as np
def mode(seq):
 c=Counter(seq);return min(c,key=lambda k:(-c[k],k)) if c else None
data=list(rows())
admit=['KA','KU','SI','RO','I','TA','*301','ZE']; special=['*301','ZE'];elite=['13','9','45','99']
pool=[r for r in data if r['id']>=1031 and r['AT'] and r['sign'] in admit]
foreign=lambda r: bool(re.search('flor|pigori',r['source'],re.I))
tr=[r for r in pool if not foreign(r)];te=[r for r in pool if foreign(r) and r['id'] not in [1558,1559]]
def score(seq,cat):
 pr=[]
 for t in seq:
  x=t['sign'];y=t[cat]; same=x in special;est=y in (elite if cat=='AT' else ['110','134','85','99'])
  sel=lambda f,s,g:mode(a[g] for a in tr if a[f]==s)
  pr.append([t['id'],x,y,same,est,same==est,sel('sign',x,cat),sel(cat,y,'sign')])
 y0=mode(t[cat] for t in tr);x0=mode(t['sign'] for t in tr)
 return dict(rows=pr,n=len(pr),binary=sum(row[5] for row in pr),table=[[sum(row[3]==i and row[4]==j for row in pr)for j in (0,1)] for i in (0,1)],forward_default=sum(r[2]==y0 for r in pr),forward_sign=sum(r[2]==r[6] for r in pr),reverse_default=sum(r[1]==x0 for r in pr),reverse_seal=sum(r[1]==r[7] for r in pr))
g=np.random.default_rng(119327)
def balance(seq,kind):
 ats=sorted({r[kind] for r in seq if r[kind]});n=Counter((r[kind],r['sign']) for r in seq)
 con={a:[n[(a,k)] for k in admit[:4]] for a in ats if any(n[(a,k)]for k in admit[:4])}
 V=np.array(list(con.values()));D=[]
 for i,j in itertools.combinations(range(4),2):
  u=V[:,i];v=V[:,j];w=u+v;w=w[w>0]
  delta=int(abs(u-v).sum()); sim=g.multivariate_hypergeometric(w,int(u.sum()),size=10000)
  p=(1+int((np.abs(2*sim-w).sum(axis=1)>=delta).sum()))/10001
  D.append([admit[i],admit[j],int(u.sum()),int(v.sum()),delta,int(np.minimum(u,v).sum()),round(p,5)])
 return dict(ledger=con,indices=admit[:4],pairs=D,matching_costs=[D[i][4]+D[-1-i][4] for i in range(3)])
def perm(seq):
 # Re-select best two signs and four devices by maximum excess joint mass after permutation.
 sg=admit+['TE'];at=sorted(set(x['AT'] for x in seq));u=np.array([sg.index(x['sign']) for x in seq]);v=np.array([at.index(x['AT']) for x in seq])
 n=len(u); marg=np.bincount(v);ix,iy=np.array(list(itertools.combinations(range(len(sg)),2))).T;mu=np.bincount(u)
 def fit(w):
  t=np.bincount(w*len(at)+v,minlength=len(sg)*len(at)).reshape(len(sg),len(at))
  ex=n*t-mu[:,None]*marg
  z=ex[ix]+ex[iy];b=np.partition(z,-4,axis=1)[:,-4:].sum(axis=1);win=np.argmax(b)
  rank=np.argsort(z[win])[::-1][:4];j=int(np.where((ix==6)&(iy==7))[0][0])
  return int(b[win]),[sg[ix[win]],sg[iy[win]]],[at[k] for k in rank],int(b[j]),int(z[j,[at.index(k) for k in elite if k in at]].sum())
 obs=fit(u);sims=np.array([fit(g.permutation(u))[0]for _ in range(3999)])
 return dict(n=n,sign_pairs=len(ix),devices=len(at),fit=obs,tail_max=(int(sum(sims>=obs[0]))+1)/4000,tail_named_vs_max=(int(sum(sims>=obs[-1]))+1)/4000)
train=[r for r in data if r['id']>=1031 and r['AT'] and r['sign'] in admit+['TE'] and not foreign(r)]
lookup={k:mode(t['CMS'] for t in train if t['AT']==k) for k in set(r['AT']for r in train)}
stable=[r for r in pool if r['AT'] in lookup and r['CMS']==lookup[r['AT']]]
block=lambda s:list({r['block']:r for r in s}.values())
eligible={k for k in lookup if all(any(r['AT']==k and r['sign']==s for r in tr)for s in ['SI','KA'])}
out=dict(joined=len(data),missing=sorted(set(k for k in d if k.startswith('HTWa'))-set('HTWa'+str(t['id']) for t in data)),training=score(tr,'AT'),test=score(te,'AT'),testCMS=score(te,'CMS'),coincidence=dict(types=sorted(eligible),nTypes=len(lookup),n=sum(r['AT'] in eligible for r in tr),total=len(tr),double=[[r['id'],r['sign'],r['AT'],r['CMS']] for r in data if r['id']<1031]),balance={name:balance(v,kind)for name,v,kind in [('AT',pool,'AT'),('CMS',pool,'CMS'),('stable',stable,'AT'),('without125',[r for r in pool if r['AT']!='125'],'AT'),('blocks',block(pool),'AT')]},selection={name:perm(v) for name,v in [('train',train),('drop13and125',[r for r in train if r['AT'] not in ('13','125')]),('block',block(train))]})
if __name__=='__main__':
 for k in ['training','test','testCMS']:print(k,{z:v for z,v in out[k].items() if z!='rows'})
 print('coincidence',str(out['coincidence'])[:140]);print(out['selection'])
 for k,v in out['balance'].items():print(k,v['pairs'][0],v['pairs'][-1],v['matching_costs'])
 print(out['balance']['AT']['ledger'])
 (here/'nodule_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
 (here/'nodule_joins.json').write_text(json.dumps([{k:v for k,v in r.items() if k!='source'}for r in data],indent=1)+'\n')
