"""C062. Fractional reading consequences of a shared basket plane."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import csv
import io
import json
import runpy
import unicodedata as ud
from fifth import A, C, Q, E, J, Study, make_point, num

HERE=Path(__file__).resolve().parent
IT=HERE.parents[1]
FOUR={"HT27a","HT89","HT94a","HT100"}


def census():
    data=runpy.run_path(str(IT/"061/corpus.py"))["reader"]()
    buf=io.StringIO()
    out=csv.writer(buf,delimiter="\t",lineterminator="\n")
    out.writerow(["id","token","marks","editorial_group","adjacent_label_proxy",
                  "intact_after_303","group_2_index","group_2_narrow","eligibility","source"])
    menu=defaultdict(set)
    for k,d in data.items():
        if not k.startswith("HT") or "Tablet" not in d["genre"]:
            continue
        t=d["tokens"]
        for i,x,y,kind,g in t:
            code="".join(ud.name(c).split()[-1] for c in x if 0x10740<=ord(c)<=0x1075f)
            if not code:
                continue
            # Adjacent numerals include the integer part. No jumping a
            # break, reversal, unknown sign, ruled line or word divider.
            p=i-1
            while p>=0 and t[p][3]=="integer":
                p-=1
            label=t[p][1] if p>=0 and t[p][3]!="delimiter" else ""
            intact=(kind=="fraction_group" and "𐝫" not in x)
            wide=d["hand_index"]=="HT Scribe 2"
            narrow=wide and k not in {"HT8a","HT8b"}
            use=intact and k not in FOUR|{"HT99a","HT99b"}
            xmark=intact and label=="𐙗"
            if use:
                for tag,on in (("all",True),("wide",wide),("narrow",narrow),("303",xmark)):
                    if on:
                        menu[tag].add(code)
            out.writerow([k,i,x,code,label,int(xmark),int(wide),int(narrow),int(use),d["source"]])
    return buf.getvalue(),{k:sorted(v) for k,v in menu.items()}


def projection(y,term,exact,*,Y=4,bound=Q,with_w=True):
    # t = -b, j = aA - C = (2+2D)t. X99*t is given by term.
    # z=tH = a*(tX99) - t - t^2 Y99. All expressions are polynomial.
    j="(- (* (/ 21 4) a) (/ 5 2))"
    z=f"(- (* a {term}) t (* {num(Y)} t t))"
    rules=dict(slope="(> t 0)",positive="(> a t)",
               Dpositive=f"(> {j} (* 2 t))", Dupper=f"(< {j} (* {num(2+2*bound)} t))",
               Hlow=f"(> {z} 0)",Hhigh=f"(< {z} t)",
               wine94=f"({'=' if exact else '>='} (- (* 5 a) (* 3 t) {z}) 2)")
    if with_w:
        rules["min89"]=f"(< (- (* 7 a) (* {num(10-y)} t)) 1)"
    return rules


def main(save):
    dest=HERE/"tails"
    st=Study(dest,"a t",logic="QF_NRA",write=save)
    ts,menus=census()
    examples={}
    print("Selection",menus)
    def test(key,ni,amount,exact=False,**kw):
        V="(- (* (/ 21 4) a) (/ 5 2))"
        term=("(+ (* 2 t) "+V+")" if amount=="DD" else
              "(* 2 "+V+")" if amount=="DDDD" else f"(* {num(amount)} t)")
        rules=projection(ni,term,exact,**kw)
        ok=st.test(key,rules)
        if ok=="sat":
            a,t=(F(st.results[key]["values"][k]) for k in ("a","t"))
            D=((a*A-C)/t-2)/2
            assert 0<D<kw.get("bound",Q)
            x=4+len(amount)*D if isinstance(amount,str) else amount
            Y=kw.get("Y",4)
            H=a*x-t*Y-1
            B=min(F(1,5), (1-7*a+(10-ni)*t)/(2*(a-t)))
            w=7-a*(7+B)+t*(10+B-ni)
            assert 0<B<Q and 0<H<1 and w>=6
            assignment=make_point(ni,B,D,H,x,Y,w)
            q=assignment["rows"][3][2]
            assert assignment["a"]==a and assignment["b"]==-t
            assert q>=2 and (not exact or q==2)
            examples[key]=assignment
        return ok

    for tag,ni in (("E",E),("J",J)):
        for tail,x in (("DD","DD"),("DDDD","DDDD"),("EF",F(35,8)),("J",F(9,2)),
                       ("EL3",F(4)+Q+F(1,36)),("third",F(13,3))):
            hit=test(tag+"_"+tail+"_minimum",ni,x)
            if hit=="sat":
                test(tag+"_"+tail+"_two",ni,x,True)
        test(tag+"_wider_D",ni,"DD",False,bound=F(1,2))
        test(tag+"_wider_J",ni,F(9,2),True,bound=F(1,2))
        test(tag+"_larger_NI",ni,F(9,2),True,Y=F(17,4))
    st.finish()
    for name,data in (("census.tsv",ts),
                      ("examples.json",json.dumps(dict(menu=menus,exact=examples),
                                                  indent=1,default=str)+"\n")):
        p=dest/name
        if save:
            p.write_text(data)
        else:
            assert p.read_text()==data
    print("Reconstructed",sorted(examples))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--save",action="store_true")
    main(ap.parse_args().save)
