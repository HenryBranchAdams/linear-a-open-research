"""Offline, exact sign-string screening plus a deliberately bounded source audit.

No language-family mapping, English translation, or significance test is performed.
"""
from __future__ import annotations
import csv
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
NONLEXICAL = {'GRA','VIN','OLE','OLIV','AROM','CYP','VIR','HIDE','TELA','VS'}
TOKEN = re.compile(r'(?:[A-Z]{1,3}[23]?|\*[0-9]{2,3}[A-Z]?)\Z')

def eligible(label: str) -> bool:
    """Syntactic eligibility only. Does NOT establish that a label is a word."""
    return all(TOKEN.fullmatch(t) and t not in NONLEXICAL for t in label.split('-'))

def insertion_alignments(short: tuple[str,...], long: tuple[str,...]) -> list[dict[str,Any]]:
    if len(long) != len(short)+1:
        return []
    out=[]
    for i,sign in enumerate(long):
        if long[:i]+long[i+1:] == short:
            out.append(dict(inserted=sign,position=i,
                kind='prefix' if i==0 else 'suffix' if i==len(long)-1 else 'internal'))
    return out

def screen(rows: list[dict[str,Any]]) -> tuple[dict[tuple[str,...],int],list[dict[str,Any]]]:
    lookup={tuple(r['label'].split('-')):int(r['id']) for r in rows if eligible(r['label'])}
    pairs=[]
    for long,lid in lookup.items():
        for i,sign in enumerate(long):
            short=long[:i]+long[i+1:]
            if len(short)<2 or short not in lookup:
                continue
            pairs.append(dict(short_id=lookup[short],short='-'.join(short),long_id=lid,
                long='-'.join(long),inserted=sign,position=i,
                kind='prefix' if i==0 else 'suffix' if i==len(long)-1 else 'internal',
                short_length=len(short)))
    return lookup,pairs

def complete_unqualified(record: dict[str,Any]) -> bool:
    """Usable as a complete edited form, not independently certified epigraphy."""
    return not any((record['left_open'],record['right_open'],
        record['uncertain_positions'],record['restored_positions'],record['segmentation_ambiguous']))

def write_csv(path: Path, rows: list[dict[str,Any]]) -> None:
    if not rows:
        raise ValueError(f'No records for {path.name}')
    with path.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)

def strict_na_audit(pairs: list[dict[str,Any]]) -> list[dict[str,Any]]:
    """Only two candidates have both-side contextual checks in this small audit."""
    notes={
       ('*333-DI-SU-KA','*333-DI-NA-SU-KA'):
         ('complete_as_edited','HTWc3009;HTWc3010',
          'Known comparison. Same seal and four impressions; hand 109?; reverse fields differ. Grammar not established.'),
       ('TA-TI','TA-NA-TI'):
         ('complete_as_edited','HT26;HT97;HT7;HT10;HT98',
          'Short-string candidate survives. Different account contexts and variable quantities; common grammatical operation unestablished.'),
       ('U-NA-KA','U-NA-KA-NA'):
         ('not_two_complete_forms','PKZa20;TLZa1',
          'Both compared endpoints are broken; TL Za 1 also marks NA doubtful and restores SI after it.')
    }
    out=[]
    for p in pairs:
        if p['inserted']!='NA':continue
        status,sources,note=notes.get((p['short'],p['long']),('index_only','','Not fully source-audited in this pass; no lexical or grammatical claim.'))
        out.append({**p,'audit_status':status,'sources':sources,'note':note})
    return out

