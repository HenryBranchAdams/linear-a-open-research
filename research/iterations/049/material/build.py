import re,csv
from collections import Counter
from pathlib import Path
d=Path(__file__).parent
rows=[]
for r in csv.DictReader((d/'frame.psv').open(),delimiter='|'):
    key,number=re.fullmatch('([A-Z]+)([0-9]+)',r['key']).groups()
    form=r['form']
    frame={'PK27':'supplement','PK28':'supplement','KAN1':'disputed','KO1':'base','NE1':'unresolved','ZO1':'provisional','IO1':'unresolved'}.get(r['key'],'catalogue')
    srf={'T':'top','L':'lateral','':''}[r['surface']]
    plan={'R':'rectilinear','C':'circular','':''}[r['plan']]
    mat={'s':'serpentine','m':'marble','l':'limestone','t':'steatite','a':'alabaster','c':'chlorite','':''}[r['material'].strip()]
    t={'table':'1','cup':'0','ladle':'0','jar':'0','box':'0','uncertain implement':'0'}.get(form,'')
    rows.append(dict(id=key+' Za '+number,key=key+'Za'+number,frame=frame,museum=r['museum'],form=form,table=t,plan=plan,surface=srf,material=mat,context=r['context'],cavities=r['cavities'],references=r['references'],notes=r['notes']))
with (d/'outcomes.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
assert len(set(row['id'] for row in rows))==len(rows)==55
for k in ('frame','table','plan','surface','material','context','cavities'):
    print(k,Counter(row[k] for row in rows if row['frame'] in ['catalogue','supplement']))
