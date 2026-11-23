#!/usr/bin/env python3
"""Regenerate campaign analyses in dependency order; Python standard library."""
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
scripts=['quantitative_events.py','account_scope.py','entity_identity.py',
         'ti_morphology.py','ritual_alternative.py','arithmetic_nulls.py','sara_baskets.py']
if __name__=='__main__':
    for name in scripts:
        print('Running '+name,flush=True)
        r=subprocess.run([sys.executable,str(ROOT/'code'/name)],cwd=ROOT,capture_output=True,text=True)
        log=ROOT/'results'/('reproduce_'+name.removesuffix('.py')+'.log')
        log.write_text(r.stdout+r.stderr)
        if r.returncode:
            print(r.stdout+r.stderr);raise SystemExit(r.returncode)
    print('All campaign analyses regenerated. Run code/validate_campaign.py for independent checks.')
