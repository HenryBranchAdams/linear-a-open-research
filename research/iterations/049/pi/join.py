import pathlib,json,csv,collections,itertools,math
import scipy.stats as st
p=pathlib.Path(__file__).resolve().parent
load=lambda n:json.load((p/n).open())
l,cc=load('key.json');m=load('../internal/blind.json')
o=list(csv.DictReader((p/'../material/outcomes.csv').open()))
d={x['id']:x for x in o if x['frame'] in ['catalogue','supplement']}
def nearest(x,z,g=False):
 return min(z,key=lambda y: ((x['group']!=y['group']) if g else False,abs(y['size']-x['size']),abs(y['breaks']-x['breaks']),y['code']))['target']
def predict(x,z):
 if not z:return [None]*3
 return [int(sum(v['target'] for v in z)>len(z)/2),nearest(x,z),nearest(x,z,True)]
res={'included':len(d),'joins':len(set(d)&set(l.values())),'material_missing_text':sorted(set(d)-set(l.values())),'text_missing_material':sorted(set(l.values())-set(d)),'tests':[]}
for f in load('../internal/masked_contrasts.json')['contrasts']:
 if f['id'] not in ['core_onset','middle_insertion','right_extension','shared_stem']:continue
 for field,target in [('surface','lateral'),('material','serpentine'),('plan','rectilinear')]:
  a=[]
  for g,(stg,ids) in enumerate(f['groups'].items()):
   for u in ids:
    k=l[u];v=d.get(k,{}).get(field,'')
    toks=m[u].split()
    assert stg in ' '.join(x for x in toks if x!='/')
    a.append(dict(id=k,code=u,site=k.split()[0],group=g,size=sum(x.isnumeric() for x in toks),breaks=toks.count('/'),target=int(v==target) if v else None))
  b=[x for x in a if x['target']!=None];tab=[[sum(x['group']==i and x['target']==j for x in b) for j in [0,1]]for i in [0,1]]
  for x in b:x['cv']=predict(x,[y for y in b if y['site']!=x['site']])
  pairs=[(x['id'],y['id'],y['target']-x['target'])for x,y in itertools.product(b,b) if x['group']==0 and y['group']==1 and x['site']==y['site']]
  out=dict(contrast=f['id'],field=field,positive=target,table=tab,exact_p=float(st.fisher_exact(tab)[1]),pairs=pairs,correct=sum(x['target']==x['group'] for x in b),eligible=len(b),cv_count=sum(x['cv'][0]!=None for x in b),cv_hits=[sum(x['target']==x['cv'][i] for x in b) for i in range(3)],rows=a)
  res['tests'].append(out)
prev=0
for i,q in enumerate(sorted(res['tests'],key=lambda x:x['exact_p'])):
 prev=max(prev,min(1,q['exact_p']*(12-i)));q['holm']=prev
if __name__=='__main__':
 print({k:v for k,v in res.items() if k!='tests'})
 for t in res['tests']:
  print(t['contrast'],t['field'],t['table'],round(t['exact_p'],4),t['cv_hits'],t['cv_count'],t['pairs'] if t['field']=='surface' else '')
  if t['field']=='surface':print([(a['id'],a['group'],a['target']) for a in t['rows']])
 (p/'join_results.json').write_text(json.dumps(res,indent=1,ensure_ascii=False)+'\n')
