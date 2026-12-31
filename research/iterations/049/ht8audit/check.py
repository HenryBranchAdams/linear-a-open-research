"""HT 8 sensitivity check. Print JSON only, using the frozen project's corpus."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import re


def snapshot():
    roots = Path(__file__).resolve().parents
    for root in roots:
        for prefix in (Path("."), Path("recovered/Linear_A_Research_Current")):
            p = root / prefix / "corpus/discovery_snapshot.json"
            if p.is_file():
                data = p.read_bytes()
                digest = sha256(data).hexdigest()
                if digest != "9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b":
                    raise ValueError("Unrecognized corpus.")
                texts = {key: "".join(item["words"]) for key, item in json.loads(data).items()}
                def matches(regex):
                    return sorted(key for key, s in texts.items() if re.search(regex, s))
                return dict(sha256=digest, n_records=len(texts),
                            dash_records=len(matches("—")),
                            dash_before_numeral=matches("—\n?[𐄇-𐄳]"),
                            J_immediately_before_J=matches("𐝆𐝆"),
                            J_newline_J=matches("𐝆\n𐝆"))
    raise FileNotFoundError("Need project corpus/discovery_snapshot.json")


def audit(j, e, f):
    # GORILA I p. 17. Additivity is a model choice.
    A = [1+j, 3+j, 2, j+e, e, j, 1]
    C = [2, 1+e+f, j, 1+f]
    a, c = sum(A), sum(C)
    # Count the b.5/b.6 pair zero, one or two times inside the second list.
    b = [c+n*j for n in range(3)]
    assert a == 7+4*j+2*e and c == 4+j+e+2*f
    assert 2*(b[1]-5) - (a-10) == 1+4*f
    assert (a+j, b[1]-j) == (a+j, c)
    assert (a+1-j)+c == (a+b[1]) + (1-2*j)
    return dict(J_E_F=[j, e, f], A=a, B_by_terminal_J_count=b,
                A_plus_B_by_terminal_J_count=[a+x for x in b],
                A_with_PA_4=a+1-j, A_plus_J_and_B_minus_J=[a+j,b[1]-j],
                one_whole_row_moving_from_B_to_A_closes_both=[
                    name for name, v in zip(["*188","QA-*310-I","KA-PA","PA-JA-RE","*86+*188"],
                                            C+[j]) if a+v==10 and b[1]-v==5])


if __name__ == "__main__":
    standard = audit(Q(1,2), Q(1,4), Q(1,8))
    alternate = audit(Q(5,8), Q(1,4), Q(1,16))
    assert standard["B_by_terminal_J_count"] == [5, Q(11,2), 6]
    assert alternate["A"] == 10 and alternate["B_by_terminal_J_count"][0] == 5
    print(json.dumps(dict(corpus=snapshot(), conventional=standard, dyadic_alternate=alternate),
                     sort_keys=True, indent=2, default=str))
