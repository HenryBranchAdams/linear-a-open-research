"""Check coprime pools and a worked two-column countermodel."""
from fractions import Fraction as F
from math import gcd
for n,v,p,q in [
 (97,355,(1,4,0),(0,39,2)), (97,335,(1,4,0),(0,17,1)),
 (99,355,(3,16,0),(0,26,1)), (99,335,(3,16,0),(1,28,1))]:
    def synth(coeff):
        a,b,c=coeff
        N=87*a+n*b+v*c
        assert N==55*a+105*b+199*c
        return N
    assert gcd(synth(p),synth(q))==1
    print(n,v,p,q,synth(p),synth(q))
B=D=F(1,6)
for n,x,y,a,b in [(87,F(11,4),F(9,4),12,21),
                  (97,F(21,4),2+2*D,92,15),
                  (355,F(39,4)+B,10+B,2,133),
                  (11,2*D,2*D,1,5)]:
    assert F(n+a,36)==x and F(n+b,48)==y
for n,x,a in [(10,F(1,2),5),(4,B,1),(28,F(9,5),26),(38,F(9,5),16)]:
    assert F(n+a,36)==x*F(5,6)
print('Verified')
