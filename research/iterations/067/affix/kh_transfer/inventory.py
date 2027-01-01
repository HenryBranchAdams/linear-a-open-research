"""A624 versus neighboring Khania categories and final I-SI in the reader."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as Q
from math import comb
import json
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from screen import D, SIG, m, sep, sign, whole, frac, carrier, G
I='𐘚'
SI='𐘤'
SE='𐘈'
UTA='𐘉𐘳'
MI='𐘻'
J='𐝆'
CATS={'𐙗':'A303','𐜙':'A624','𐜚':'A626','𐜛':'A627'}

# From GORILA III, with the V correction on KH 6.7.
# Each row is (line, first visible component, complete run graded here).
SOURCE={
 ('KH6',0):('1','J',1),('KH6',8):('3','J',1),('KH6',17):('4','?',0),
 ('KH6',22):('5','J',1),('KH6',35):('6','J',1),('KH6',40):('7','1',1),
 ('KH7a',6):('1','1',0),('KH7a',18):('3','J',1),('KH7a',30):('4','B',1),
 ('KH7a',42):('5','1 JE L2',0),('KH7b',5):('2','J',0),('KH7b',9):('3','J',1),
 ('KH8',7):('2','J',1),('KH9',13):('3','J',0),('KH16',6):('2','?',0),
 ('KH33',2):('1','?',0),('KH38',4):('2','J',0)
}


def parse():
    series=[]
    tails=[]
    for k,r in D.items():
        w=r['words']
        txt=r['transliteratedWords']
        seq=[j for j,x in enumerate(w) if not sep(x)]
        for p,i in enumerate(seq):
            z=w[i].strip(G)
            ahead=seq[p+1:p+4]
            if z.endswith((I+SI,I+SE)) or UTA in z or (r['support']=='Tablet' and z==MI):
                tails.append(dict(face=k,slot=i,group=w[i],alias=txt[i],support=r['support'],
                      next=[w[j] for j in ahead],divider=(i+1<len(w) and w[i+1]=='𐄁')))
            if not k.startswith('KH') or r['support']!='Tablet':continue
            if z in CATS:cat=CATS[z]
            elif any(c in z for c in CATS) or 'CYP' in txt[i]:cat='composite'
            else:continue
            atom=w[ahead[0]] if ahead else ''
            n=atom.strip(G)
            damaged=w[i].endswith(G) or atom.startswith(G)
            if damaged or not n: code='gap'
            elif whole(n):code='integer'
            elif n==J:code='J'
            elif frac(n):code='tail'
            elif sign(n):code='label'
            else:code='unknown'
            amount_cut=G in atom
            nxt=atom
            for j in ahead[1:]:
                if amount_cut or G in nxt or w[j].startswith(G) or not frac(w[j]):break
                amount_cut|=G in w[j]
                nxt+=w[j]
            row=dict(face=k,slot=i,carrier=carrier(k),hand=m['fields'][k][1],family=cat,
                  sign=w[i],prior=w[seq[p-1]] if p else None,raw_next=nxt,raw_code=code,
                  amount_cut=amount_cut)
            if cat=='A624':
                line,grade,entire=SOURCE[(k,i)]
                row.update(line=line,critical=grade,whole_entry=bool(entire))
            series.append(row)
    assert {(r['face'],r['slot']) for r in series if r['family']=='A624'}==set(SOURCE)
    return series,tails


def tabulate(rows):
    out={}
    for name in ('A303','A624','A626','A627','composite'):
        raw=[r for r in rows if r['family']==name]
        after=[r for r in raw if r['raw_code'] in ('J','integer','tail')]
        clean=[r for r in after if not r['amount_cut'] and G not in r['sign']]
        out[name]=dict(n=len(raw),facing=len(after),start=Counter(r['raw_code'] for r in raw),
            complete=Counter(r['raw_code'] for r in clean),
            carriers=len({r['carrier'] for r in raw}),
            J_faces=sorted({r['face'] for r in after if r['raw_code']=='J'}))
    return out


def scored(rows):
    first={}
    for r in rows:first.setdefault(r['carrier'],r)
    score={}
    for k,rs in [('all',rows),('first',list(first.values())),
       ('omit_6_3_7',[r for r in rows if not(r['face']=='KH6' and r['line'] in ('3','7'))]),
       ('outside_6_7',[r for r in rows if r['carrier'] not in ('KH6','KH7')])]:
        seen=[r for r in rs if r['critical']!='?']
        good=[r for r in seen if r['critical']=='J']
        full=[r for r in seen if r['whole_entry']]
        score[k]=dict(n=len(rs),visible=len(seen),J=len(good),
              complete=len(full),complete_J=sum(r['critical']=='J' for r in full),
              both_if_exchangeable=str(Q(comb(len(good),2),comb(len(seen),2))))
    return score


def contrasts(rows):
    # Preserve the uncorrected counts separately. Assign the KH14.1
    # compound according to V 78 and the A624 results to the ledger above.
    pairs=defaultdict(lambda: defaultdict(list))
    for r in rows:
        family=r['family']
        if r['face']=='KH14' and r['slot']==5: family='A626'
        if family=='composite': continue
        if family=='A624':
            if r['critical']=='?': continue
            value=r['critical']=='J'
        else:
            if r['raw_code'] not in ('J','tail','integer'):continue
            value=r['raw_code']=='J'
        pairs[r['carrier']][family].append(int(value))
    checks={}
    for name in ('A303','A626','A627'):
        rows=[]
        for key,items in pairs.items():
            if not items.get('A624') or not items.get(name):continue
            a=items['A624']
            b=items[name]
            delta=Q(sum(a),len(a))-Q(sum(b),len(b))
            rows.append([key,a,b,str(delta)])
        checks[name]=rows
    totals={name:[sum(sum(v.get(name,[])) for v in pairs.values()),
                  sum(len(v.get(name,[])) for v in pairs.values())]
            for name in ('A303','A624','A626','A627')}
    # Retrospective comparison. No design credit for a rule selected by these data.
    trials={}
    for held in [('KH9','KH33','KH38')]+[(k,) for k in sorted(pairs)]:
        scored=[]
        for label in ('A624','A303','A626','A627'):
            train=[v for k,d in pairs.items() if k not in held for v in d.get(label,[])]
            test=[v for k,d in pairs.items() if k in held for v in d.get(label,[])]
            if not test:continue
            predict=None if 2*sum(train)==len(train) else int(2*sum(train)>len(train))
            scored.append([label,len(train),sum(train),predict,test])
        trials['+'.join(held)]=scored
    return dict(totals=totals,within=checks,held=trials)


def run():
    rows,tails=parse()
    a624=[r for r in rows if r['family']=='A624']
    supplemental=[]
    for d in json.loads(SIG.read_text())['documents']:
        if d['document_face'].replace(' ','')=='KH105': continue
        for u in d['sequences']:
            if u['signs'][-2:] in (['I','SI'],['I','SE']) or any(u["signs"][p:p+2]==["U","TA"] for p in range(len(u["signs"])-1)):
                supplemental.append([d['document_face'],u['form']])
    return dict(categories=tabulate(rows),contrasts=contrasts(rows),grades=scored(a624),ledger=rows,
                endings=tails,sigla=supplemental)


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
