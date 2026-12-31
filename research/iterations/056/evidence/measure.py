"""Optional HT 123a facsimile geometry. Pass the local GORILA I PDF as argv[1].
Requires Poppler pdfimages. All measurements are on the drawing, native pixels.
"""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

def raster(path):
    digest = "89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4"
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        sys.exit("This file differs from the GORILA I scan used in C056.")
    with tempfile.TemporaryDirectory() as tmp:
        stem = Path(tmp) / "page"
        subprocess.run(["pdfimages", "-f", "246", "-l", "246", str(path), str(stem)],check=True)
        ppm = (stem.parent / "page-000.ppm").read_bytes()
    header, size, maximum, pixels = ppm.split(b"\n", 3)
    assert (header,size,maximum) == (b"P6",b"1232 1618",b"255")
    assert len(pixels)==1232*1618*3
    return pixels[::3]

def parts(A,box,threshold):
    x0,y0,x1,y1 = box
    pixels = {(x,y) for y in range(y0,y1) for x in range(x0,x1) if A[1232*y+x]<threshold}
    result = []
    while pixels:
        p = pixels.pop()
        part = {p}
        todo = [p]
        while todo:
            x,y = todo.pop()
            for dx in (-1,0,1):
                for dy in (-1,0,1):
                    pt = x+dx,y+dy
                    if pt in pixels:
                        pixels.remove(pt)
                        part.add(pt)
                        todo.append(pt)
        if len(part) >= 10:
            xs,ys = zip(*part)
            result.append((min(xs),min(ys),max(xs),max(ys)))
    return sorted(result)

# Manual regions isolate the reported trace, not all adjacent or underlying ink.
windows = {
    "a2_RO":(662,912,698,976),
    "a2_unit":(699,916,708,950),
    "a2_X":(709,916,740,958),
    "a3_J":(675,1010,702,1044),
    "a4_start":(489,1066,499,1109),
    "a4_RO":(532,1066,550,1116),
    "a4_trace":(568,1067,577,1086),
    "a4_corner":(591,1076,603,1090),
    "a4_SA_upper":(602,1064,631,1101),
    "a4_six_upper":(751,1067,782,1096),
    "a4_six_lower":(751,1096,782,1121),
    "a5_J":(667,1118,702,1165),
}
if __name__=="__main__":
    A = raster(Path(sys.argv[1]))
    for threshold in (140,165,190):
        print("Threshold",threshold)
        for name,box in windows.items():
            print(name,parts(A,box,threshold))
