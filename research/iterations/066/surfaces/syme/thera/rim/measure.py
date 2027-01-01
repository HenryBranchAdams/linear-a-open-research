"""Optional verification from FWF o:1267. Measures the printed drawing, not the clay."""
from hashlib import sha256
from itertools import groupby
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DIGEST = "751c5efca673e6a6e94173fc50e56e0678cedc519c421d70e377d4c7b81e6a86"


def observe(path):
    import fitz
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    f = fitz.open(path)
    assert any(item[0] == 623 for item in f[186].get_images())
    plate = fitz.Pixmap(f,623)
    assert (plate.n,plate.width,plate.height) == (1,2109,818)
    px = plate.samples
    out=["threshold\tmark\tx_left\tx_right\ty\trun_width_px"]
    for t in (96,128,160):
        for j,(x0,x1,y0,y1) in enumerate([
            (799,821,80,90),(797,820,105,113),(795,833,123,130),(795,822,137,144),
            (795,815,148,156),(795,822,160,168),(798,822,170,178),(808,827,181,189),
            (798,823,191,200),(798,825,204,213),(829,849,204,213),(797,825,215,224)]):
            lengths=[]
            for y in range(y0,y1):
                x=x0
                for black,values in groupby(px[y*2109+x0:y*2109+x1],lambda v:v<t):
                    n=len(list(values))
                    if black:
                        lengths.append((n,-y,-x))
                    x+=n
            n,yy,xx=max(lengths)
            out.append(f"{t}\tbar{j+1}\t{-xx}\t{-xx+n-1}\t{-yy}\t{n}")
        # Use fixed small windows for the three drawn points, left to right.
        for j,(x0,x1) in enumerate([(839,848),(851,861),(864,873)]):
            xy=[(x,y) for x in range(x0,x1) for y in range(132,144) if px[2109*y+x]<t]
            cy=sum(y for x,y in xy)/len(xy)
            out.append(f"{t}\tdot{j+1}\t{x0}\t{x1-1}\t{cy:.2f}\t-")
    return "\n".join(out)+"\n"


if __name__=="__main__":
    target=HERE/"measurements.tsv"
    data=observe(Path(sys.argv[1]))
    if sys.argv[2:]==["--generate"]:
        target.write_text(data)
    assert target.read_text()==data
    print("Fig. 90: three thresholds, twelve candidate bars and three points per threshold")
