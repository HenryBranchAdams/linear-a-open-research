"""Photometric checks. No images stored. Optional source replay uses pdftoppm."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
from itertools import accumulate, combinations
from pathlib import Path
import subprocess
from kh import HERE, csvtext

SHA='9df7234e5219a136ff8f4334f0efaab8371ea905435fc5fc3dafaeb4aec8443a'
PLATES={'T':(137,1270,880,640,585),'R':(137,1230,2480,740,690),
        'Z':(158,695,1065,735,700),'M':(148,3150,945,664,624)}
# x, y of first sample, at 510 dpi, relative to the source rectangle.
# 124 columns x 119 rows each. "Field" is a local background comparison.
WINDOWS={
    '3016_target':('T',80,370),
    '3016_compound':('T',270,259),
    '3016_upper_field':('T',247,70),
    '3016_right_rim':('T',458,230),
    '3017_branches':('R',170,215),
    '3017_between':('R',310,340),
    '3017_rim':('R',457,375),
    'ZA_units':('Z',420,344),
    'ZA_KO':('Z',348,392),
    'ZA_lower_field':('Z',288,485),
    # Supplement after the MA 7 registration was opened. The four on MA Wc
    # <5> is arranged 2x2 and each row is shorter than our fixed windows.
    'MA_upper_pair':('M',413,222),
    'MA_lower_pair':('M',392,322),
    'MA_field':('M',155,293)}
SETTINGS={'main':(0,0,5,0),'fine':(0,0,3,0),'coarse':(0,0,7,0),
          'up':(0,-8,5,0),'down':(0,8,5,0),
          'left':(-8,0,5,0),'right':(8,0,5,0),'inner':(0,0,5,12)}
FIELDS=('region','variant','polarity','x1','x2','dx_per_100_y',
        'fit_milli','last_third_milli','all_milli','gap')


def plate(pdf,params):
    p,x,y,w,h=map(str,params)
    data=subprocess.check_output(['pdftoppm','-gray','-f',p,'-l',p,'-r','510',
                                 '-x',x,'-y',y,'-W',w,'-H',h,str(pdf)])
    header=f'P5\n{w} {h}\n255\n'.encode()
    assert data.startswith(header)
    w,h=int(w),int(h)
    data=data[len(header):]
    assert len(data)==w*h
    return [list(accumulate(data[j*w:(j+1)*w],initial=0)) for j in range(h)]


def contrast(grid,x0,y0,r,trim):
    """At each axis, compare the center strip with two flanks of equal width.

    Fit common slope and two centerlines on the top two thirds only. Evaluate
    fixed centerlines on the bottom third. One thousand units = 1 grey level.
    """
    width=2*r+1
    off=width+3
    h=119-2*trim
    top=y0+trim
    candidates={1:None,-1:None}
    for slope in range(-36,37,4):
        shifts=[round(slope*(j-h//2)/100) for j in range(h)]
        # Limit displacement of each center relative to the named window.
        lim=max(map(abs,shifts))
        vals={}
        for x in range(x0+lim,x0+124-lim,2):
            acc=[0,0,0]
            for j,shift in enumerate(shifts):
                row=grid[top+j]
                a=x+shift-r
                b=a+width
                assert a-off>=0 and b+off<len(row)
                # Positive if the strip is darker than its flanks.
                z=row[b+off]-row[a+off]+row[b-off]-row[a-off]-2*(row[b]-row[a])
                acc[j*3//h]+=z
            sizes=[(h+2)//3,(2*h+2)//3-(h+2)//3,h-(2*h+2)//3]
            vals[x]=tuple(round(Fraction(1000*v,2*width*m)) for v,m in zip(acc,sizes))
        for polarity in (1,-1):
            fit={x:min(polarity*v[0],polarity*v[1]) for x,v in vals.items()}
            for a,b in combinations(vals,2):
                if 24<=b-a<=90:
                    # Primary objective is the weaker axis. Tie-break solely on
                    # training bands, absolute slope and position.
                    key=(min(fit[a],fit[b]),fit[a]+fit[b],-abs(slope),-a,-b,-slope)
                    if candidates[polarity] is None or key>candidates[polarity][0]:
                        last=min(polarity*vals[a][2],polarity*vals[b][2])
                        candidates[polarity]=(key,a,b,slope,key[0],last,min(key[0],last),b-a)
    for sign,best in candidates.items():
        yield ('dark' if sign==1 else 'light',*best[1:])


def generate(pdf):
    assert sha256(pdf.read_bytes()).hexdigest()==SHA
    images={key:plate(pdf,p) for key,p in PLATES.items()}
    out=[]
    for name,(plate_id,x,y) in WINDOWS.items():
        for tag,(dx,dy,r,trim) in SETTINGS.items():
            for row in contrast(images[plate_id],x+dx,y+dy,r,trim):
                out.append((name,tag,*row))
    return csvtext(FIELDS,out)


def check(text):
    entries=list(csv.DictReader(text.splitlines()))
    assert tuple(entries[0])==FIELDS
    assert len(entries)==len(WINDOWS)*len(SETTINGS)*2
    table={(r['region'],r['variant'],r['polarity']):r for r in entries}
    summary=[]
    for region in WINDOWS:
        for pol in ('dark','light'):
            hits=0
            minfit=[]
            ranges=[]
            for var in SETTINGS:
                r=table[region,var,pol]
                a,b,s,fit,last,all_fit,gap=[int(r[k]) for k in FIELDS[3:]]
                assert -36<=s<=36 and s%4==0
                assert b-a==gap and 24<=gap<=90
                assert min(fit,last)==all_fit
                assert WINDOWS[region][1]-8<=a<b<=WINDOWS[region][1]+131
                minfit.append(all_fit)
                hits+=int(all_fit>0)
                ranges.append((a,b))
            summary.append([region,pol,minfit[0],hits,min(minfit),max(minfit),
                            min(x for x,y in ranges),max(x for x,y in ranges),
                            min(y for x,y in ranges),max(y for x,y in ranges)])
    return csvtext(('region','polarity','main_milli','positive','min_milli','max_milli',
                    'x1_min','x1_max','x2_min','x2_max'),summary)


if __name__=='__main__':
    assert __debug__
    ap=argparse.ArgumentParser()
    ap.add_argument('--pdf',type=Path)
    ap.add_argument('--regenerate',action='store_true')
    args=ap.parse_args()
    cache=HERE/'profiles.csv'
    report=HERE/'strokes.csv'
    if args.regenerate:
        assert args.pdf
        raw=generate(args.pdf)
        cache.write_text(raw)
        report.write_text(check(raw))
    else:
        raw=cache.read_text()
        if args.pdf:
            assert generate(args.pdf)==raw
        assert check(raw)==report.read_text()
        print('Stroke profiles verified'+(' against the original PDF.' if args.pdf else ' from published measurements.'))
