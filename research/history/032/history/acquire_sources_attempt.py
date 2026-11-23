"""Optional acquisition only; retained analysis runs offline."""
import concurrent.futures,hashlib,json
from pathlib import Path
from urllib.parse import quote
import requests
ROOT=Path(__file__).resolve().parents[1]
URLS={
 'syme_2008.pdf':'https://www.archetai.gr/images/pdfs/efimeris/Publ_A.E._2008.pdf',
 'thomas_2020.pdf':'https://www.finnishsyntax.co.uk/wp-content/uploads/sites/3/2022/01/Reflections_on_Morphology_in_the_Language_of_the_Linear_A_Libation_Formula.pdf',
 'steele_book.pdf':'https://crewsproject.wordpress.com/wp-content/uploads/2023/10/steele-2023.pdf',
 'olivier_2013_excerpt.pdf':'https://assets.cambridge.org/97811070/26711/excerpt/9781107026711_excerpt.pdf',
 'facchetti_2002.pdf':'https://gredos.usal.es/bitstream/10366/133930/1/On_some_recent_attempts_to_identify_line.pdf',
}
for k in ['SY Za 2','SY Za 4','KO Za 1']:
 URLS[k.replace(' ','_')+'_sigla.html']='https://sigla.phis.me/document/'+quote(k)+'/index.html'
def get(kv):
 k,u=kv
 out={'filename':k,'url':u}
 try:
  r=requests.get(u,timeout=22); out.update(status=r.status_code,content_type=r.headers.get('Content-Type'),bytes=len(r.content))
  if r.status_code==200 and (not k.endswith('.pdf') or r.content.startswith(b'%PDF')):
   (ROOT/'sources'/k).write_bytes(r.content);out['sha256']=hashlib.sha256(r.content).hexdigest();out['retained']=True
 except Exception as e: out['error']=str(e)
 print(out,flush=True);return out
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex: results=list(ex.map(get,URLS.items()))
 (ROOT/'sources/acquisition.json').write_text(json.dumps(results,indent=2))
