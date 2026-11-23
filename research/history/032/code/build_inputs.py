"""Create transparent, manually source-entered observations; never edit the corpus."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
def put(p,obj):
    (ROOT/p).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sources=[
 {'id':'R32-S1','author':'Philippa M. Steele','year':2024,'title':'Exploring Writing Systems and Practices in the Bronze Age Aegean','url':'https://crewsproject.wordpress.com/wp-content/uploads/2023/10/steele-2023.pdf','pages':'62–63, figure 2.8, notes 91–95','pdf_page_indices':[84,85],'access':'PDF text and rendered pages visually inspected through web, 2026-10-15; no local PDF bytes retained','bibliographic_note':'The file name says 2023; the title/copyright page states publication in 2024.','used_for':['SYZa2 source comparison and physical arrangement','KOZa1 printed transcription','published limits on lexical substitution'],'independent_object_count':0,'independence_note':'An author-drawn figure and scholarly transcription, not a new ancient witness or an object autopsy.'},
 {'id':'R32-S2','author':'Rose Thomas','year':2020,'title':'Some reflections on morphology in the language of the Linear A libation formula','url':'https://www.finnishsyntax.co.uk/wp-content/uploads/sites/3/2022/01/Reflections_on_Morphology_in_the_Language_of_the_Linear_A_Libation_Formula.pdf','pages':'4, 7–8; especially notes 7 and 12','pdf_page_indices':[3,6,7],'access':'PDF text and rendered pages visually inspected through web, 2026-10-15; no local PDF bytes retained','used_for':['OLIV/RE alternative explicitly attributed','SYZa4 underdotted ZA','conditional status of proposed subject/object analysis'],'independent_object_count':0,'independence_note':'Scholarly analysis of the same objects; her proposed VSO roles are hypotheses, not external role labels.'},
 {'id':'R32-S3','author':'Jean-Pierre Olivier','year':2013,'title':'The development of Cypriot syllabaries, from Enkomi to Kafizin, in Syllabic Writing on Cyprus and its Context','url':'https://assets.cambridge.org/97811070/26711/excerpt/9781107026711_excerpt.pdf','pages':'8–9, figure 1.1','pdf_page_indices':[7,8],'access':'Text and figure 1.1 visually re-inspected through web, 2026-10-15; same evidence used in iteration29','used_for':['SYZa4 explicitly complete','drawing and three-group sequence'],'independent_object_count':0,'independence_note':'Reproduction after Muhly and Olivier 2008; no additional ancient attestation.'},
 {'id':'R32-S4','author':'Louis Godart and Jean-Pierre Olivier','year':1985,'title':'GORILA V, SYZa2, pp.64–65','url':'https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=5&sp=117&site_id=1&max_image_size=1','access':'Catalogue page HTML retrieved by Firecrawl; actual page image was not retrievable through web or runtime. NOT visually audited.','image_url':'https://cefael.efa.gr/apps/library/services/images/?ce=m4t1698r8ihmh44932g3c1e6bhmqm2ul&f=EtCret_21-5_1985_117.jpg&p=jpg%2F150%2FEtCret%2FEtCret_21-5_1985%2FEtCret_21-5_1985_VolumeBroche','used_for':['Unresolved original-edition acquisition task only'],'independent_object_count':0},
 {'id':'R32-S5','author':'Polymnia Muhly and Jean-Pierre Olivier','year':2008,'title':'Linear A inscriptions from the Syme Sanctuary, Crete, Archaiologike Ephemeris 147, pp.197–223','url':'https://www.archetai.gr/images/pdfs/efimeris/Publ_A.E._2008.pdf','pages':'SYZa2 pp.203–205 and SYZa4 pp.207–208 as cited in later scholarship','access':'NOT read. Web/runtime retrieval failed; Firecrawl reported journal file exceeds its 50 MiB limit.','used_for':['Open primary-apparatus access gate, not current proof'],'independent_object_count':0},
 {'id':'R32-S6','author':'Linear A project','year':2026,'title':'Frozen discovery index inherited from iteration21 and campaign22–31','local':'data/discovery_snapshot.json','sha256':'9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b','access':'Exact retained bytes read locally; 1721 indexed records, not a new corpus edition.','upstream_url':'https://lineara.xyz/','independence_note':'Discovery index only; original digitization source and editions are not independent archaeological witnesses.'},
 {'id':'R32-S7','author':'Linear A project','year':2026,'title':'Iteration29 PKZa27 restoration control','local':['history/iteration29_REPORT.md','history/iteration29_results.json'],'access':'Inherited report and result re-read; original 2017 PKZa27 publication not freshly audited in32.','used_for':['Exclude reconstructed full U-NA-KA-NA-SI from unqualified replication counts']}
]
put(Path('sources/SOURCE_LEDGER.json'),sources)
observations={
 'schema_version':'1.0','edition_status':'Source-informed comparison, NOT a new critical edition. Per-source uncertainty is retained; no object autopsy.',
 'symbols':{'A':'A-TA-I-*301-WA-JA','U':'U-NA-KA-NA-SI','I':'I-PI-NA-MA','S':'SI-RU-TE','OLE':'Conventional content-sign interpretation, not a phonetic reading'},
 'witnesses':[
  {'id':'SYZa2','support':'Stone vessel','source_ids':['R32-S1','R32-S2'],
   'source_linearization':['A-TA-I-*301-WA-JA','JA-SU-MA-TU','OLIV','U-NA-KA-NA-SI','OLE','A-JA'],
   'regions':[{'id':'upper','tokens':['A-TA-I-*301-WA-JA','JA-SU-MA-TU','OLIV'],'orientation':'left to right in the inspected drawing'}, {'id':'right','tokens':['U-NA-KA-NA-SI','OLE'],'orientation':'top to bottom; OLE tilted and partly touching preceding sign'},{'id':'lower_left','tokens':['A-JA'],'orientation':'separate lower-left inscription segment'}],
   'completeness':'The inspected drawing depicts the vessel perimeter and a blank lower span; not a new assessment of stone damage or all original surfaces.',
   'sign_qualifications':[{'sequence':'JA-SU-MA-TU-OLIV','component':'last sign','branches':['JA-SU-MA-TU + OLIV','JA-SU-MA-TU-RE'],'source':'R32-S2 p.4 n.7 records RE; R32-S1 p.62 n.91 argues against it. No equal-probability assumption.'},{'sequence':'U-NA-KA-NA-SI-OLE','component':'last sign','branches':['OLE content logogram','uninterpreted sign *302'],'source':'R32-S1 p.62 defends logography but n.92 notes a contrary syllabographic proposal; that proposal was not independently read.'}],
   'quantity_status':'The inspected R32-S1 source says the content signs do not occur next to numerals. Exclude raw index token 1 in the source-informed view, without claiming to have settled the original plate.',
   'name_role_status':'No independently identified historical participant or transaction direction in accessed evidence.'},
  {'id':'SYZa4','support':'Stone vessel','source_ids':['R32-S2','R32-S3'],
   'source_linearization':['A-TA-I-*301-WA-JA','JA-I-NWA-ZA','PA₃-NI-WI'],
   'regions':[{'id':'sequence','tokens':['A-TA-I-*301-WA-JA','JA-I-NWA-ZA','PA₃-NI-WI'],'orientation':'sequence drawing; not a complete physical surface map'}],
   'completeness':'Explicitly described as complete in R32-S3 p.8; inherited iteration29 control.',
   'sign_qualifications':[{'sequence':'JA-I-NWA-ZA','component':'ZA','status':'underdotted in R32-S2 pp.4,8; raw index does not mark this'}],
   'name_role_status':'Hapax strings are not externally identified donor/recipient labels.'},
  {'id':'KOZa1','support':'Stone vessel / stone base in R32-S1','source_ids':['R32-S1','R32-S2'],
   'source_linearization':['A-TA-I-*301-WA-JA','TU-RU-SA','DU-*314-RE','I-DA-A','U-NA-KA-NA-SI','I-PI-NA-MA','SI-RU-TE'],
   'regions':[{'id':'printed_sequence','tokens':['A-TA-I-*301-WA-JA','TU-RU-SA','DU-*314-RE','I-DA-A','U-NA-KA-NA-SI','I-PI-NA-MA','SI-RU-TE'],'orientation':'scholarly linearization; original physical layout not independently audited'}],
   'completeness':'No independent full-edge certification supplied in this iteration; tail transcribed without brackets in R32-S1 p.63.',
   'sign_qualifications':[{'sequence':'DU-*314-RE','component':'group','status':'Printed with underdots in R32-S1 p.63; group flagged rather than reconstructing every underdot from a small figure.'}],
   'name_role_status':'TU-RU-SA as dedicant and DU-*314-RE as title are conditional proposals in R32-S2, not adopted role facts.'}
 ]}
put(Path('data/critical_witnesses.json'),observations)
overlays=[
 {'id':'R32-O1','record':'SYZa2','raw_index':2,'raw_value':'JA-SU-MA-TU-OLIV','operation':'branch_segmentation','default':['JA-SU-MA-TU','OLIV'],'alternative':['JA-SU-MA-TU-RE'],'sources':['R32-S1','R32-S2']},
 {'id':'R32-O2','record':'SYZa2','raw_index':3,'raw_value':'1','operation':'quarantine_numeric_interpretation','replacement_kind':'unclassified_mark_not_counted_as_quantity','replacement_lexical_tokens':[],'sources':['R32-S1'],'limits':'Dot visible after first content-looking sign in drawing; do not claim a newly verified divider, an ancient numeral, or an audited original plate.'},
 {'id':'R32-O3','record':'SYZa2','raw_index':5,'raw_value':'U-NA-KA-NA-SI-OLE','operation':'separate_content_sign','default':['U-NA-KA-NA-SI','OLE'],'sources':['R32-S1']},
 {'id':'R32-O4','record':'SYZa4','raw_index':2,'raw_value':'JA-I-NWA-ZA','operation':'add_source_uncertainty','component':'ZA','sources':['R32-S2']},
 {'id':'R32-O5','record':'KOZa1','raw_index':4,'raw_value':'DU-*314-RE','operation':'add_source_uncertainty','component':'group','sources':['R32-S1']},
 {'id':'R32-O6','record':'PKZa27','raw_index':2,'raw_value':'U-NA-KA-NA-SI','operation':'exclude_full_word_from_marker_filtered_source_qualified_hits','sources':['R32-S7'],'novelty':'Inherited, not a new correction in32'}]
put(Path('data/source_overlays.json'),overlays)
print('Wrote',len(sources),'source records,',len(observations['witnesses']),'critical witnesses and',len(overlays),'overlays.')
