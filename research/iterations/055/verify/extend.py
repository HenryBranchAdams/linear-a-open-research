"""Alternative digitisations, same tablets. Input addresses and provenance in REPORT.md."""
import sys,csv,json,hashlib
from ending import *
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def collect(folder):
 # Only store statistical features and comparison results from public secondary indices.
 records={}
 for tag,code in [('lb','KN'),('lb2','Knossos')]:
  lex=folder/(tag+'_lexicon.tsv');slots=folder/(tag+'_name_slots.tsv')
  B=sorted({r['word'] for r in read(lex) if code in r['sites'].split(',') and r['word'].count('-')>=2 and set(r['word'].split('-'))<=set(V)})
  nm={r['word'] for r in read(slots)}
  x={'n':len(B),'n_ro':sum(w.endswith('-ro') for w in B),'ro_in_slots':sum(w.endswith('-ro') and w in nm for w in B),
    'source_digest_trim_newlines':{p.name:hashlib.sha256(p.read_bytes().rstrip(b'\n')).hexdigest() for p in [lex,slots]}}
  for desc,source in [('primary',a),('broad',wider())]:
   links=pairs(source,B);ss=summarize(links)
   x[desc]={k:ss[k] for k in ('obs','two','single','matched','n_stems','n_links')}
   x[desc]['in_slots']=[s+'-ro' for s in ss['matched'] if s+'-ro' in nm]
   x[desc]['targets']=[[w,split(w)[0]+'-ro' in B,split(w)[0]+'-to' in B] for w in source if split(w)[1] in ('re','ru')]
   x[desc]['coverage']={w:[t for h,s,t in links if h+'-'+s==w] for w in source if split(w)[1] in ('re','ru')}
  records[tag]=x
 return records
if __name__=='__main__':
 f=here/'expanded.json'
 if len(sys.argv)>1:
  res=collect(Path(sys.argv[1]));f.write_text(json.dumps(res,indent=2)+'\n')
 else:res=json.loads(f.read_text())
 for tag,x in res.items():
  print(tag,x['n'],x['n_ro'],x['ro_in_slots'])
  for n in ('primary','broad'): print(n,x[n]['obs'],x[n]['matched'],x[n]['two'][:3],x[n]['in_slots'])
  print([r for r in x['primary']['targets'] if r[2]])
  print(x['primary']['coverage'])
