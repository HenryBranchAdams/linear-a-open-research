"""Boundary-aware candidate screening. No phonetic decipherment or English decoding.

All searches are exhaustive only within the packaged derived index and the stated
parameter bounds. Source audits are deliberately smaller than that index.
"""
from __future__ import annotations
import csv, hashlib, itertools, json, re
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

ROOT=Path(__file__).resolve().parents[1]
NONLEXICAL={'GRA','VIN','OLE','OLIV','AROM','CYP','VIR','HIDE','TELA','VS'}
SIGN=re.compile(r'(?:[A-Z]{1,3}[23]?|\*[0-9]{2,3}[A-Z]?)\Z')
Word=tuple[str,...]
def eligible(label:str)->bool:
    return bool(label) and all(SIGN.fullmatch(t) and t not in NONLEXICAL for t in label.split('-'))
def strict_observation(o:dict[str,Any])->bool:
    return (o['left_boundary']=='closed_as_edited' and o['right_boundary']=='closed_as_edited'
        and not o['doubtful_positions'] and not o['restored_positions'] and not o['segmentation_disputed'])
def words_from_index(rows:Iterable[dict[str,str]])->set[Word]:
    return {tuple(r['label'].split('-')) for r in rows if eligible(r['label'])}
def s(w:Word)->str:return '-'.join(w)
def contexts(words:set[Word],min_core:int=2,max_edge:int=2)->dict[Word,set[tuple[Word,Word]]]:
    if min_core<1 or max_edge<0:raise ValueError('Invalid core or edge bound')
    out=defaultdict(set)
    for w in words:
        for left in range(max_edge+1):
            for right in range(max_edge+1):
                if len(w)-left-right<min_core:continue
                end=len(w)-right
                out[w[left:end]].add((w[:left],w[end:]))
    return dict(out)
def rectangles(words:set[Word],min_core:int=2,max_edge:int=2)->list[dict[str,Any]]:
    out=[]
    for core,edges in sorted(contexts(words,min_core,max_edge).items()):
        ps=sorted({p for p,r in edges});rs=sorted({r for p,r in edges})
        for p1,p2 in itertools.combinations(ps,2):
            for r1,r2 in itertools.combinations(rs,2):
                cells={(p,r) for p in (p1,p2) for r in (r1,r2)}
                if not cells<=edges:continue
                out.append(dict(core=s(core),prefixes=[s(p1),s(p2)],suffixes=[s(r1),s(r2)],
                    forms=[s(p+core+r) for p in (p1,p2) for r in (r1,r2)]))
    return out

def cells_have_rectangle(cells:set[tuple[str,str]])->bool:
    ps={p for p,r in cells};rs={r for p,r in cells}
    return any(all((p,r) in cells for p in (a,b) for r in (x,y))
        for a,b in itertools.combinations(ps,2) for x,y in itertools.combinations(rs,2))

def minimum_rectangle_completions(cells:set[tuple[str,str]],prefixes:list[str],suffixes:list[str])->dict[str,Any]:
    missing=sorted(set(itertools.product(prefixes,suffixes))-cells)
    for k in range(len(missing)+1):
        found=[list(c) for c in itertools.combinations(missing,k) if cells_have_rectangle(cells|set(c))]
        if found:return dict(minimum_additional_cells=k,completions=found)
    return dict(minimum_additional_cells=None,completions=[])

def suffix_pairs(words:set[Word],suffix:str,min_base:int=2)->list[dict[str,str]]:
    out=[]
    for w in sorted(words):
        if w[-1:]==(suffix,) and len(w)-1>=min_base and w[:-1] in words:
            out.append(dict(short=s(w[:-1]),long=s(w),suffix=suffix))
    return out

def dump(name:str,data:Any)->None:
    (ROOT/'results'/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def write_csv(name:str,rows:list[dict[str,Any]])->None:
    if not rows:raise ValueError('Refusing empty CSV '+name)
    with (ROOT/'results'/name).open('w',newline='',encoding='utf-8') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)

