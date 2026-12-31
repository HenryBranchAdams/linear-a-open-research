"""Exploratory conditional tests of a published drawing and two published dimensions.
This is not a capacity measurement and uses no assigned Linear A unit as a scale.
"""
import csv, math, json
from pathlib import Path
from itertools import product
from collections import defaultdict
P=Path(__file__).resolve().parent
def run():
    rows=defaultdict(list)
    for row in csv.DictReader((P/'PROFILE.csv').read_text().splitlines()):
        r={k:int(v) for k,v in row.items()}
        rows[r['threshold']].append(r)
        assert r['left_outline']<355<400<r['wall_inside']<=r['wall_outside']
    assert set(rows)=={90,128,165}
    for g in rows.values(): assert [r['y'] for r in g]==list(range(224,446))
    def profile(h, threshold=128, height_px=230, start=224, stop=446, bias=0):
        def axis(r): return 387.5-3*(r['y']-224)/(446-224)
        g=[r for r in rows[threshold] if start<=r['y']<stop]
        scale=h/height_px
        def L(radii): return math.pi*math.fsum(x*x for x in radii)*scale**3/1000
        ri=[r['wall_inside']-axis(r)-.5+bias for r in g]
        ro=[r['wall_outside']-axis(r)+.5 for r in g]
        rl=[axis(r)-r['left_outline']+.5 for r in g]
        left_countermodel=[l-(o-i) for i,o,l in zip(ri,ro,rl)]
        return {'inside_L':L(ri),'left_exterior_minus_right_wall_countermodel_L':L(left_countermodel),'outside_same_rows_L':L(ro),'max_outer_section_diameter_cm':2*max(ro)*scale,
                'max_outer_left_reflected_cm':2*max(rl)*scale,'outer_right_width_fixed_to_85_cm_inside_L':L(ri)*(85/(2*max(ro)*scale))**2,
                'height_scale_cm_per_px':scale,'n_rows':len(g)}
    # Conditional benchmark suggested by the Younger commentary, not a measurement.
    target=32*28.8
    out={'scope':'Exploratory sensitivity. Plate and text are dependent. No new physical measurement.',
         'benchmark_L':target}
    for h in (150,170):
        v=profile(h)
        sweep=[profile(h,t,hpx,st,en,bias)['inside_L'] for t,hpx,st,en,bias in product(rows,(228,230,232),(224,225,226),(444,445,446),(-1,0,1))]
        out[str(h)]={**v,'variants':len(sweep),'inside_L_sensitivity':[min(sweep),max(sweep)],
            'cylinder_if_85_cm_L':math.pi*(85/2)**2*h/1000,
            'cylinder_min_diameter_for_921_6_L_cm':2*math.sqrt(1000*target/(math.pi*h)),
            'cylinder_min_diameter_for_1000_L_cm':2*math.sqrt(1000000/(math.pi*h)),
            'same_height_horizontal_expansion_factor_to_fit_benchmark':math.sqrt(target/v['inside_L']),
            'volume_per_written_item_if_full':{str(i):v['inside_L']/i for i in (21,22,31,32)}}
    out['uniform_height_cm_to_fit_benchmark']=150*(target/out['150']['inside_L'])**(1/3)
    return out
if __name__=='__main__':
    r=run()
    txt=json.dumps(r,indent=2)+'\n'
    (P/'ZA_VOLUME_RESULTS.json').write_text(txt)
    print(txt)
