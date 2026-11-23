"""Build the normalized, source-linked fixtures observed during this research turn.
These records are manually normalized from tool responses, NOT raw source downloads.
"""
from pathlib import Path
from urllib.parse import quote
import json

ROOT=Path(__file__).resolve().parent
for folder in ('inputs','analysis','results','notes','tests'):
    (ROOT/folder).mkdir(exist_ok=True)
def save(name, obj):
    (ROOT/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def att_query(composite=False):
    flag='true' if composite else 'false'
    return 'https://sigla.phis.me/search-attestation.html#attestation:.[att-site%20@%20!unit:]%20(belongs-location%20@%20![location]:[])%20&&%20.[att-type%20@%20!unit:]%20(belongs-kind%20@%20![kind]:[])%20&&%20sign-match%20@%20!reading-pattern:(AB56,%20'+flag+')//[att-site:groupResult\\/;occ-doc-name:sort/\\]'

def seq_query(signs):
    return 'https://sigla.phis.me/search-sequence.html#sequence:.[seq-site%20@%20!unit:]%20(belongs-location%20@%20![location]:[])%20&&%20.[seq-kind%20@%20!unit:]%20(belongs-kind%20@%20![kind]:[])%20&&%20word-match%20@%20!seq-pattern:'+signs+'//[seq-site:groupResult\\/;seq-doc-name:sort/\\]'

def doc_url(name):
    return 'https://sigla.phis.me/document/'+quote(name,safe='+')+'/'

observed={
 'HT 1':[13], 'HT 3':[19], 'HT 6b':[21], 'HT 8a':[4], 'HT 8b':[4],
 'HT 9b':[1], 'HT 24a':[2], 'HT 31':[28,16,9], 'HT 34':[21],
 'HT 47a':[4], 'HT 49a':[24], 'HT 79+83':[5], 'HT 85a':[8],
 'HT 88':[19,15,14], 'HT 93a':[41,1], 'HT 101':[16], 'HT 102':[6],
 'HT 103':[4], 'HT 115a':[4], 'HT 115b':[15], 'HT 117a':[35,21],
 'HT 119':[9], 'HT 122a':[38,29], 'HT 128a':[6], 'HT 132':[8],
 'PH 2':[15], 'PH 6':[15], 'PH 28a':[6,2], 'PH 31a':[12],
 'KN 22b':[3], 'KN Zb 20':[3], 'ARKH 1b':[4], 'SY Za 4':[11]
}
rows=[]
for doc,positions in observed.items():
    site={'HT':'Haghia Triada','PH':'Phaistos','KN':'Knossos','ARKH':'Arkhanes','SY':'Syme'}[doc.split()[0]]
    for i in positions:
        r={'document_record':doc,'occurrence_id':i,'sign_id':'AB56',
           'displayed_reading':'AB56' if doc in {'HT 9b','HT 34','HT 132'} else '*56',
           'site':site,'source_url':doc_url(doc)+f'index-{i}.html',
           'database_function':None,'containing_sequence':None,
           'function_audit':'not_individually_verified_in_this_pass'}
        if doc=='HT 8b':
            r.update(database_function='syllabogram',containing_sequence=['AB56','AB188'],
                     function_audit='raw document HTML: occurrences 4 and 5 share the same word class')
        if doc=='HT 103':
            r.update(database_function='syllabogram',containing_sequence=['AB56','AB01','AB81','AB09','AB24'],
                     function_audit='raw word-view HTML: word-1, five signs')
        rows.append(r)
save('inputs/census_simple_ab56.json',{
 'schema_version':'1.0','observed_date_utc':'2026-10-07','representation':'manually_normalized_tool_observations',
 'source_id':'S01','query_url':att_query(False),
 'scrape_id':'01a114ce-5d7c-76c8-8150-cb898eeb85db',
 'displayed_occurrence_count':41,'displayed_site_counts':{'Haghia Triada':32,'Phaistos':5,'Knossos':2,'Arkhanes':1,'Syme':1},
 'displayed_document_count':None,'all_41_search_result_rows_recorded':True,
 'all_occurrence_functions_verified':False,
 'caution':'Simple sign occurrence includes signs inside words. This is not a census of 41 transaction markers, nor the whole Linear A corpus.',
 'rows':rows})
save('inputs/census_composite_ab56.json',{
 'schema_version':'1.0','observed_date_utc':'2026-10-07','representation':'manually_normalized_tool_observations',
 'source_id':'S02','query_url':att_query(True),'scrape_id':'01a114cd-5191-72b8-95c7-b4add957bc9d',
 'displayed_occurrence_count':2,'composition_query_is_inclusive':False,
 'rows':[
  {'document_record':'HT 33','sign_id':'A537','components':['AB56','AB78'],'occurrence_id':None,'source_url':doc_url('HT 33')},
  {'document_record':'HT 93a','sign_id':'A577','components':['AB120','AB56'],'occurrence_id':None,'source_url':doc_url('HT 93a')}],
 'caution':'Occurrence IDs were not in the retained composite excerpt; do not invent them. Component identities checked against SigLA sign list.'})

names=['PA-DE','*306-TU','*324-DI-RA','QE-PU','TA-I-*123','DI-NA-U']
a=['23/4','10','5/2','2','5/2','4'];b=['3','8','2','2','2','4']
evidence={
 'schema_version':'1.0','date_utc':'2026-10-07',
 'baseline_access':{'iteration_18_zip_recovered':False,'baseline':'Recovered prior-conversation checkpoint; not a byte-for-byte rerun of iteration 18 code.'},
 'fraction_conventions':{'J':'1/2','E':'1/4','F':'1/8','status':'Explicit analytical convention. HT8 F-sensitive identities remain conditional.'},
 'ht9':{
  'source_ids':['S04','S09'],'object_id':'HT 9','exposure':'discovery_material_already_used_in_iteration_18',
  'paired_entries':[{'label':n,'front':x,'back':y,'matching_status':'conditional_on_inherited_editorial_readings'} for n,x,y in zip(names,a,b)],
  'front_unmatched':{'label':'A-RU','quantity':'17/4'},
  'back_unmatched':{'label':'A-SI','quantity':'3','alternative_label':'A-RU'},
  'written_total_front':'127/4','written_total_back':'24',
  'upper_reverse_block':{'line':'b.1','tokens':['AB56','divider','WA-JA-PI-[damaged]'],'quantity':None},
  'rule_after_b1':{'status':'observed_in_GORILA_drawing','source_id':'S09'},
  'lower_reverse_heading':'KA-*305',
  'pa3_scope':'unresolved_upper_block_vs_broader_heading',
  'correction_quantity_candidates':['3/4','5/4'],
  'candidate_note':'Candidates from the exposed commentary, not new readings of the artifact. A ruled line does not prove that a header cannot govern below it.'
 },
 'ht34':{
  'source_ids':['S04','S10'],'object_id':'HT 34','exposure':'discovery_material_already_used_in_iteration_18',
  'reference':'100','reference_origin':'separately_written','commodity':'A521',
  'pa3_quantity':'70','kiro_base_quantity':'30','extra_strokes_quantity':'7',
  'extra_strokes_state':'erased','extra_strokes_association':'uncertain',
  'other_commodity_quantity':'245','other_commodity':'A550',
  'note':'Erasure status inherited from editorial apparatus; this pass did not establish erasure chronology or association by autopsy.'
 },
 'ht8':{
  'source_ids':['S04','S08','S11'],'object_id':'HT 8',
  'leading_quantity':'5','separate_pa3_quantity':'1',
  'separate_pa3_quantity_status':'editorial_segmentation_disputed',
  'sigla_group':['AB56','AB188'],
  'downstream_flat_quantities':['2','11/8','1/2','9/8','1/2','1/2'],
  'sigla_function_of_ab56':'syllabogram',
  'note':'A conditional flat sum is not an independently established closed account; terminal fractions might be internal breakdowns.'
 },
 'ht103':{
  'source_ids':['S04','S07','S12'],'object_id':'HT 103',
  'fic_heading_quantity':'40',
  'displayed_pa3_dakusene_quantity':'13/2',
  'quantity_status':'editorial_value_with_adjacent_damage_not_a_secure_full_account',
  'other_188_quantity':'13','dakuna_quantity':'1','dakusene_quantity':'1','kira_quantity':'11/2',
  'sigla_sequences':[
    ['AB10','AB66'],['AB56','AB01','AB81','AB09','AB24'],
    ['AB01','AB81','AB06'],['AB01','AB81','AB09','AB24'],['AB67','AB60']],
  'kiro_signs':['AB67','AB02'],
  'note':'6.5 - 1 = 5.5 is conditional candidate arithmetic, not a licensed KI-RA = KI-RO equation.'
 },
 'ht132':{
  'source_ids':['S04','S13'],'object_id':'HT 132',
  'earlier_entries':[{'commodity':'A319','quantity':'5'},{'commodity':'OVISf','quantity':'27'}],
  'pa3_entry':{'commodity':'A305','quantity_text':'1[','exact_quantity':None,'status':'right_broken'},
  'independent_same_account_reference':None
 },
 'arkh1b':{'source_ids':['S05'],'object_id':'ARKH 1','text_fragment':']AB56[','exact_quantity':None,'independent_same_account_reference':None},
 'kira_crosscheck':{
   'source_ids':['S03','S07','S14'], 'query_signs':['AB67','AB60'],
   'displayed_occurrence_count':2,
   'occurrences':[
      {'document_record':'HT 103','word_index_zero_based':4,'position':'last encoded word','source_url':doc_url('HT 103')+'index-word-4.html'},
      {'document_record':'ZA 8','word_index_zero_based':0,'position':'first encoded word','source_url':doc_url('ZA 8')+'index-word-0.html'}],
   'za8_word_sequences':[['AB67','AB60'],['AB08','AB59','AB27'],['AB81','AB69','AB70','AB27'],['AB08','AB53','AB30','AB59'],['AB59','AB28','AB55','AB80','AB03'],['AB80','AB77','AB28','AB09'],['AB01','AB28','AB39','AB59'],['AB77','AB28','AB02']],
   'za8_gorila_image_access':'failed_timeout; not visually collated in this pass',
   'inference':'Position varies across two objects; no proof that KI-RA is a residual term, a name, or a form of KI-RO.'
 }
}
save('inputs/evidence.json',evidence)

# Keep stable publisher page links as well as explicit successful image filenames.
def gorila(sp, vol=1):
 return f'https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number={vol}&sp={sp}'
sources=[
 {'id':'S01','title':'SigLA AB56 simple-sign query','url':att_query(False),'status':'fresh rendered query; all 41 rows and individual IDs directly read','scrape_id':'01a114ce-5d7c-76c8-8150-cb898eeb85db'},
 {'id':'S02','title':'SigLA AB56 composition query','url':att_query(True),'status':'fresh rendered query; 2 rows directly read','scrape_id':'01a114cd-5191-72b8-95c7-b4add957bc9d'},
 {'id':'S03','title':'SigLA exact KI-RA / AB67-AB60 query','url':seq_query('AB67-AB60'),'status':'fresh rendered query; both returned rows read','scrape_id':'01a114d0-7651-7483-a3ea-8a1da81aa5f5'},
 {'id':'S04','title':'John G. Younger, Haghia Triada texts and commentary, archived snapshot','url':'https://web.archive.org/web/20240109172638/http://people.ku.edu/~jyounger/LinearA/HTtexts.html','status':'read successfully earlier in this turn; later reopen failed','locators':{'HT8':'lines 200–251 in original tool extraction','HT9':'252–282','HT34':'739–760','HT103':'1782–1802','HT132':'2365–2374'},'web_reference':'turn268911view0','dependency':'GORILA with editorial readings and commentary; not an independent ancient object'},
 {'id':'S05','title':'John G. Younger, other texts, archived snapshot','url':'https://web.archive.org/web/20240109172456/http://people.ku.edu/~jyounger/LinearA/misctexts.html','status':'ARKH 1b fragment read earlier in turn','web_reference':'turn268911view2'},
 {'id':'S06','title':'Salgarella and Castellan, SigLA methods paper','url':'https://sigla.phis.me/paper.html','status':'read','web_reference':'turn113162view0','locators':'sections 3.1–4.1: source dependence, boundaries, revisable function labels'},
 {'id':'S07','title':'SigLA HT103 word-view encoding','url':doc_url('HT 103')+'index-word.html','status':'rendered raw HTML read: five encoded sequences','scrape_id':'01a114cc-d3f3-7709-88d1-25112c771323'},
 {'id':'S08','title':'SigLA HT8b sign-view encoding','url':doc_url('HT 8b'),'status':'rendered raw HTML read: AB56 and AB188 syllabograms in the same word','scrape_id':'01a114ca-e9c4-718c-bad2-6ae15cb3b963'},
 {'id':'S09','title':'Godart & Olivier, GORILA I (1976), HT9, printed p.18','url':gorila(54),'image_filename':'EtCret_21-1_1976_054.jpg','status':'publisher scan of photograph and drawing visually inspected; not physical autopsy','web_reference':'turn113162view1'},
 {'id':'S10','title':'Godart & Olivier, GORILA I (1976), HT34, printed p.64','url':gorila(100),'image_filename':'EtCret_21-1_1976_100.jpg','status':'publisher scan visually inspected; erasure chronology not independently determined','web_reference':'turn113162view2'},
 {'id':'S11','title':'Godart & Olivier, GORILA I (1976), HT8, printed p.16','url':gorila(52),'image_filename':'EtCret_21-1_1976_052.jpg','status':'publisher scan visually inspected; disputed segmentation not resolved','web_reference':'turn113162view3'},
 {'id':'S12','title':'Godart & Olivier, GORILA I (1976), HT103, printed p.170','url':gorila(206),'image_filename':'EtCret_21-1_1976_206.jpg','status':'publisher scan visually inspected','web_reference':'turn352856view2'},
 {'id':'S13','title':'Godart & Olivier, GORILA I (1976), HT132, printed p.228','url':gorila(264),'image_filename':'EtCret_21-1_1976_264.jpg','status':'publisher scan visually inspected','web_reference':'turn352856view3'},
 {'id':'S14','title':'SigLA ZA8 word-view encoding','url':doc_url('ZA 8')+'index-word.html','status':'raw rendered HTML read: KI-RA first of eight encoded words','scrape_id':'01a114d2-5265-774a-9abc-ab01adf70a7d'},
 {'id':'S15','title':'SigLA sign list','url':'https://sigla.phis.me/sign-list.html','status':'read; composite definitions A537 and A577 checked','web_reference':'turn523840view0'},
 {'id':'S16','title':'Godart & Olivier, GORILA III (1979), ZA8, printed p.164','url':gorila(188,3),'image_filename':'EtCret_21-3_1976_188.jpg','status':'publisher page read; image timed out; no image-based claim used','web_reference':'turn952772view0'}
]
save('inputs/sources.json',{'schema_version':'1.0','access_date_utc':'2026-10-07','sources':sources,'original_source_bytes_archived':False,'note':'The URLs, IDs, and observed facts are retained. The original HTML/images were not downloaded into this bundle.'})
save('inputs/access_events.json',{
 'query_cache_event':{
  'rejected_scrape_id':'01a114cb-f6d2-7488-8a3a-8ffcf9f20f47',
  'requested_url':att_query(True),'resolved_url':att_query(False),
  'returned_count':41,'disposition':'rejected_query_mismatch',
  'fresh_retry_scrape_id':'01a114cd-5191-72b8-95c7-b4add957bc9d','fresh_retry_count':2,
  'remedy':'maxAge=0 and compare the requested and resolved query fragments'},
 'auxiliary_agent':{'job_id':'01a114ca-831f-7709-97bc-3338949028f5','terminal_status':'failed_at_credit_limit','partial_only':True,'used_as_final_source':False,'note':'Incomplete auxiliary retrieval. Direct scrapes, not this agent, supplied the full 41-row index and the fresh composite result.'},
 'no_external_publication':True,'no_messages_sent':True,
 'direct_container_internet':'unavailable; artifact contains normalized observations, not source-file downloads'
})
print('Wrote normalized fixtures:',len(rows),'simple occurrence rows;',len(observed),'document records')
