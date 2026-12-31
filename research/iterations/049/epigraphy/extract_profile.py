"""Optional source re-extraction. Requires PyMuPDF 1.26.6 and Stronk's source PDF.
python extract_profile.py /path/to/Stronk.pdf --compare
"""
import csv,fitz,io,sys
from pathlib import Path
from hashlib import sha256
def extract(source):
    assert sha256(source.read_bytes()).hexdigest()=='032fa7360530d7c67e9a8a93ebb9ed7692d5380e7b1d8d7f2b599a3c58a5e647'
    doc=fitz.open(source)
    page=doc[0].get_pixmap(matrix=fitz.Matrix(150/72,150/72),colorspace=fitz.csGRAY)
    assert (page.width,page.height)==(761,1085)
    s=io.StringIO()
    writer=csv.writer(s,lineterminator='\n')
    writer.writerow(('threshold','y','wall_inside','wall_outside','left_outline'))
    for t in (90,128,165):
        for y in range(224,446):
            r=[x for x in range(410,470) if page.pixel(x,y)[0]<t]
            l=[x for x in range(295,353) if page.pixel(x,y)[0]<t]
            writer.writerow((t,y,min(r),max(r),min(l)))
    return s.getvalue()
if __name__=='__main__':
    path=Path(__file__).with_name('PROFILE.csv')
    buf=extract(Path(sys.argv[1]))
    if '--compare' in sys.argv:
        assert path.read_text()==buf
        print('Matched',path.name)
    else: path.write_text(buf)
