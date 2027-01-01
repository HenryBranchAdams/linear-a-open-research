"""Stress facsimile sizes against the printed photographic half-tone."""
from pathlib import Path
from hashlib import sha256
import subprocess, sys
import dots
ROOT=Path(__file__).resolve().parent
# Match HT102 2 candidate dots, NA, six final tens and seven first tens.
# HT93a unbroken initial two NA contexts and their dividers for comparison.
P={
204:{"N3":[(823,939)], "U3":[(859,954)],"U4":[(536,1050)],
     "T976":[(157,615),(204,615),(244,616),(161,674),(209,670),(248,660),(168,724)],
     "T1060":[(575,1263),(628,1253),(571,1315),(633,1312),(571,1358),(630,1359)]},
182:{"N1":[(390,178)],"D1":[(429,182)],"N2":[(301,382)],"D2":[(374,351)]}}


def measure(pdf):
    assert sha256(Path(pdf).read_bytes()).hexdigest()==dots.PDF
    yield 'pdf_page\tcluster\tx\ty\tr10_96\tr10_128\tr13_96\tr13_128'
    for page,groups in P.items():
        raw=subprocess.check_output(['pdftoppm','-scale-to','4200','-f',str(page),'-l',str(page),
            '-gray','-singlefile','-x','1070','-y','120','-W','1100','-H','1750',str(pdf)])
        hdr,sz,scale,raster=raw.split(b'\n',3)
        assert (hdr,sz,scale)==(b'P5',b'1100 1750',b'255')
        for k,pts in groups.items():
            for x,y in pts:
                def dark(r,l):
                    return sum(raster[(y+j)*1100+x+i]<l for j in range(-r,r+1)
                            for i in range(-r,r+1) if i*i+j*j<=r*r)
                data=[dark(r,l) for r in (10,13) for l in (96,128)]
                yield '\t'.join(map(str,(page,k,x,y,*data)))


def check():
    path=ROOT/'photo.tsv'
    if len(sys.argv)>1:
        table='\n'.join(measure(sys.argv[1]))+'\n'
        if '--write' in sys.argv:
            path.write_text(table)
        assert table==path.read_text()
    rows=[s.split('\t') for s in path.read_text().splitlines()[1:]]
    assert [tuple(r[:4]) for r in rows]==[
        (str(p),k,str(x),str(y)) for p,gs in P.items() for k,pts in gs.items() for x,y in pts]
    print("Printed photo dark pixels for NA, dot and WI dot", [r[4:] for r in rows[:3]])
    assert all(int(b)>int(a) for a,b in zip(rows[0][4:],rows[1][4:]))


if __name__=="__main__":
    check()
