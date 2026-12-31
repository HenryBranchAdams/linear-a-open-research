"""Selected GORILA I accounts. Run with Python 3, no downloads or dependencies."""
from fractions import Fraction as F
from itertools import product
import json

# Data are ordered numerals in the blocks defined in REPORT.md. Not a corpus census.
# (printed page, entries, target, target marker, scope note)
cases = {
    "HT 1": (3, [70,52,109,105],197,"KI-RO","target precedes four amounts"),
    "HT 88": (139,[1]*6,6,"KU-RO","after blank and KI-RO"),
    "HT 89": (141,[23,22,24,13,5],87,"KU-RO","qualified reading, first block"),
    "HT 94a": (151,[62,20,7,18,4],110,"KU-RO","first block after edits"),
    "HT 94b": (153,[1]*5,5,"KU-RO","after KI-RO, damaged 5[ read as exactly 5"),
    "HT 117a": (197,[1]*10,10,"KU-RO","after KI-RO through ruled boundary"),
    "HT 119": (203,[34,68,13,10,7,7,10,2,8],160,"KU-RO","lead reading 68"),
    "HT 119 variant": (203,[34,69,13,10,7,7,10,2,8],160,"KU-RO","unlikely 69 sensitivity"),
}
before88 = [20,6,7]
main100, ki100, close100 = [58,None,12,5,16],2,97
ki118, close118 = [10,4,1],30
signs = (-1,0,1)

def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))

def nearest(items,target,alphabet=signs):
    best,words = None,[]
    for w in product(alphabet,repeat=len(items)):
        r = dot(w,items)-target
        if best is None or abs(r)<best:
            best,words = abs(r),[]
        if abs(r)==best:
            words.append(w)
    return dict(tested=len(alphabet)**len(items),min_abs_error=best,solutions=len(words) if best==0 else 0,
                nearest_vectors=words,nearest_values=sorted(set(dot(w,items) for w in words)))

def run():
    out = {}
    series = out['blocks'] = {}
    for name,(page,values,target,marker,note) in cases.items():
        series[name] = dict(printed_page=page,entries=values,target=target,marker=marker,note=note,
                            raw_sum=sum(values),signed=nearest(values,target),unsigned=nearest(values,target,(0,1)))
    for key in ('HT 88','HT 94b','HT 117a','HT 89'):
        assert series[key]['signed']['nearest_vectors']==[(1,)*len(cases[key][1])]
    for key,z in [('HT 1',196),('HT 94a',111),('HT 119',159)]:
        assert series[key]['signed']['min_abs_error']==1 and series[key]['signed']['nearest_values']==[z]
    assert series['HT 119 variant']['signed']['solutions']==1
    all88 = before88+cases['HT 88'][1]
    out['whole88'] = dict(entries=all88,unsigned=nearest(all88,6,(0,1)))
    assert out['whole88']['unsigned']['solutions']==2
    # An exact latent-account witness for each status and direction.
    # The same hypothesis applies to every entry and to all three rosters.
    twins = out['semantic_witnesses'] = []
    for status,direction in product(('delivered','outstanding'),('in','out')):
        witness = dict(status=status,direction_relative_to_centre=direction,ledgers={})
        for key in ('HT 88','HT 94b','HT 117a'):
            _,items,total,_,_ = cases[key]
            delivered = [q*(1 if status=='delivered' else 2) for q in items]
            outstanding = [3*q-p for q,p in zip(items,delivered)]
            read = delivered if status=='delivered' else outstanding
            assert read==items and sum(read)==total
            witness['ledgers'][key] = dict(commitment=3*total,delivered=sum(delivered),
                                         outstanding=sum(outstanding),observed=total)
        twins.append(witness)
    # Single KI, kept apart from KI-RO. HT 100 unknown g, with lead 58?.
    gap0 = close100-sum(x for x in main100 if x is not None)
    k = sum(ki118)
    out['short_KI'] = dict(HT100=dict(page=165,main=main100,KI=ki100,close=close100,
                            gap_by_slope={str(h):gap0-ki100*h for h in signs}),HT118=[])
    for a in (4,5):
        main = [15,6,a,10]
        d = sum(main)-close118
        slope = F(-d,k)
        g = gap0-ki100*slope
        assert g.denominator>1
        # Minimize max error over all real slopes and all integer n.
        # The closest integer to 2d/15 must be its floor or ceiling.
        floor = (ki100*d)//k
        n = min((floor,floor+1),key=lambda t:abs(ki100*d-k*t))
        best = F(abs(ki100*d-k*n),ki100+k)
        h = F(-d-n,k+ki100)
        assert max(abs(d+k*h),abs(n+ki100*h))==best and n+gap0>=0
        # GORILA's trace-compatible 4 + f (0 <= counted f < 1), with lead 58.
        # The best scalar equalizes and opposes the two residuals.
        # The error is affine and decreases strictly with f until the excluded endpoint 1.
        trace = {}
        for f in (F(0),F(1,2),F(1)):
            n_trace = 4+f-gap0
            h_trace = F(-d-n_trace,k+ki100)
            bound = abs(ki100*d-k*n_trace)/(ki100+k)
            assert bound==max(abs(d+k*h_trace),abs(n_trace+ki100*h_trace)) and bound>1
            trace[str(f)]=dict(slope_for_100_alone=-n_trace/ki100,minimax_slope=h_trace,
                               error=bound,limit_only=(f==1))
        possible = [s for s in product(signs, repeat=len(ki118)) if dot(s,ki118)==-d]
        deductions = [s for s in possible if max(s)<=0]
        assert not any(len(set(s))==1 for s in possible)
        assert deductions==([(0,-1,-1)] if a==4 else [])
        # If surviving KI total is 15, all three paired rows must participate
        # in that column. Require the same scope in the main column.
        shared=[]
        for mask in product((0,1),repeat=4):
            if dot(mask[:3],ki118)!=15:
                continue
            coefficient=F(close118-dot(mask,main),k)
            required_gap=gap0-ki100*coefficient
            shared.append(dict(rows=mask,slope=coefficient,HT100_gap=required_gap))
            assert required_gap.denominator>1
        out['short_KI']['HT118'].append(dict(page=201,main=main,KI=ki118,close=close118,
            residual_by_slope={str(h):d+h*k for h in signs},exact_slope=slope,required_HT100_gap=g,
            minimax=dict(error=best,slope=h,gap=gap0+n),gap_4_plus_counted_fraction=trace,
            signed_KI_solutions=possible,
            subtraction_only=deductions,shared_row_scopes_if_KI_total_15=shared,
            unsigned_main_if_independent=nearest(main,close118,(0,1))))
    return out

if __name__=='__main__':
    print(json.dumps(run(),indent=2,default=str))
