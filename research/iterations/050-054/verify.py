from pathlib import Path
import subprocess,sys,json
from fractions import Fraction as F
from joint import solutions
from audit_models import join,docs
root=Path(__file__).resolve().parent
assert len(list(solutions()))==1342
assert len({t[4:7] for t in solutions()})==1307
r=list(join(docs['97_355_9']['pairs']))
assert len(r)==668
assert len({(x['B'],x['D'])for x in r if x['excess']>=0})==29
assert not any(x['ratio']==2 and x['excess']>=0 for x in r)
assert not any(x['D']==F(1,6) and x['excess']>=0 for x in r)
for script,output in [('challenge/audit.py','audit.json'),('challenge/compare.py','compare.json'),('ht16.py','ht16_results.txt'),('totals/scope.py','scope.txt'),('totals/sensitivity.py','sensitivity.txt')]:
 p=root/script
 got=subprocess.check_output([sys.executable,'-B',p.name],cwd=p.parent)
 assert got.strip()==(p.parent/output).read_bytes().strip(),script
print('Verified main constraints and team outputs')
