#!/usr/bin/env python3
"""Discovery screen: preserve source tokens; never promote a null to ancient zero.

This is a candidate screen, not an edition or count of proven omissions. An
opportunity becomes eligible only in the separate source-reviewed ledger.
"""
from pathlib import Path
import argparse, collections, csv, hashlib, json, re, unicodedata

DAMAGE = '\U0001076b'
FRACTIONS = {chr(i): unicodedata.name(chr(i), '').split(' SIGN ')[-1]
             for i in range(0x10740, 0x10760)}
SEPARATORS = {'\n', '𐄁', '—', '–', '-', '', 'None'}

def char_integer(c):
    n = unicodedata.name(c, '')
    if n.startswith('AEGEAN NUMBER '):
        return int(unicodedata.numeric(c))
    return None

def numeric_info(raw):
    clean = raw.replace(DAMAGE,'').strip()
    if not clean:
        return None
    if ',' in clean:
        groups=[numeric_info(x) for x in clean.split(',')]
        if all(x is not None for x in groups):
            return {'integer_part':None,'has_integer_sign':any(x['has_integer_sign'] for x in groups),
                    'fraction_signs':[s for x in groups for s in x['fraction_signs']],
                    'damaged':DAMAGE in raw,'raw':raw,'separate_numeric_groups':groups,
                    'group_relation_unresolved':True}
    vals = [char_integer(c) for c in clean]
    if all(v is not None or c in FRACTIONS for c,v in zip(clean,vals)):
        return {'integer_part':sum(v for v in vals if v is not None),
                'has_integer_sign':any(v is not None for v in vals),
                'fraction_signs':[FRACTIONS[c] for c in clean if c in FRACTIONS],
                'damaged':DAMAGE in raw, 'raw':raw}
    return None

def object_key(key):
    # Faces suffix the final numeral; strip only an explicit lower-case face.
    # IDs retaining + joins refer to joined physical records, not extra objects.
    return re.sub(r'(?<=\d)[a-z]$', '', key)

def support_class(key, raw):
    if re.match(r'^[A-Z]+(?:\(\?\))?\d+(?:\+\d+)?[a-z]?$', key):
        return 'plain_number_series'
    if 'Wc' in key:
        return 'roundel_series'
    return raw

