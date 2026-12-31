"""Post hoc tests of a literal midpoint. Coordinates are hand-picked on published scans.
The original source pixels, facsimile and traced interpretation are dependent.
"""
from itertools import product
from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
# For the locations see inspect_za.py. Each point is x to right and y down in named view.
# upper unit centre, proposed second unit centre, first DI leading edge,
# first DI stem at top/bottom, second DI stem at top/bottom
observations={
  'photoZA':[(285,104),(272,174),(317,76),(358,89),(304,325),(535,130),(488,345)],
  'facZA':[(184,133),(177,210),(224,105),(273,118),(237,391),(485,184),(453,391)],
  'briceZA':[(233,165),(218,239),(274,137),(322,158),(245,426),(517,251),(459,478)]
}
def slope(a,b):
    return (b[0]-a[0])/(b[1]-a[1])
def report():
    rows={}
    for name,(u,l,lead,ft,fb,st,sb) in observations.items():
        target={}
        for label,s in [('page_vertical',0),('first_DI',slope(ft,fb)),('second_DI',slope(st,sb))]:
            slot=lambda pt: pt[0]+(l[1]-pt[1])*s
            U,L,D=map(slot,[u,l,lead])
            assert U<D
            def frac(u,l,d):return (l-u)/(d-u)
            def span(h):
                cases=[frac(U+i,L+j,D+k) for i,j,k in product((-h,h),repeat=3)]
                return [min(cases),max(cases)]
            # Independent horizontal offsets after projection, not a statistical interval.
            target[label]={'x_per_y':s,'projected_x':[U,L,D],'fraction_of_gap':frac(U,L,D),
                           'offset_2px':span(2),'offset_4px':span(4)}
        rows[name]=target
    return {'points':observations,'results':rows}
if __name__=='__main__':
    d=report()
    (BASE/'ZA_SPACING.json').write_text(json.dumps(d,indent=2)+'\n')
    for k,v in d['results'].items():
        for a,b in v.items():print(k,a,round(b['fraction_of_gap'],3),round(b['offset_2px'][1],3),round(b['offset_4px'][1],3))
