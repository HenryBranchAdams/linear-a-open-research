"""Evaluate portable SMT-LIB via a Z3 shared library. Independently check every SAT witness."""
import ctypes as c,ctypes.util,sys,os,re
from pathlib import Path
from fractions import Fraction as Q
from functools import reduce
import operator
try:
 import z3
 so=next((Path(z3.__file__).resolve().parent/'lib').glob('libz3.*'))
except (ImportError,StopIteration): so=None
lib=c.CDLL(os.getenv('Z3_LIB') or (str(so) if so else c.util.find_library('z3') or 'libz3.so.4'))
p,s=c.c_void_p,c.c_char_p
for f,t,a in [('Z3_get_full_version',s,[]),('Z3_mk_config',p,[]),('Z3_mk_context',p,[p]),('Z3_eval_smtlib2_string',s,[p,s]),('Z3_del_context',None,[p]),('Z3_del_config',None,[p])]:
 g=getattr(lib,f);g.argtypes=a;g.restype=t
version=lib.Z3_get_full_version().decode()
def read(expr):
 it=iter(re.findall(r'[^\s()]+|[()]',expr))
 def nested(a):
  if a!='(':return a
  row=[]
  for b in it:
   if b==')':return row
   row.append(nested(b))
  raise ValueError('unbalanced')
 y=nested(next(it));assert next(it,None)==None
 return y
ops={'+':lambda *xs:sum(xs),'-':lambda a,*r:a-sum(r) if r else -a,'*':lambda *xs:reduce(operator.mul,xs),'/':operator.truediv,'>':operator.gt,'<':operator.lt,'=':operator.eq,'<=':operator.le,'>=':operator.ge,'and':lambda *xs:all(xs),'or':lambda *xs:any(xs),'not':operator.not_,'=>':lambda a,b:(not a) or b,'ite':lambda a,b,c:b if a else c}
def ev(t,d):
 if type(t)==str:return d[t] if t in d else Q(t)
 return ops[t[0]](*(ev(a,d) for a in t[1:]))
def query(v,cx,path=None):
 start='(set-option :produce-models true)\n(set-logic QF_LRA)\n'+''.join(f'(declare-const {x} Real)\n' for x in v.split())
 data=start+''.join(f'; {n}\n(assert {t})\n' for n,t in cx.items())+'(check-sat)\n'
 cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
 def run(x):return lib.Z3_eval_smtlib2_string(ctx,x.encode()).decode().strip()
 try:
  status=run(data);assert status in ('sat','unsat'),status
  res=dict(status=status)
  if status=='sat':
   get=f'(get-value ({v}))\n';data+=get
   d={name:ev(t,{}) for name,t in read(run(get))}
   for n,expr in cx.items():assert ev(read(expr),d) is True,(n,expr,d)
   res['values']={k:str(q) for k,q in d.items()}
  if path:path.write_text(data)
  return res
 finally:lib.Z3_del_context(ctx)
