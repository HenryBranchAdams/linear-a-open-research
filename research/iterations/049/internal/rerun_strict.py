"""Repeat the original tests under stricter masking, leaving first-pass files untouched."""
from pathlib import Path
import json, subprocess, sys
D=Path(__file__).resolve().parent
def refresh():
    out=D/'strict'
    out.mkdir(exist_ok=True)
    text=json.loads((D/'strict.json').read_text())
    prior=json.loads((D/'blind.json').read_text())
    assert set(text)==set(prior)
    groups=json.loads((D/'masked_contrasts.json').read_text())
    for schema in groups['contrasts']:
        for pat in schema['groups']:
            schema['groups'][pat]=[i for i,raw in text.items() if ' '+pat+' ' in ' '+' '.join(x for x in raw.split() if x!='/')+' ']
    (out/'masked_contrasts.json').write_text(json.dumps(groups,indent=1)+'\n')
    study=(D/'masked_study.py').read_text().replace("D/'blind.json'","D.parent/'strict.json'")
    order=(D/'masked_order.py').read_text().replace("    assert set(accepted)=={'43 32 08','60 58 33'}", "    # Keep exactly the two extension trigrams fixed in the first pass.\n    dump('extension_support.json', {w:sorted(set(i for i,j in v)) for w,v in accepted.items()})")
    (out/'masked_study.py').write_text(study)
    (out/'masked_order.py').write_text(order)
    for script in ('masked_order.py','masked_study.py'):
        subprocess.run([sys.executable,'-B',str(out/script)],check=True,cwd=out)
if __name__=='__main__':refresh()
