"""Rebuild the package's bounded analyses offline; standard Python 3.10+ only."""
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
for script in ['build_index.py','critical_evidence.py','analyze.py']:
    subprocess.run([sys.executable,str(ROOT/'code'/script)],check=True,cwd=ROOT)