def ht104_models(records: dict[str,dict[str,Any]]) -> dict[str,Any]:
    ids=['ht104a','ht104b','ht104c']
    rows=[]
    for rid in ids:
        r=records[rid]; signs=r['signs']; assert signs[-1]=='TI'
        bound=['-'.join(signs)]
        separate=['-'.join(signs[:-1]),'TI']
        rows.append(dict(record=rid,bound_suffix_tokens=bound,separate_sign_tokens=separate,
             same_sign_sequence=tuple('-'.join(bound).split('-'))==tuple('-'.join(separate).split('-')),
             quantity=r['quantity'],uncertain_sign_positions=r['uncertain_positions'],quantity_uncertain=r['quantity_uncertain']))
    # Conditional on two occurrences of the same fraction J and an accurate total:
    # 45+J + 20+J + 29 = 95, hence J=(95-94)/2.
    j=(Fraction(95)-sum(map(Fraction,[45,20,29])))/2
    return dict(rows=rows,conditional_equation='94 + 2*J = 95',conditional_J=str(j),
        total_if_readings_accepted=str(Fraction(45)+j+Fraction(20)+j+Fraction(29)),
        suffix_model_total='95',separate_sign_model_total='95',
        qualification='J=1/2 here is a known-value arithmetic check, not a new fraction decipherment. The second J and some syllabic signs are doubtful. No inference selects a suffix, logogram, or English verb.')

def mixed_edge_cores(lookup: dict[tuple[str,...],int], min_core: int=3, min_forms: int=3) -> list[dict[str,Any]]:
    """Exploratory index screen; parameters chosen after noticing KU-MI-NA.

    A proper contiguous substring must have >=3 distinct longer forms,
    >=2 left and >=2 right contexts, and an empty context on each side in
    at least one (possibly different) longer form. The bare core itself
    does not count as an extension. This is NOT a morphology or significance test.
    """
    groups=defaultdict(list)
    for word,wid in lookup.items():
        for i in range(len(word)):
            for j in range(i+min_core,len(word)+1):
                if i==0 and j==len(word): continue
                groups[word[i:j]].append(dict(form='-'.join(word),id=wid,
                    left=list(word[:i]),right=list(word[j:])))
    out=[]
    for core,entries in groups.items():
        left={tuple(e['left']) for e in entries};right={tuple(e['right']) for e in entries}
        if len({e['form'] for e in entries})>=min_forms and len(left)>=2 and len(right)>=2 and () in left and () in right:
            out.append(dict(core='-'.join(core),bare_label_in_index=core in lookup,
                distinct_extended_forms=len({e['form'] for e in entries}),
                forms=sorted(entries,key=lambda e:e['form'])))
    return sorted(out,key=lambda r:r['core'])

def kumina_audit(records: dict[str,dict[str,Any]]) -> dict[str,Any]:
    core=('KU','MI','NA'); rows=[]
    for rid in ['za10_akumina','za10_adukumina','wc14','ht54']:
        r=records[rid];w=tuple(r['signs'])
        locations=[i for i in range(len(w)-len(core)+1) if w[i:i+len(core)]==core]
        assert len(locations)==1
        i=locations[0]
        rows.append(dict(record=rid,document=r['document'],line=r['line'],form='-'.join(w),
            left=list(w[:i]),core='-'.join(core),right=list(w[i+len(core):]),
            complete_unqualified_as_edited=complete_unqualified(r),quantity=r['quantity'],
            quantity_kind=r.get('quantity_kind'),following_sign=r.get('following_sign'),
            seal=r.get('seal'),source=r['source']))
    return dict(rows=rows,complete_form_count=sum(r['complete_unqualified_as_edited'] for r in rows),
        claimed_action=None,claimed_participant_role=None,claimed_English_meaning=None,
        conditional_predictions=['A-KU-MI-NA-QE','A-DU-KU-MI-NA-QE'],
        qualification='These predicted strings are unattested in this index and depend on independent combinability of the conjectured left and right material. No failure to find them disproves the family in this small corpus. Nagy already proposed ku-mi-na=cumin; we neither adopt that meaning nor claim first identification of this base.')

