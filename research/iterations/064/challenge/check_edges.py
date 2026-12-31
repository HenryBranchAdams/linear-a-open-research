"""Replay all KH 22 edge and registration studies in isolated interpreters."""
from pathlib import Path
import subprocess
import sys


def main():
    if not __debug__:
        raise RuntimeError("Keep Python assertions enabled")
    here = Path(__file__).resolve().parent
    for script in ("edges","reverse","photos","chord","known","rivals","registration"):
        subprocess.run([sys.executable,"-B",str(here/f"{script}.py")], check=True)
    print("KH 22 geometry and registration checks passed")


if __name__=="__main__":
    main()
