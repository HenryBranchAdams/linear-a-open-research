"""Verify the C067 KH 9 / 16 transfer with no dependency on private images."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json
import inventory
import geometry
import models

HERE=Path(__file__).resolve().parent


def validate_continuous_bound():
    # KH 16 local crop at (100,151), origin (86,99), within visible clay.
    # |sin(theta)| <= 21/100, cos(theta) >= 97/100 for -12 to +5 degrees.
    # These relaxed bounds enclose the five sampling rotations.
    min_y=(52*Q(97,100)-14*Q(21,100))/Q(63,10)-3
    max_y=(52+14*Q(21,100))/Q(57,10)+3
    left_local=(55+Q(57,10)*min_y,55+Q(63,10)*max_y)
    assert left_local[0]>=80 and left_local[1]<=135
    # At every y in [80,135] the piecewise left drawing extends past x=459.
    curve=[(Q(y),Q(x)) for x,y in geometry.LEFT]
    for y in [80,135]+[y for y,x in curve if 80<=y<=135]:
        assert geometry.interpolate(curve,Q(y))>459
    minimum=(459-83)/Q(63,10)-(14+52*Q(21,100))/Q(57,10)
    assert minimum>55
    # The hypothesis X <= 50 with three more millimetres of slack still fails.
    assert minimum>50+3


def main():
    x=inventory.run()
    assert x==json.loads((HERE/'inventory.json').read_text())
    assert x['contrasts']['totals']==dict(A303=[2,14],A624=[10,14],A626=[1,10],A627=[0,1])
    assert x['grades']['all']==dict(n=17,visible=14,J=10,complete=9,
                      complete_J=7,both_if_exchangeable='45/91')
    assert x['grades']['first']['both_if_exchangeable']=='3/5'
    exposed={r['face']:(r['critical'],r['whole_entry']) for r in x['ledger']
             if r['family']=='A624' and r['face'] in ('KH9','KH16','KH33','KH38')}
    assert exposed=={'KH9':('J',False),'KH38':('J',False),'KH33':('?',False),'KH16':('?',False)}
    g=geometry.run()
    assert g==json.loads((HERE/'geometry.json').read_text())
    assert g['all']['n']==135 and g['integer_floor']==61
    # Consistency with the published five-hole comparator selection in C064
    # is discussed in the ledger, independent of this computational test.
    validate_continuous_bound()
    models.verify()
    print('KH transfer verified. 17 A624, 135 placements, continuous upper-corner check.')


if __name__=='__main__':
    main()
