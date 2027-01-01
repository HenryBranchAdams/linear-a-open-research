"""Manual facsimile locators and reproducible areas. No scan in the repository."""
from hashlib import sha256
from pathlib import Path
from statistics import median
import subprocess
import sys
ROOT = Path(__file__).resolve().parent
PDF = "89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4"
CROPS = {182:(1070,2050,1750), 204:(1070,2050,1750),
         206:(1940,2360,1300), 76:(400,2200,1300)}
# D dividers, T tens, N central NA, U under test. Order by line then cluster.
P = {
182: {"N1":[(409,183)],"D1":[(450,185),(708,166)], "T12":[(859,228)],
      "N2":[(320,383)],"D2":[(393,353)],
      "T43":[(613,375),(658,371),(607,427),(662,425)],
      "T26":[(287,696),(261,753)],"T20":[(755,776),(748,827)],
      "D5":[(272,939)], "N8":[(456,1506)], "T20b":[(873,1473),(873,1526)],
      "T10":[(279,1638)]},
204: {"T976":[(145,385),(193,385),(233,391),(145,444),(197,438),(237,431),(156,492)],
      "T33":[(751,492),(799,490),(766,546)], "T33b":[(414,620),(475,612),(413,673)],
      "N3":[(829,710)],"U3":[(864,725)],"U4":[(536,815)],
      "T1060":[(574,1030),(631,1020),(576,1080),(636,1079),(573,1121),(633,1123)]},
206: {"D1":[(352,137),(529,188)], "T45":[(464,322),(503,311),(477,367),(521,358)],
      "T20":[(407,487),(405,521)], "T29":[(395,645),(405,710)],
      "T95":[(470,832),(519,820),(566,809),(474,883),(528,873),(575,858),
             (474,928),(527,927),(574,916)]},
76: {"D1":[(346,170)], "T10":[(157,545),(386,558),(588,574),(594,927)],
     "T17":[(704,518)]},
}


def measure(pdf):
    assert sha256(Path(pdf).read_bytes()).hexdigest()==PDF
    yield 'pdf_page\tcluster\tx\ty\tarea96\tarea128\tarea160'
    for page,groups in P.items():
        dx,dy,h=CROPS[page]
        raw=subprocess.check_output(['pdftoppm','-scale-to','4200','-f',str(page),'-l',str(page),
            '-gray','-singlefile','-x',str(dx),'-y',str(dy),'-W','1100','-H',str(h),str(pdf)])
        hdr,sz,scale,raster=raw.split(b'\n',3)
        assert (hdr,sz,scale)==(b'P5',f'1100 {h}'.encode(),b'255')
        for k,pts in groups.items():
            for x,y in pts:
                def area(level):
                    # Nearest dark pixel within radius 6. Ignore bright holes.
                    seed=min((i*i+j*j,(y+j)*1100+x+i) for i in range(-6,7)
                             for j in range(-6,7) if i*i+j*j<=36
                             and raster[(y+j)*1100+x+i]<level)[1]
                    q=[seed]
                    seen=set(q)
                    for r in q:
                        for s in (r-1100,r+1100,r-1,r+1):
                            if s not in seen and raster[s]<level:
                                seen.add(s)
                                q.append(s)
                    return len(seen)
                yield '\t'.join(map(str,(page,k,x,y,area(96),area(128),area(160))))


def check():
    table=ROOT/'dots.tsv'
    if len(sys.argv)>1:
        out='\n'.join(measure(sys.argv[1]))+'\n'
        if '--write' in sys.argv:
            table.write_text(out)
        assert table.read_text()==out
    rows=[s.split('\t') for s in table.read_text().splitlines()[1:]]
    assert [tuple(r[:4]) for r in rows]==[
        (str(p),k,str(x),str(y)) for p,gs in P.items() for k,pts in gs.items() for x,y in pts]
    for page in P:
        for level in (4,5,6):
            def marks(c):
                return [int(r[level]) for r in rows if int(r[0])==page and r[1].startswith(c)]
            def stat(xs):
                return [min(xs),median(xs),max(xs)] if xs else []
            print(page,32*(level-1),"ten n/min/mid/max",len(marks("T")),stat(marks('T')),
                  "dividers",marks('D'),"NA",marks('N'),"queries",marks('U'))


if __name__=="__main__":
    check()
