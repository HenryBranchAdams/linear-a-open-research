#!/usr/bin/env python3
"""Iteration 29: reproducible descriptive ritual-pattern and uncertainty audit.

No phonetic translations or inferred participant identities enter the scan.
Run from any cwd. Snapshot stays immutable. Source corrections are explicit.
"""
from pathlib import Path
import json, hashlib, itertools, re
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/discovery_snapshot.json'
DAMAGE = chr(0x1076B)
FAMILIES = {
    'A': ['A-TA-I-*301-WA-JA','A-TA-I-*301-WA-E','JA-TA-I-*301-U-JA'],
    'J': ['JA-SA-SA-RA-ME','A-SA-SA-RA-ME','JA-SA-SA-RA-MA-NA'],
    'U': ['U-NA-KA-NA-SI','U-NA-RU-KA-NA-SI','U-NA-RU-KA-NA-TI','U-NA-RU-KA-JA-SI'],
    'I': ['I-PI-NA-MA','I-PI-NA-MI-NA'],
    'S': ['SI-RU-TE'],
}
LOOKUP = {t:f for f,ts in FAMILIES.items() for t in ts}
SOURCE_FLAGS = {
 ('PKZa27','JA-SA-SA-RA-ME'): 'Two SA signs depend partly on formula-conditioned restoration; 2017 pp.75,77-78.',
 ('PKZa27','U-NA-KA-NA-SI'): 'Source has U(dot)-NA-KA-[ or U(dot)-NA-KA-NA(dot)[; U/DE reading debated; final NA-SI not preserved. 2017 pp.76-79.',
}

def entries(record, split_logogram=False, line_join=False):
    """Return lexical-index entries; retain original sequence positions and damage."""
    vals=[]
    for n,(token,raw) in enumerate(zip(record['transliteratedWords'],record['words'])):
        if token in ('\n','𐄁') or not token.strip(): continue
        if split_logogram and token.endswith(('-OLIV','-OLE')):
            left,right=token.rsplit('-',1)
            vals.extend([dict(token=left,raw=raw[:-1],position=n,operation='split attached logogram'),
                         dict(token=right,raw=raw[-1:],position=n+.5,operation='split attached logogram')])
        else:
            vals.append(dict(token=token,raw=raw,position=n,operation='original'))
    if not line_join: return vals
    out=[]; n=0
    while n<len(vals):
        if n+1<len(vals):
            a,b=vals[n:n+2]; left=int(a['position']); right=int(b['position'])
            between=record['transliteratedWords'][left+1:right]
            combined=a['token']+'-'+b['token']
            if combined in LOOKUP and between and all(x=='\n' for x in between):
                out.append(dict(token=combined,raw=a['raw']+b['raw'],position=a['position'],
                                operation='joined across linebreak without word divider'))
                n+=2; continue
        out.append(vals[n]); n+=1
    return out

def scan(data, line_join=False, split_logogram=False, strict=False, source_correction=False):
    occurrences=[]; rows=[]
    for rid,record in data.items():
        seq=entries(record,split_logogram,line_join)
        hits=[]
        for lex_index,e in enumerate(seq):
            family=LOOKUP.get(e['token'])
            if family is None: continue
            source_flag=SOURCE_FLAGS.get((rid,e['token']))
            flagged=DAMAGE in e['raw'] or any(x in e['token'] for x in '[]?')
            if strict and (flagged or (source_correction and source_flag)): continue
            hit=dict(record=rid,support=record['support'],site=re.match('[A-Z]+',rid).group(),
                     lexical_index=lex_index,family=family,raw_damage=flagged,
                     source_flag=source_flag,**e)
            occurrences.append(hit); hits.append(hit)
        if hits: rows.append(dict(record=rid,support=record['support'],sequence=[h['family'] for h in hits],
                                 tokens=[e['token'] for e in seq],hits=hits))
    pairs={}
    for a,b in itertools.combinations(FAMILIES,2):
        forward=[]; reverse=[]; adjacent=[]
        for row in rows:
            ah=[h for h in row['hits'] if h['family']==a]; bh=[h for h in row['hits'] if h['family']==b]
            if not ah or not bh: continue
            # Each present family occurs once in these records; explicit assert prevents silent first-hit bias.
            assert len(ah)==len(bh)==1
            if ah[0]['position']<bh[0]['position']:
                forward.append(row['record'])
                if bh[0]['lexical_index']==ah[0]['lexical_index']+1: adjacent.append(row['record'])
            else: reverse.append(row['record'])
        pairs[a+'->'+b]={'forward_records':forward,'reverse_records':reverse,'adjacent_forward_records':adjacent}
    return {'record_count':len(rows),'occurrence_count':len(occurrences),
            'family_counts':{f:sum(o['family']==f for o in occurrences) for f in FAMILIES},
            'family_supports':{f:dict(Counter(o['support'] for o in occurrences if o['family']==f)) for f in FAMILIES},
            'family_sites':{f:sorted(set(o['site'] for o in occurrences if o['family']==f)) for f in FAMILIES},
            'pairs':pairs,'records':rows,'occurrences':occurrences}

