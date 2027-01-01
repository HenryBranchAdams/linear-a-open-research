"""Single replay of the KH alignment challenges and Archanes control."""
from pathlib import Path
import subprocess
import sys


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Retain assertions")
    root = Path(__file__).resolve().parent
    for name in ("check_edges","thickness","scale","cross","faces","ark4","ark_margin","referent"):
        subprocess.run([sys.executable,"-B",str(root/(name+".py"))],check=True)
    print("Khania and Archanes physical challenges replayed")
