"""Re-run all finite tests offline using Python's standard library."""
from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
(ROOT/'results').mkdir(exist_ok=True)
p=subprocess.run([sys.executable,str(ROOT/'code/analyze.py')],text=True,capture_output=True)
(ROOT/'results/reproduction_log.txt').write_text(p.stdout+p.stderr)
if p.returncode:print(p.stderr);raise SystemExit(p.returncode)
t=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-v'],text=True,capture_output=True)
(ROOT/'results/tests.txt').write_text(t.stdout+t.stderr)
print(p.stdout);print(t.stdout+t.stderr)
raise SystemExit(t.returncode)
