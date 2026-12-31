"""Run the B forecast, solver and A transfer, optionally validating the B corpus export."""
from pathlib import Path
import sys
import a_score
import study

if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit("Use python3 -B check.py [path to damos-corpus.json]")
    study.check(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
    a_score.check()
