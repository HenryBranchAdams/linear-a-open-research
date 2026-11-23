#!/usr/bin/env python3
"""Exact-rational, restricted sensitivity audit of Corazza et al. (2021).

This is NOT a reproduction of the original optimisation search.
Evidence and scope are documented in FRACTION_AUDIT_CHARTER.md.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent
FIXED = {k: Q(v) for k, v in {
    "J":"1/2", "E":"1/4", "F":"1/8", "B":"1/5", "D":"1/6",
    "K":"1/10", "L2":"1/20", "L3":"1/30", "L4":"1/40",
    "L6":"1/60", "A":"1/24",
}.items()}
# Corazza et al. 2021, p. 5, explicit expanded domain. Its order is retained.
DOMAIN = [Q(x) for x in (
    "5/6 2/3 1/3 1/5 1/6 3/20 1/7 1/9 1/10 1/12 1/15 1/16 "
    "1/20 1/24 1/30 1/32 1/36 1/40 1/48 1/50 1/60 1/64 1/70 "
    "1/72 1/80 1/84 1/90 1/96 1/108 1/100 1/120 1/160 1/200 "
    "1/240 1/300 1/320").split()]
# Table 9 = Table 1 numeral-phrase combinations after Simulation 2 exclusions.
# HHH is a doubtful CHIC inscription and is explicitly excluded there; LL2
# depends on the excluded L; YYY is outside this LM I model. Ligatured L3+L3
# is not a numeral phrase. KH86 follows the paper's AA reading, not old ABB.
COMBOS = [tuple(x.split()) for x in [
    "J E", "D D", "B B", "E F", "K L2", "E L2", "J B", "J E L2",
    "J L2", "A A", "D D D D", "E B", "E L4", "E L6", "F K",
    "J A", "J E B", "J F", "J H", "J K", "L2 L4",
]]
ORDER = [("J","E"),("E","F"),("F","K"),("K","L2"),
         ("L2","L4"),("J","A"),("J","H"),("E","B")]

def violations(values, include_hk):
    issues = []
    phrases = COMBOS + ([("H","K")] if include_hk else [])
    order = ORDER + ([("H","K")] if include_hk else [])
    for a,b in order:
        if not values[a] > values[b]:
            issues.append({"constraint":"order", "left":a,"right":b,
                           "left_value":str(values[a]),"right_value":str(values[b])})
    for a,b in combinations(values,2):
        if values[a] == values[b]:
            issues.append({"constraint":"distinct_signs","signs":[a,b],"value":str(values[a])})
    for k,v in values.items():
        if not 0 < v < 1:
            issues.append({"constraint":"sign_range","sign":k,"value":str(v)})
    for phrase in phrases:
        total = sum((values[k] for k in phrase),Q(0))
        if total >= 1:
            issues.append({"constraint":"phrase_below_one","phrase":phrase,"value":str(total)})
        for k,v in values.items():
            if v == total:
                issues.append({"constraint":"sign_compound_collision","sign":k,
                               "phrase":phrase,"value":str(v)})
    # Divisive L-series relation, with hypothetical base L = 1/10.
    for k,i in [("L2",2),("L3",3),("L4",4),("L6",6)]:
        if values[k]*i != Q(1,10):
            issues.append({"constraint":"L_series","sign":k})
    return issues

def run():
    rows=[]
    for h in DOMAIN:
        values = {**FIXED,"H":h}
        old=violations(values,False)
        new=violations(values,True)
        rows.append({"H":str(h),"baseline_pass":not old,"with_HT34_HK_pass":not new,
                     "baseline_violations":old,"with_HT34_HK_violations":new})
    preferred={**FIXED,"H":Q(1,16)}
    witnesses=[]
    for row in rows:
        if row["with_HT34_HK_pass"]:
            v={**FIXED,"H":Q(row["H"])}
            witnesses.append({"assignment":{k:str(x) for k,x in v.items()},
              "phrases": [{"signs":list(s),"value":str(sum((v[k] for k in s),Q(0)))}
                          for s in COMBOS+[("H","K")]]})
    result={
      "scope":"Restricted exact-rational feasibility audit; no original ranking reproduced",
      "fixed_values":{k:str(v) for k,v in FIXED.items()},
      "domain_size":len(DOMAIN),"numeral_phrase_combinations":len(COMBOS),
      "preferred_without_HK_violations":violations(preferred,False),
      "preferred_with_HK_violations":violations(preferred,True),
      "H_survivors_without_HK":[r["H"] for r in rows if r["baseline_pass"]],
      "H_survivors_with_HK":[r["H"] for r in rows if r["with_HT34_HK_pass"]],
      "rows":rows,"feasible_witnesses":witnesses,
    }
    (OUT/'fraction_constraint_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ["domain_size","numeral_phrase_combinations",
      "preferred_with_HK_violations","H_survivors_without_HK","H_survivors_with_HK"]},indent=2))

if __name__ == '__main__':
    run()