def run()->dict[str,Any]:
    (ROOT/'results').mkdir(exist_ok=True)
    with (ROOT/'data/screening_index.csv').open(encoding='utf-8') as f:idx=list(csv.DictReader(f))
    words=words_from_index(idx)
    observations=json.loads((ROOT/'data/observations.json').read_text())
    byid={o['id']:o for o in observations}
    assert len(byid)==len(observations),'Duplicate observation ID'
    issues=json.loads((ROOT/'data/grid_boundary_audit.json').read_text())
    disputed={x['label'] for x in issues}
    allrect=rectangles(words)
    audit=[]
    for r in allrect:
        needs=sorted(set(r['forms'])&disputed)
        audit.append({**r,'unsupported_complete_form_cells_in_audited_sources':needs,
            'supported_by_this_audit':not bool(needs)})
    masked={w for w in words if s(w) not in disputed}
    sensitive=[]
    for min_core in (2,3,4):
        for edge in (1,2,3):
            raw=rectangles(words,min_core,edge);clean=rectangles(masked,min_core,edge)
            sensitive.append(dict(min_core=min_core,max_edge=edge,raw_rectangles=len(raw),
                distinct_raw_four_form_sets=len({tuple(sorted(r['forms'])) for r in raw}),
                after_three_label_mask=len(clean)))
    dump('rectangle_audit.json',audit);dump('rectangle_sensitivity.json',sensitive)

    # This is a proof about a finite incidence table, NOT about a whole language.
    cells={('A',''),('A-DU',''),('','QE')}
    completions=minimum_rectangle_completions(cells,['','A','A-DU'],['','QE'])
    completion_words=[]
    for c in completions['completions']:
        completion_words.append(['-'.join(x for x in (p,'KU-MI-NA',r) if x) for p,r in c])
    kumina=dict(core='KU-MI-NA',prefixes=['','A','A-DU'],suffixes=['','QE'],
        observed_cells=sorted(cells),closed_rectangle_present=cells_have_rectangle(cells),
        **completions,minimum_sets_as_word_forms=completion_words,
        single_new_cell_suffices=False,
        unobserved_in_packaged_index=sorted({'-'.join(x for x in (p,'KU-MI-NA',r) if x)
            for c in completions['completions'] for p,r in c
            if tuple('-'.join(x for x in (p,'KU-MI-NA',r) if x).split('-')) not in words}),
        assumptions=['The modern cross-face KU-MI-NA-QE is provisionally treated as one word.',
        'The three proposed prefix categories and two ending categories describe comparable formations.',
        'The criterion is a fully observed 2x2 rectangle, not the only legitimate evidence of morphology.'],
        meaning_established=False)
    dump('kumina_completion_test.json',kumina)

    # Evaluate every bare/extended match in the specified screen for each suffix.
    selected={
      ('KA-PA','KA-PA-QE'):('ht6_kapa','ht6_kapaqe'),
      ('SA-RO','SA-RO-QE'):(None,'ht73_saroqe'),
      ('A-SA-SA-RA','A-SA-SA-RA-ME'):('pk4_asasara','pk11_asasarame'),
      ('JA-SA-SA-RA','JA-SA-SA-RA-ME'):('io16_face_a','io6_jasasara'),
      ('I-JA-PA','I-JA-PA-ME'):('io5_ijapa','kh7_ijapame'),
      ('A-RA-TU','A-RA-TU-ME'):('za7_aratu','wc3024_aratume'),
      ('DU-RE-ZA','DU-RE-ZA-SE'):('kh20_dureza','za10_durezase_b'),
      ('RU-MA-TA','RU-MA-TA-SE'):('ht29_rumata','za20_rumatase'),
    }
    pairs=[]
    for suffix,min_base in [('QE',2),('ME',3),('SE',3)]:
        for p in suffix_pairs(words,suffix,min_base):
            rid1,rid2=selected[(p['short'],p['long'])]
            o1=byid[rid1] if rid1 else None;o2=byid[rid2]
            qualifies=bool(o1 and strict_observation(o1) and strict_observation(o2))
            pairs.append({**p,'min_base_length':min_base,'short_observation':rid1 or 'not separately audited',
                'long_observation':rid2,'short_strict':strict_observation(o1) if o1 else None,
                'long_strict':strict_observation(o2),'both_complete_unqualified_in_audited_sources':qualifies,
                'suffix_semantics_established':False})
    dump('suffix_audit.json',pairs)
    write_csv('suffix_audit.csv',pairs)
    # Actual editorial face-continuation example, plus a separate synthetic null.
    observed_a=('JA','SA','SA','RA');observed_b=('ME',)
    countermodel=dict(full_form=s(observed_a+observed_b),face_a=s(observed_a),face_b=s(observed_b),
        source='S09',inferred_deletion_required=False,
        warning='A face boundary is not a word boundary. Joining the preserved text does not restore any missing sign.',
        synthetic_null=dict(genuine_complete_forms=['A-SA-SA-RA-ME','JA-SA-SA-RA-ME'],
            fragment_views=['A-SA-SA-RA','JA-SA-SA-RA'],
            yields_apparent_prefix_x_ME_grid=True,
            caveat='An illustrative data-generating countermodel, not a claim about the lost end of PK Za 4.'))
    dump('boundary_countermodel.json',countermodel)
    quantity_checks=[]
    for a,b in [('za10_tanate','za10_atanate'),('za10_akumina','za10_adukumina')]:
        oa,ob=byid[a],byid[b]
        quantity_checks.append(dict(forms=['-'.join(oa['signs']),'-'.join(ob['signs'])],
            same_document=oa['document']==ob['document'],quantities=[oa['quantity'],ob['quantity']],
            quantities_equal=oa['quantity']==ob['quantity'],
            role_or_morphology_identified=False))
    dump('same_tablet_controls.json',quantity_checks)

    summary=dict(index_rows=len(idx),eligible_unique_labels=len(words),
        observation_rows=len(observations),physical_documents=len({o['document'] for o in observations}),
        raw_rectangles=len(allrect),distinct_four_form_sets=len({tuple(sorted(r['forms'])) for r in allrect}),
        rectangles_supported_by_this_source_audit=sum(a['supported_by_this_audit'] for a in audit),
        after_three_label_mask=len(rectangles(masked)),
        QE_pairs_screened=sum(p['suffix']=='QE' for p in pairs),
        QE_pairs_complete_as_edited=sum(p['suffix']=='QE' and p['both_complete_unqualified_in_audited_sources'] for p in pairs),
        ME_pairs_screened=sum(p['suffix']=='ME' for p in pairs),
        ME_pairs_complete_as_edited=sum(p['suffix']=='ME' and p['both_complete_unqualified_in_audited_sources'] for p in pairs),
        SE_pairs_screened=sum(p['suffix']=='SE' for p in pairs),
        SE_pairs_complete_as_edited=sum(p['suffix']=='SE' and p['both_complete_unqualified_in_audited_sources'] for p in pairs),
        minimum_new_kumina_cells=completions['minimum_additional_cells'],
        independently_identified_action=None,independently_identified_participant_role=None,
        new_English_sentence=None,publication_priority_established=False,
        index_sha256=hashlib.sha256((ROOT/'data/screening_index.csv').read_bytes()).hexdigest(),
        caveat='Finite index screen plus selected source audit. A mask is a sensitivity operation, not a corpus-wide emendation. No p-value or proof that Linear A lacks morphology.')
    dump('summary.json',summary)
    print(json.dumps(summary,indent=2))
    return summary
if __name__=='__main__':run()