def main():
    initial_hash=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    data=json.loads(SOURCE.read_text())
    modes={
        'normalized_exact':{},
        'raw_unflagged_exact':{'strict':True},
        'source_corrected_exact':{'strict':True,'source_correction':True},
        'expanded_boundary_branch':{'line_join':True,'split_logogram':True},
        'expanded_source_corrected':{'line_join':True,'split_logogram':True,'strict':True,'source_correction':True},
    }
    results={name:scan(data,**args) for name,args in modes.items()}
    candidate_labels=['JA-I-NWA-ZA','PA₃-NI-WI','TU-RU-SA','I-DA-A','O-SU-QA-RE','JA-DI-KI-TU','A-DI-KI-TE','A-DI-KI-TE-TE']
    label_occurrences={label:[{'record':rid,'support':v['support'],'raw_damage':DAMAGE in raw}
                              for rid,v in data.items() for t,raw in zip(v['transliteratedWords'],v['words']) if t==label]
                       for label in candidate_labels}
    checks=[]
    def check(label,condition):
        checks.append({'check':label,'passed':bool(condition)})
        assert condition,label
    check('source has 1721 records',len(data)==1721)
    check('parallel raw/transliterated lengths for all records with transliteration',all(not v['transliteratedWords'] or len(v['words'])==len(v['transliteratedWords']) for v in data.values()))
    check('PK27 corrected excludes J and U exact full tokens',not any(o['record']=='PKZa27' for o in results['source_corrected_exact']['occurrences']))
    check('SY4 contains exactly A family',next(r['sequence'] for r in results['normalized_exact']['records'] if r['record']=='SYZa4')==['A'])
    check('metal pin J retained in strict corrected mode',any(o['record']=='PLZf1' and o['family']=='J' for o in results['source_corrected_exact']['occurrences']))
    check('strict correction cannot increase incidence',results['source_corrected_exact']['occurrence_count']<=results['raw_unflagged_exact']['occurrence_count']<=results['normalized_exact']['occurrence_count'])
    check('normalization branch recovers attached U in SY2',any(o['record']=='SYZa2' and o['family']=='U' for o in results['expanded_source_corrected']['occurrences']))
    check('baseline remains unchanged',hashlib.sha256(SOURCE.read_bytes()).hexdigest()==initial_hash)
    out={'iteration':29,'input_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
         'record_count':len(data),'unscannable_missing_transliteration':[r for r,v in data.items() if not v['transliteratedWords']],
         'support_counts':dict(Counter(v['support'] for v in data.values())),
         'families_are_graphical_comparison_sets_not_proven_lexemes':FAMILIES,
         'damage_marker':{'codepoint':'U+1076B','note':'Raw absence does not certify completeness or reading certainty.'},
         'source_corrections':[{'record':r,'token':t,'reason':why} for (r,t),why in SOURCE_FLAGS.items()],
         'modes':results,
         'candidate_participant_labels_exact_corpus_occurrences':label_occurrences,
         'spatial_order_caution':{'IOZa9':'Published text is diverging; serialized token order is not secure linguistic precedence. All its target tokens fail the marker-filtered branch anyway.'},
         'complete_inscription_control':{'record':'SYZa4','source':'Olivier, The development of Cypriot syllabaries, 2013, pp.8-9, fig.1.1; cites Muhly and Olivier 2008 pp.207-208',
          'tokens':data['SYZa4']['transliteratedWords'],'interpretation':'Canonical J/U/I/S strings are absent in a published complete inscription beginning with A. No inference that semantic roles or a clausal verb are absent.'},
         'checks':checks,
         'statistical_scope':'Descriptive counts only. Formula families chosen after inspection and literature; no significance test or decipherment probability.'}
    path=ROOT/'results/ritual_alternative.json'; path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({m:{'records':v['record_count'],'occurrences':v['occurrence_count'],'families':v['family_counts'],
                            'pairs':{p:[len(x['forward_records']),len(x['reverse_records']),len(x['adjacent_forward_records'])] for p,x in v['pairs'].items()}}
                      for m,v in results.items()},ensure_ascii=False,indent=2))
    print('Validation checks:',sum(x['passed'] for x in checks),'/',len(checks))

if __name__=='__main__': main()
