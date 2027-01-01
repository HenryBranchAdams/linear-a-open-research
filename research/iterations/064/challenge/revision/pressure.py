"""Exact threshold and original-variable witnesses for the KH 27 sensitivity."""
from fractions import Fraction as Q
from itertools import product
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def threshold(n,p,j_max):
    assert n in (3,4) and p in (1,2) and j_max in (1,Q(1,2))
    top = p*j_max/n
    # Even at the largest permitted coefficient the strict C bound
    # prevents the target at either boundary.
    plain = 55-67*top
    marked = 55/top-67
    assert plain>0 and marked>0 and plain+67*top==55 and (67+marked)*top==55
    return plain,marked


def witness(n,p,j_max,plain,marked):
    """Translate the relaxed linear inequality back to the two accounts."""
    # C ranges from 66 to just below 67+marked. The three substitutions
    # instead of four or more favour feasibility if testing a lower bound.
    target = Q(1059)
    upper = 1004+plain
    required = target-upper
    left = max(66,required*n/(p*j_max))
    assert left<67+marked
    c = (left+67+marked)/2
    j = j_max if j_max<1 else (1+required*n/(p*c))/2
    a = p*j/n
    other = target-c*a
    assert 66<=c<67+marked and 0<j<1
    assert n*a==j*p
    assert 976<=other<=upper and c*a+other==target
    assert 1004+c*a>=target-plain
    return c,j,a,other


def table():
    rows = ["min_N\tp\tj_max\tplain_infimum\tmarked_infimum\trelax\tstep\tC\tj\ta\tother"]
    for n,p,j_max in product([Q(3),Q(4)],[Q(1),Q(2)],[Q(1),Q(1,2)]):
        plain,marked = threshold(n,p,j_max)
        for kind,step in product(("plain","marked"),[Q(1,10),Q(1,1000),Q(1,1000000)]):
            d,h = (plain+step,Q(0)) if kind=="plain" else (Q(0),marked+step)
            example = witness(n,p,j_max,d,h)
            row = [n,p,j_max,plain,marked,kind,step,*example]
            rows.append("\t".join(map(str,row)))
    return "\n".join(rows)+"\n"


if __name__=="__main__":
    assert __debug__
    path = HERE/"pressure.tsv"
    if sys.argv[1:]:
        assert sys.argv[1:]==["--new"]
        with path.open("x") as f:
            f.write(table())
    else:
        assert path.read_text()==table()
    print("Eight KH 27 / HT 102 sensitivities and 48 unscaled rational witnesses")
