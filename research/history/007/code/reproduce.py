"""Rebuild the frozen research dataset, analysis and tests. No network required."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--render',action='store_true',help='Also regenerate the presentation (requires mistune).')
    args=parser.parse_args()
    log=[]
    for script in ('build_data.py','analyze.py'):
        p=subprocess.run([sys.executable,str(ROOT/'code'/script)],cwd=ROOT,text=True,capture_output=True)
        log.append(p.stdout+p.stderr)
        if p.returncode:raise SystemExit(p.stdout+p.stderr)
    p=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-v'],cwd=ROOT,text=True,capture_output=True)
    (ROOT/'results/tests.txt').write_text(p.stdout+p.stderr)
    if p.returncode:raise SystemExit(p.stdout+p.stderr)
    if args.render:
        if importlib.util.find_spec('mistune') is None:raise SystemExit('Core analysis passed. Install mistune to regenerate HTML, or use the included report.')
        p=subprocess.run([sys.executable,str(ROOT/'code/build_report.py')],cwd=ROOT,text=True,capture_output=True)
        log.append(p.stdout+p.stderr)
        if p.returncode:raise SystemExit(p.stdout+p.stderr)
    log.append('Data and analytical outputs regenerated; software tests passed. This is not a validation of a decipherment.\n')
    (ROOT/'results/reproduction_log.txt').write_text('\n'.join(log))
    print(log[-1])
if __name__=='__main__':main()