def run(corpus_path, out):
    out.mkdir(parents=True,exist_ok=True)
    b=corpus_path.read_bytes(); data=json.loads(b)
    inventory=[]; opportunities=[]; unnumbered=[]; anomalies=[]; mixed=[]
    for key,row in data.items():
        ts=row.get('transliteratedWords',[]); ws=row.get('words',[])
        if len(ts)!=len(ws):
            anomalies.append({'record':key,'kind':'unaligned_source_arrays','transliterated_length':len(ts),'unicode_length':len(ws),'action':'retain inventory; exclude token-joined discovery screen'})
            inventory.append({'record':key,'object_key_provisional':object_key(key),'support_raw':row.get('support'),'support_series':support_class(key,row.get('support')),'aligned':False,'numeric_token_count':sum(numeric_info(x) is not None for x in ws),'source_hash':hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True).encode()).hexdigest()})
            continue
        ni=[numeric_info(w) for w in ws]
        for i,w in enumerate(ws):
            if ni[i] is None and any(char_integer(c) is not None or c in FRACTIONS for c in w):
                mixed.append({'record':key,'token_index':i,'raw':w,'transliteration':ts[i],
                              'reason':'Mixed lexical/numeric graphic group: not silently split into a quantity or treated as a blank.'})
        line=1; lines=[]
        for t in ts:
            lines.append(line)
            if t=='\n':line+=1
        numeric_count=sum(x is not None for x in ni)
        inventory.append({'record':key,'object_key_provisional':object_key(key),'support_raw':row.get('support'),'support_series':support_class(key,row.get('support')),'aligned':True,'numeric_token_count':numeric_count,'source_hash':hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True).encode()).hexdigest()})
        for i,(t,w) in enumerate(zip(ts,ws)):
            if t in SEPARATORS or ni[i] is not None or not w.replace(DAMAGE,'').strip(): continue
            q=[]; next_label=None; j=i+1
            while j<len(ts):
                if ts[j]=='—': break
                if ni[j] is not None:q.append(j)
                elif ts[j] in SEPARATORS or not ws[j].replace(DAMAGE,'').strip():pass
                else:
                    next_label=j;break
                j+=1
            quantity=[{'token_index':k,'transliteration':ts[k],**ni[k]} for k in q]
            preceding_numeric=next((k for k in range(i-1,-1,-1) if ni[k] is not None),None)
            next_numeric=next((k for k in range(i+1,len(ts)) if ni[k] is not None),None)
            rowout={
                'opportunity_id':f'{key}:token{i}', 'record':key,'object_key_provisional':object_key(key),
                'source_locator':f'corpus/discovery_snapshot.json#/{key}/words/{i}',
                'token_index':i,'screen_line':lines[i], 'physical_line_status':'index newline, not physical line verified',
                'label':t,'raw_label':w,'support_raw':row.get('support'),'support_series':support_class(key,row.get('support')),
                'has_recorded_numeral_before_next_label':bool(q),'quantity_tokens':quantity,
                'integer_part_observed':sum(ni[k]['integer_part'] for k in q) if q and all(ni[k]['integer_part'] is not None for k in q) else None,
                'numeric_group_relation_unresolved':any(ni[k].get('group_relation_unresolved',False) for k in q),
                'fraction_signs_observed':[s for k in q for s in ni[k]['fraction_signs']],
                'quantity_inferred':None,'slot_expected':'unassessed','omission_classification':'erased_text' if row.get('source_qualification',{}).get('all_text_erased') else 'unassessed_screen_only',
                'source_qualification':row.get('source_qualification',{}),
                'label_damage_marker':DAMAGE in w,'quantity_damage_marker':any(ni[k]['damaged'] for k in q),
                'gap_damage_marker':any(DAMAGE in ws[k] for k in range(i+1,j)),
                'crosses_line_before_quantity':bool(q) and lines[q[0]]!=lines[i],
                'nearest_previous_numeric_index':preceding_numeric,'nearest_next_numeric_index':next_numeric,
                'next_label':ts[next_label] if next_label is not None else None,
                'numeric_record':bool(numeric_count),
                'record_has_damage_marker':any(DAMAGE in z for z in ws),
                'prefix_tokens':ts[max(0,i-5):i], 'suffix_tokens':ts[i+1:min(len(ts),i+8)],
            }
            opportunities.append(rowout)
            if not q and numeric_count:unnumbered.append(rowout)
    write=lambda fn,x:(out/fn).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
    write('token_opportunity_screen.json',opportunities)
    write('unnumbered_candidate_screen.json',unnumbered)
    write('record_inventory.json',inventory)
    write('screen_anomalies.json',anomalies)
    write('mixed_graphic_number_tokens.json',mixed)
    roundels=[r for r in inventory if r['support_series']=='roundel_series' or r['support_raw']=='Roundel']
    write('roundel_record_inventory.json',roundels)
    rkeys={r['record'] for r in roundels}
    write('roundel_token_screen.json',[r for r in opportunities if r['record'] in rkeys])
    grouped=collections.defaultdict(list)
    for x in inventory:grouped[x['object_key_provisional']].append(x['record'])
    write('provisional_object_groups.json',grouped)
    summary={
        'source':corpus_path.name,'sha256':hashlib.sha256(b).hexdigest(),'index_records':len(data),
        'provisional_physical_object_groups':len(grouped),'object_collapse_caveat':'Only final lower-case face letter collapsed. Joined numbers retained. Aliases, modern editions and ancient events not independently resolved.',
        'aligned_records':sum(r['aligned'] for r in inventory),'numeric_records':sum(bool(r['numeric_token_count']) for r in inventory),
        'numeric_record_definition':'At least one recognized standalone numerical token, including fraction-only or comma-separated unresolved numeric groups. Excludes mixed lexical/numerical graphics, separately inventoried.',
        'mixed_graphic_number_tokens':len(mixed),
        'raw_support_counts':dict(collections.Counter(r['support_raw'] for r in inventory)),
        'screen_support_counts':dict(collections.Counter(r['support_series'] for r in inventory)),
        'lexical_token_slots_screened':len(opportunities),
        'numeric_link_slots':sum(x['has_recorded_numeral_before_next_label'] for x in opportunities),
        'unnumbered_labels_on_numeric_records':len(unnumbered),
        'crossline_numeric_links':sum(x['crosses_line_before_quantity'] for x in opportunities),
        'unqualified_interior_unnumbered_screen':sum(not x['label_damage_marker'] and not x['gap_damage_marker'] and x['nearest_previous_numeric_index'] is not None and x['nearest_next_numeric_index'] is not None for x in unnumbered),
        'terminal_tablet_labels_without_source_damage_flags':[x['opportunity_id'] for x in unnumbered if x['support_raw']=='Tablet' and not x['label_damage_marker'] and not x['gap_damage_marker'] and not x['record_has_damage_marker'] and not x['source_qualification'].get('all_text_erased') and x['nearest_previous_numeric_index'] is not None and x['nearest_next_numeric_index'] is None],
        'roundel_records':len(roundels),'roundel_provisional_objects':len({r['object_key_provisional'] for r in roundels}),
        'roundel_numeric_records':sum(bool(r['numeric_token_count']) for r in roundels),
        'source_alignment_anomalies':anomalies,
        'semantics':'Screen counts measure derivative token patterns, not eligible ancient omissions. No omitted numeral is assigned zero, one, or any quantity. Integer part 0 for a written fraction is additive bookkeeping only; has_integer_sign preserves that distinction.'}
    write('screen_summary.json',summary)
    csvcols=['opportunity_id','record','object_key_provisional','screen_line','label','support_series','has_recorded_numeral_before_next_label','label_damage_marker','gap_damage_marker','record_has_damage_marker','next_label','nearest_previous_numeric_index','nearest_next_numeric_index','source_locator']
    with (out/'unnumbered_candidate_screen.csv').open('w',newline='') as f:
        cw=csv.DictWriter(f,fieldnames=csvcols,extrasaction='ignore');cw.writeheader();cw.writerows(unnumbered)
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--corpus',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.corpus,a.output)
