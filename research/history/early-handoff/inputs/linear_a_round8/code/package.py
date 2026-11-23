"""Package the note, then verify the calculations from an extracted copy."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,zipfile
ROOT=Path(__file__).resolve().parents[1]
ZIP=ROOT.parent/'linear_a_round8_bundle.zip'
def files():
 return sorted(p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc')
def write_zip():
 manifest={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files() if p.name!='manifest.json'}
 (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 with zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED) as z:
  for p in files():z.write(p,ROOT.name+'/'+str(p.relative_to(ROOT)))
def main():
 tracked=['anchor_specificity.json','site_confound.json','prediction_ledger.json','summary.json','claim_ledger.csv']
 before={f:(ROOT/'results'/f).read_bytes() for f in tracked}
 write_zip()
 with tempfile.TemporaryDirectory(prefix='lineara8_reproduce_') as tmp:
  with zipfile.ZipFile(ZIP) as z:z.extractall(tmp)
  root=Path(tmp)/ROOT.name
  for args in [['code/build_data.py'],['code/analyze.py'],['-m','unittest','discover','-s','tests','-v'],['code/build_report.py']]:
   proc=subprocess.run([sys.executable]+args,cwd=root,text=True,capture_output=True,timeout=25)
   if proc.returncode:raise RuntimeError(proc.stdout+proc.stderr)
  checks={f:(root/'results'/f).read_bytes()==before[f] for f in tracked}
  checks['research/REPORT.md']=(root/'research/REPORT.md').read_bytes()==(ROOT/'research/REPORT.md').read_bytes()
  checks['research/report.html']=(root/'research/report.html').read_bytes()==(ROOT/'research/report.html').read_bytes()
  if not all(checks.values()):raise AssertionError(checks)
 (ROOT/'results/reproduction_check.json').write_text(json.dumps({'extracted_zip_reproduces':checks,'passed':True},indent=2)+'\n')
 write_zip()
 with zipfile.ZipFile(ZIP) as z:
  assert z.testzip() is None
  assert not any('font' in n.lower() and n.lower().endswith(('.ttf','.otf','.woff','.woff2')) for n in z.namelist())
 print(json.dumps({'zip':str(ZIP),'bytes':ZIP.stat().st_size,'files':len(files()),'reproduced':checks},indent=2))
if __name__=='__main__':main()
