"""Reader audit and independent exact projection against KH 6 and KH 8."""
from fractions import Fraction as F
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"adversary"))
import rows
import forecast as f

# GORILA V p.286. Include compound and multi-sign spellings.
MARKS={"A303","A533","A543","A624","A625","A626","A627","A630",
       "A632","A633","A636","A647"}


def inventory():
    fields=["face","reader_slot","left","count","family_field","next","following","eligibility"]
    out=["\t".join(fields)]
    for k,v in rows.TABLETS.items():
        if not k.startswith("KH"): continue
        ts=[t for t in v["tokens"] if t[1]!="\n"]
        for j,t in enumerate(ts):
            if not any(f.graph(ch) in MARKS for ch in t[1]):continue
            if j<2 or ts[j-1][3]!="integer":continue
            qual="qualified_or_gap"
            left,number=ts[j-2:j]
            tail=ts[j+1:j+3]
            if t[3]==qual or not tail or tail[0][3] not in ("integer","fraction_group"):
                ok="open"
            elif left[3]==qual:
                ok="left broken"
            elif len(t[1])>1:
                ok="compound"
            else:ok="direct"
            def field(x):
                return f.written((x[1],))
            out.append("\t".join([k,str(t[0]),field(left),field(number),field(t),
                                   *[field(x) for x in tail],*(["none"]*(2-len(tail))),ok]))
    return "\n".join(out)+"\n"


def verify():
    assert inventory()==(HERE/"pairs.tsv").read_text()
    # Ten at 1/2 cannot accommodate even one 1/2 if all rates positive.
    # A singleton at 1/2 therefore fixes both rates without the group of 4.
    def totals(n):return [F(n+9*h,20) for h in range(n+1)]
    assert totals(1)[1]==totals(10)[0]==F(1,2)
    assert totals(4)==[F(i,20) for i in (4,13,22,31,40)]
    assert F(1,2) not in totals(2) and 2 not in totals(14)
    assert all(not F(3,20)<x<F(23,148) for x in totals(3))
    # Proper residual after the integer 1. S remains free in its open interval.
    # Any L in (1/40,23/296) occurs by taking max(3/20,2L)<S<min(23/148,L+1/8).
    possible={}
    for n in (18,28,38):
        for h,x in enumerate(totals(n)):
            if F(7,4)<x<2:
                y=x-F(7,4)
                assert n not in possible
                possible[n]=(h,y)
                for ratio in (1,F(3,2)):
                    l=y/ratio
                    assert (F(1,40)<l<F(23,296))==(
                        max(F(3,20),2*l)<min(F(23,148),l+F(1,8)))
                    assert (F(1,40)<l<F(23,296))==(n==18 or (n==28 and ratio>1))
    assert possible=={18:(2,F(1,20)),28:(1,F(1,10)),38:(0,F(3,20))}
    # An assignment with one extra 1/20 per step admits all three endings.
    for n,(h,y) in possible.items():
        l=F(1,20)
        k=F(229,1480)-l
        c=F(n-18,200)
        assert 0<l<k<F(1,8) and l+c==y
        assert totals(n)[h]==F(7,4)+l+c
        assert 74*(1-k-l)==F(125,2)+F(1,20)
    print("KH 6 compared to KH 7a, proper ending",possible)


if __name__=="__main__":
    if len(sys.argv)>1:(Path(sys.argv[1])/"pairs.tsv").write_text(inventory())
    else:verify()
