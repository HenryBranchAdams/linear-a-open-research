"""What does arbitrary discretization cost? Fix D at 1/6, Z = E, L parent free."""
from fractions import Fraction as Q
from pathlib import Path
import runpy,json
r=next((a for a in Path(__file__).resolve().parents if (a/'corpus/discovery_snapshot.json').exists()),Path('recovered/Linear_A_Research_Current'))
m=runpy.run_path(str(r/'iterations/045/fractions/fraction_constraint_audit.py'))
out={}
for i in range(9,81):
 a=Q(1,i);l=Q(1,8)-a
 h=a+Q(1,4)
 x={**m['FIXED'],'A':a,'H':h,**{'L'+str(k):2*l/k for k in [2,3,4,6]}}
 bad=[v for v in m['violations'](x,True)if v['constraint']!='L_series']
 assert 17+Q(13,8)+a+l+Q(5,4)==20 and 24+Q(5,4)+a==25+h
 if not bad:out[str(a)]=dict(H=str(h),L2=str(l))
print(json.dumps(dict(tested=72,passed=len(out),examples=out),indent=1))