def run() -> None:
    (ROOT/'results').mkdir(exist_ok=True)
    with (ROOT/'data/screening_index.csv').open(encoding='utf-8') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==1019 and len({r['id'] for r in rows})==1019
    lookup,pairs=screen(rows)
    mixed=mixed_edge_cores(lookup)
    sensitivity=[]
    for length in [2,3,4]:
        for forms in [3,4]:
            found=mixed_edge_cores(lookup,length,forms)
            sensitivity.append(dict(min_core_length=length,min_extended_forms=forms,candidate_count=len(found),candidates=[x['core'] for x in found]))
    unique={}
    for p in pairs:
        key=(p['short'],p['long'])
        if key not in unique:
            unique[key]=dict(short_id=p['short_id'],short=p['short'],long_id=p['long_id'],long=p['long'],inserted=p['inserted'],positions=[],kinds=[],short_length=p['short_length'])
        unique[key]['positions'].append(p['position'])
        unique[key]['kinds'].append(p['kind'])
    distinct=[{**v,'positions':';'.join(map(str,v['positions'])),'kinds':';'.join(v['kinds'])} for v in unique.values()]
    audit=strict_na_audit(pairs)
    record_list=json.loads((ROOT/'data/critical_records.json').read_text())
    rec={r['id']:r for r in record_list}
    summary=dict(source_index_entries=len(rows),screenable_unique_labels=len(lookup),
        excluded_or_noneligible_labels=len(rows)-len(lookup),placeholder_count=sum(r['label'].startswith('EXCLUDED_') for r in rows),
        candidate_alignments=len(pairs),distinct_candidate_pairs=len(distinct),
        NA_candidate_pairs=len(audit),NA_placement_counts=dict(Counter(p['kind'] for p in audit)),
        NA_internal_short_at_least_3=[p for p in pairs if p['inserted']=='NA' and p['kind']=='internal' and p['short_length']>=3],
        critical_records=len(rec),mixed_edge_core_candidates=[x['core'] for x in mixed],NA_audit_counts=dict(Counter(p['audit_status'] for p in audit)),
        limits='Complete search within a derived 1019-label inventory, not a complete critical corpus. No p-value, discovery priority, or English translation follows.')
    source_audit=[]
    for a,b in [('wc9','wc10'),('ht26','ht7'),('pk20','tl1')]:
        ra,rb=rec[a],rec[b]
        source_audit.append(dict(short_record=a,long_record=b,alignment=insertion_alignments(tuple(ra['signs']),tuple(rb['signs'])),
            short_complete_unqualified=complete_unqualified(ra),long_complete_unqualified=complete_unqualified(rb),
            independently_supported_meaning=None))
    za=[]
    for a,b in [('za10_tanate','za10_atanate'),('za10_akumina','za10_adukumina')]:
        ra,rb=rec[a],rec[b]
        za.append(dict(short_record=a,long_record=b,alignment=insertion_alignments(tuple(ra['signs']),tuple(rb['signs'])),
            same_document=ra['document']==rb['document'],same_assigned_scribe=ra['scribe']==rb['scribe'],
            same_editorial_record_class=ra['record_class']==rb['record_class'],
            same_quantity=ra['quantity']==rb['quantity'],quantities=[ra['quantity'],rb['quantity']],
            semantic_roles_identified=False))
    quantities=[dict(record=rid,form='-'.join(rec[rid]['signs']),quantity=rec[rid]['quantity']) for rid in ['ht26','ht97','ht7','ht10','ht98']]
    write_csv(ROOT/'results/screened_pairs.csv',pairs)
    write_csv(ROOT/'results/distinct_pairs.csv',distinct)
    write_csv(ROOT/'results/na_candidate_ledger.csv',audit)
    write_csv(ROOT/'results/tati_quantity_contexts.csv',quantities)
    for name,data in [('threshold_sensitivity',sensitivity),('mixed_edge_cores',mixed),('kumina_family_audit',kumina_audit(rec)),('screen_summary',summary),('critical_pair_audit',source_audit),('za10_controls',za),('ht104_segmentation_models',ht104_models(rec))]:
        (ROOT/f'results/{name}.json').write_text(json.dumps(data,indent=2,ensure_ascii=False))
    print(json.dumps(summary,indent=2))

if __name__=='__main__':run()
