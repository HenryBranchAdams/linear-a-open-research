"""Independent screen of all non-tablets and conditional custody transitions."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import sys
from kh import HERE,ITER,R,csvtext

sys.path.insert(0,str(ITER/'056'))
from cases import Study
from engine import ev,read

NAMES = ('A-KA-RU','A-DU','DA-DU-MA-TA','KU-NI-SU','SA-RU','DI-DE-RU','QA-RA₂-WA',
         'DA-ME','MI-NU-TE','QE-RA₂-U')
GRAINS = ('GRA','GRA+K+L','GRA+B')


def screen():
    lookup = {s:t for k in ('HT86a','HT95a','HT95b')
              for _,t,s,_,_ in R[k]['tokens'] if s in NAMES+GRAINS}
    assert set(lookup)==set(NAMES+GRAINS)
    # DA-ZA as the competing reading on 95b. No presumption of equivalence.
    lookup['DA-ZA'] = '𐘀𐘍'
    families = {t for d in R.values() for _,t,s,_,_ in d['tokens']
                if 'GRA' in str(s) and len(t)==1 and t!='𐝫'}
    assert len(families)==14
    ledger = []
    sizes = Counter()
    for k,r in R.items():
        if r['genre']=='Tablet':
            continue
        sizes['all']+=1
        if r['site']=='Haghia Triada':
            sizes['HT']+=1
        ts = r['tokens']
        valid = [(i,t) for i,t,s,z,_ in ts if z!='delimiter']
        for pos,(i,t) in enumerate(valid):
            clean = t.replace('𐝫','')
            if not clean:
                continue
            if set(clean)&families:
                ledger.append([k,i,'grain code',ts[i][2] or clean,''])
            for name,value in lookup.items():
                if value in clean:
                    label = ('exact' if value==t else 'gap' if value==clean else 'inside')
                    ledger.append([k,i,label,name,ts[i][2] or clean])
                elif name not in GRAINS:
                    shared = set(value[j:j+2] for j in range(len(value)-1))&set(
                        clean[j:j+2] for j in range(len(clean)-1))
                    if shared:
                        ledger.append([k,i,'partial',name,' '.join(sorted(shared))])
                z = clean
                for j,piece in valid[pos+1:pos+len(value)]:
                    if not value.startswith(z) or value==z or '𐝫' in piece:
                        break
                    z+=piece
                    if value==z:
                        ledger.append([k,i,'resegmented',name,str(j)])
    assert sizes=={'all':1286,'HT':905}
    assert not any(k.startswith('HT') and kind!='partial' for k,i,kind,label,x in ledger)
    return csvtext(('id','offset','class','probe','detail'),ledger)


def run(out):
    # Six branches on a single DA-ME entry, HT 95a.2, with at least enough opening
    # stock to run the reversible event. No same-period second entry presumed.
    s = Study(out,'Q P V A R S T U D E')
    (out/'cross.csv').write_text(screen())
    def check(key,obs,sat):
        s.test(key,obs,'sat' if sat else 'unsat',core=not sat)
    def pair(key,obs,h,yes,no):
        check(key+'_yes',obs|{'hypothesis':h},yes)
        check(key+'_no',obs|{'opposite':f'(not {h})'},no)
    def cases(vals):
        return '(or '+' '.join(f'(and (= A {a}) (= R {r}) (= V {v}) (= P {p}))'
                                 for a,r,v,p in vals)+')'
    # A applies an assessment, R records a receipt (+1), issue (-1) or no flow,
    # V reports stock, P applies a receipt against debt. A plan moves nothing.
    scenarios = {'schedule':(1,0,0,0),'receipt':(0,1,0,0),'issue':(0,-1,0,0),
                 'inventory':(0,0,1,0),'payment':(0,1,0,1),'plan':(0,0,0,0)}
    # Use constants in ITE formulas, avoid multiplication of free variables.
    expression = cases(scenarios.values()).replace(' R -1',' R (- 1)')
    base = {'HT95a2': '(= Q 10)','candidate_actions':expression,
            'state_domain':'(and (>= S 0) (>= T 0) (>= D 0) (>= E 0))',
            'stock_update':'(= T (+ S (ite (= R 1) Q (ite (= R (- 1)) (- Q) 0)) U))',
            'other_flows_absent':'(= U 0)',
            'obligation_update':'(= E (+ D (ite (= A 1) Q 0) (ite (= P 1) (- Q) 0)))',
            'measured_inventory':'(=> (= V 1) (= S Q))'}
    check('base',base,True)
    rows = {}
    for name,val in scenarios.items():
        a,r,v,p = val
        h = cases([val]).replace(' R -1',' R (- 1)')
        pair(name,base,h,True,True)
        s0 = d0 = 10
        t,e = s0+r*10,d0+(a-p)*10
        rows[name] = [s0,t,d0,e]
        obs = base|{'fix_action':h,'opening_stock':'(= S 10)','opening_debt':'(= D 10)'}
        pair(name+'_example',obs,f'(and (= T {t}) (= E {e}))',True,False)
    # Exact external discriminators. Alternative flows or debt changes
    # release the inference if they are left unobserved.
    credit = base|{'observed_gain':'(= T (+ S Q))'}
    check('gain_base',credit,True)
    pair('gain_received',credit,'(= R 1)',True,False)
    pair('gain_payment',credit,'(= P 1)',True,True)
    settled = credit|{'debit_extinguished':'(= D (+ E Q))'}
    check('gain_settled',settled,True)
    pair('gain_discharge',settled,'(= P 1)',True,False)
    pair('gain_unmatched_flow',{k:v for k,v in credit.items() if k!='other_flows_absent'},
         '(= R 1)',True,True)
    unchanged = base|{'observed_balance':'(= T S)'}
    check('unchanged_base',unchanged,True)
    pair('unchanged_assessed',unchanged,'(= A 1)',True,True)
    pair('unchanged_stock',unchanged,'(= V 1)',True,True)
    pair('unchanged_flow',unchanged,'(= R 0)',True,False)
    loss = base|{'observed_loss':'(= S (+ T Q))'}
    check('loss_base',loss,True)
    pair('loss_issue',loss,'(= R (- 1))',True,False)
    # Minimax score, equal weights only for separating these histories,
    # not a prior over actions.
    tests = {'stock':(1,), 'debt':(3,), 'both':(1,3)}
    outcomes = {}
    for key,idx in tests.items():
        groups = {}
        for name,state in rows.items():
            value = '/'.join(str(state[i]-state[i-1]) for i in idx)
            groups.setdefault(value,[]).append(name)
        outcomes[key] = groups
    (out/'histories.json').write_text(json.dumps({'initial_final':rows,'partitions':outcomes},indent=1)+'\n')
    s.save()


def check():
    ref = HERE/'grain'
    with TemporaryDirectory() as tmp:
        out=Path(tmp)/'grain'
        run(out)
        for key in ('histories.json','cross.csv'):
            assert (out/key).read_bytes()==(ref/key).read_bytes()
        a,b=[json.loads((p/'results.json').read_text()) for p in (ref,out)]
        assert a['variables']==b['variables'] and a['cases'].keys()==b['cases'].keys()
        assert {p.stem for p in (ref/'queries').glob('*.smt2')}==set(a['cases'])
        for key,gold in a['cases'].items():
            now = b['cases'][key]
            assert now['status']==gold['status'] and now.get('conflict')==gold.get('conflict')
            file = 'queries/'+key+'.smt2'
            assert (ref/file).read_bytes()==(out/file).read_bytes()
            clauses = dict(re.findall(r'; ([^\n]+)\n\(assert (.*)\)',(ref/file).read_text()))
            def valid(values,keys):
                assert set(values)==set(a['variables'].split())
                assignment = {k:Fraction(v) for k,v in values.items()}
                assert all(ev(read(clauses[k]),assignment) is True for k in keys)
            if gold['status']=='sat':
                valid(gold['values'],clauses)
            else:
                conflict=set(gold['conflict'])
                assert conflict==set(gold['delete_one'])
                for omit,m in gold['delete_one'].items():
                    valid(m,conflict-{omit})
    print('Grain account transitions and attachment screen verified.')


if __name__=='__main__':
    if sys.argv[1:]==['--regenerate']:
        run(HERE/'grain')
    else:
        assert __debug__ and not sys.argv[1:]
        check()
