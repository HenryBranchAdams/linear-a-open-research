#!/usr/bin/env python3
"""Restricted livestock-graphic candidate screen, not a semantic census.

Includes AB85 as a graphical comparator; bare AB23 may be syllabic MU. These
are disclosed discovery over-inclusions. No missing animal quantity is imputed.
"""
from pathlib import Path
import argparse,hashlib,json
from screen_omissions import numeric_info,DAMAGE

ANIMALS=set('𐘐𐘑𐘒𐘓𐘔𐘕𐘖𐙄')

def run(corpus,out):
    b=corpus.read_bytes();d=json.loads(b);out.mkdir(parents=True,exist_ok=True);rows=[]
    for key,r in d.items():
        ts=r['transliteratedWords'];ws=r['words']
        if len(ts)!=len(ws):continue
        for i,w in enumerate(ws):
            clean=w.replace(DAMAGE,'')
            if not any(c in ANIMALS for c in clean):continue
            if not (len(clean)==1 or any(x in ts[i] for x in ['+','SUS','OVIS','CAP','BOS'])):continue
            j=i+1
            while j<len(ws) and (ts[j] in ['\n','𐄁'] or not ws[j].replace(DAMAGE,'')):j+=1
            nxt=ts[j] if j<len(ws) else None
            numeric=numeric_info(ws[j]) if j<len(ws) else None
            rows.append({'record':key,'token_index':i,'token':ts[i],'raw':w,'next':nxt,
                         'next_numeric':numeric is not None,'next_raw':ws[j] if j<len(ws) else None,
                         'prefix':ts[max(0,i-3):i],'suffix':ts[i+1:min(len(ts),i+6)],
                         'raw_local_damage':any(DAMAGE in x for x in ws[max(0,i-1):min(len(ws),j+1)]),
                         'source_qualification':r.get('source_qualification',{}),'support':r['support'],
                         'source_locator':f'corpus/discovery_snapshot.json#/{key}/words/{i}'})
    unnumbered=[r for r in rows if not r['next_numeric'] and r['support']=='Tablet']
    summary={'corpus_sha256':hashlib.sha256(b).hexdigest(),'graphic_candidate_occurrences':len(rows),
             'immediately_numerically_followed':sum(x['next_numeric'] for x in rows),
             'unnumbered_tablet_candidates':unnumbered,
             'definition':'Bare or explicit-plus-compound AB21–23 or AB85 tokens. AB23 and AB85 can have non-livestock functions; eligibility remains source-conditional.',
             'strongest_candidate':'PH(?)31b bare OVISm before a damaged next group; source reading SUS+SI[ or alternative modifying sheep differs from unqualified index AU-SI-RE.',
             'claim':'No clean independent shared-numeral multi-animal control was recovered by this restricted screen.',
             'limit':'A bounded search absence, not proof that such conventions did not exist. Mixed lexical logograms and source aliases can escape this filter; no ancient prevalence estimated.'}
    (out/'livestock_screen.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    (out/'livestock_screen_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:summary[k] for k in ['graphic_candidate_occurrences','immediately_numerically_followed','unnumbered_tablet_candidates']},ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--corpus',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.corpus,a.output)
