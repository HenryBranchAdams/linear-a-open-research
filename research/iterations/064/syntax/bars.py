"""C064. Approximate KH 11 shape transfer under fixed registrations.

All distances in effective millimetres. All per-pose shifts are fixed
before asking where the written amount could be. See CROSSBAR.md.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys

from pose import HERE, csv_text, placements, limits, slope_solutions
from spacing import sy

sys.path.insert(0, str(HERE.parents[1]/"061"))
from proof import Study  # noqa: E402

STROKES = {"B": [(374,632,399,631),(387,610,384,654)],
           "K": [(373,552,397,553),(384,553,381,584)],
           "short_K": [(486,507,514,509),(500,515,499,530)]}
RATIO = 190*sy/(70*111/387)
SCALES = {"reduced":.8*RATIO,"near":RATIO,"raised":1.2*RATIO,"full":1.,"half":.5}
assert .59 < RATIO < .61


@lru_cache(None)
def stencil(name, scale):
    # Linearly interpolate the two reference strokes. Thicken each in
    # x and y by 0.3. Round vertically outward onto the wall grid,
    # preserve an unwritten gap when present. Keep all constraints.
    factor=SCALES[scale]
    bars=STROKES[name]
    x0=min(min(x,z) for x,y,z,w in bars)
    y0=min(min(y,w) for x,y,z,w in bars)
    support={}
    for x,y,z,w in bars:
        x,z = [factor*(a-x0)*82/296 for a in (x,z)]
        y,w = [factor*(a-y0)*111/387+.3 for a in (y,w)]
        # Closed 0.1 mm slices centred at each sampled height.
        for i in range(180):
            a,b=sorted([(i/10-.35-y)/(w-y),(i/10+.35-y)/(w-y)])
            if a>1 or b<0:
                continue
            j,k=sorted((x+(z-x)*max(a,0),x+(z-x)*min(b,1)))
            l,r=round(1000*j)-300,round(1000*k)+300
            if i in support:
                p,q=support[i]
                l,r=min(l,p),max(r,q)
            support[i]=l,r
    assert min(support)==0
    return support


def demand(walls,shape):
    # For a given start, minimizing the extra opening at the right
    # amounts to taking the smallest possible horizontal origin.
    # Negative demand is the clearance over the whole visible stencil.
    result=[]
    for i in range(min(walls),max(walls)-max(shape)+1):
        left=max(walls[i+k][0]-u for k,(u,v) in shape.items())
        right=min(walls[i+k][1]-v for k,(u,v) in shape.items())
        assert all(left+u>=walls[i+k][0] and left+v<=walls[i+k][1]+left-right
                   for k,(u,v) in shape.items())
        result.append((left-right,i,left))
    return sorted(result)


def analyze():
    rows=[]
    tiers=[]
    certificate={}
    for key,m in placements():
        for cx in (153,160,165,0):
            band,hits=limits(m,cx,extended=True)
            start=round((455-43)*sy*10)
            tests=range(start-6,start+7)
            slots=slope_solutions(band,starts=tests)
            tiers.append({"pose":key,"KA":cx,"first":min(band)/10,"last":max(band)/10,
                          "starts_checked":sum(i in band and i+40 in band for i in tests),
                          "successful":len(slots),
                          "straight":sum(s[2]==0 for s in slots)})
            for name,scale in product(STROKES,SCALES):
                shape=stencil(name,scale)
                trials=demand(band,shape)
                row=dict(pose=key,KA=cx,ref=name,scale=scale,
                         span=max(shape)/10,placements=len(trials),
                         arc_clearance=round(hits[0],3) if hits else "NA",
                         fit=sum(v<=0 for v,i,l in trials),
                         expanded=sum(v<=600 for v,i,l in trials),
                         contracted=sum(v<=-600 for v,i,l in trials))
                if trials:
                    need,i,x=trials[0]
                    row.update(minimum=need/1000, best_y=i/10,best_x=x/1000)
                    if scale=="near" and key in ("catalogue_fit","catalogue_clear",
                                                 "native_fit","native_clear") and cx==160:
                        certificate[key+"_"+name]=(need,trials)
                else:
                    row.update(minimum="height",best_y="-",best_x="-")
                rows.append(row)
    return rows,tiers,certificate


def proofs(cert,save):
    # For fixed stencils allow any one of the sampled levels. Supply raw
    # origins in micrometres and recover the admissible translation too.
    st=Study(HERE/"bar_tests","x y shift",write=save)
    for key,(need,trials) in cert.items():
        alternatives=" ".join(
            f"(and (= y {i}) (>= x {l}) (<= x (+ {l-d} shift)))" for d,i,l in trials)
        obs=dict(rightward="(>= shift 0)", common_mask="(or "+alternatives+")")
        st.test(key+"_base",obs,"sat")
        st.pair(key+"_minimum",obs,f"(>= shift {max(0,need)})","sat","unsat")
        st.pair(key+"_at",obs,f"(= shift {max(0,need)})","sat","sat")
        if need>0:
            st.pair(key+"_unmoved",obs,"(= shift 0)","unsat","sat")
    st.finish()


def main():
    assert __debug__ and sys.argv[1:] in ([],["--save"])
    save = bool(sys.argv[1:])
    rows,tiers,cert = analyze()
    for filename,data in [("bars.tsv",rows),("lower.tsv",tiers)]:
        output = csv_text(data)
        path=HERE/filename
        if save:
            path.write_text(output)
        else:
            assert output==path.read_text()
    for name,scale in product(STROKES,SCALES):
        a=[z for z in rows if z["ref"]==name and z["scale"]==scale and z["KA"]]
        print(name,scale,[sum(z[k]>0 for z in a) for k in ["fit","expanded","contracted"]],
              sum(z["placements"]==0 for z in a))
    print("Extended lower-tier availability",sum(z["starts_checked"]>0 for z in tiers if z["KA"]))
    assert len(cert)==12
    proofs(cert,save)


if __name__=="__main__":
    main()
