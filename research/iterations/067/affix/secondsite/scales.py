"""Reconstruct original amounts and scales, including a one-charge hypothesis."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json


def possibilities():
    # C065/contra/SCALES.md universe plus lower 16, single postings.
    for tag,j,e,f in [('JE',Q(1,2),Q(1,4),Q(1,8)),('EJ',Q(1,4),Q(1,2),Q(3,8))]:
        rest=[20,6,1+j,3]
        for loss,twos in product((0,10),range(3)):
            # high 93b total. H cancels. twos = *number omitted*.
            plain_total=159+4*j+e+f-loss-2*twos
            for carry in product([0,1],repeat=4):
                marked=31+j+e-loss+sum(z*u for z,u in zip(rest,carry))
                q=1+(165-plain_total)/marked
                assert plain_total-marked+marked*q==165
                for d,w in product([0,1],repeat=2):
                    trailing=[10*d,3,10*w,5]
                    for c in product(*(range(2) if v else [0] for v in trailing)):
                        inherited=sum(v*u for v,u in zip(trailing,c))
                        plain=976+sum(trailing)-inherited
                        for b in [1,2]:
                            gross=plain+(33*b+inherited)*q
                            for target in [1060,1070]:
                                t=(target-gross)/q
                                if not 0<=t<1: continue
                                assert plain+(33*b+inherited+t)*q==target
                                # A genuine single duplicate of the exact second
                                # amount requires t=0. A retained t is stress only.
                                k=66*(33+t)/(66+t) if b==2 else None
                                yield dict(chart=tag,first93=26-loss,omit=twos,
                                          extra93=carry,extra102=c,d=d,w=w,
                                          scale=str(q),charges=b,total=target,
                                          tail=str(t),people=None if k is None else str(k),
                                          exact=t==0)


def run():
    rows=list(possibilities())
    grouped={}
    for anchor,b in product([26,16],[2,1]):
        xs=[r for r in rows if r['first93']==anchor and r['charges']==b]
        both=[r for r in xs if r['d']+r['w']==2]
        grouped[f'{anchor}_{b}']=dict(n=len(xs),exact=sum(r['exact'] for r in xs),
                        both=len(both),full=sum(r['omit']==0 for r in xs),
                        examples=xs[:1]+[r for r in xs if r['exact']][:1])
        if b==2:
            assert all((Q(r['people']).denominator==1)==r['exact'] for r in xs)
    assert grouped['26_2']['n']==210 and grouped['26_1']['n']==0
    # Deliberately free positive fractions on the low branch. This is
    # a countermodel in the original variables with an exact duplicate.
    q=Q(56,33)
    j=Q(1,4)
    f=Q(1,32)
    e=(37-3*j-f)/q-21-j
    assert 0<f<e<j and j+e<1
    assert 128+3*j+f+(21+j+e)*q==165
    assert 976+28+33*q==1060
    # Why two classifications of the twos alone cannot save the single
    # charge under the 26 branch, even without an additive JE rule.
    margins={}
    for removed in range(3):
        upper=Q(37+2*removed,31)
        margins[str(removed)]=dict(upper=str(upper),one=str(84-61*upper),
                generous_tail=str(84-62*upper))
        assert 84>62*upper
    return dict(conversion_tests=grouped,upper_rate_and_missing_lower_bounds=margins,
           single_at_16=dict(scale=str(q),J=str(j),E=str(e),F=str(f)))


if __name__=='__main__':
    print(json.dumps(run(),indent=1))
