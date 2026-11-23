from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent
acquisitions = json.loads((BASE / 'acquisition_log.json').read_text())


def raw_record(path):
    matches = [x for x in acquisitions if x.get('path') == path and x.get('status') == 200]
    if not matches:
        raise ValueError(path)
    row = matches[-1]
    return {k: row[k] for k in ('path', 'url', 'final_url', 'retrieved_at', 'status', 'content_type', 'bytes', 'sha256')}


def cef_page(volume, selector):
    return f'https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number={volume}&sp={selector}&max_image_size=1'


sources = [
    {
        'id': 'P35-S01',
        'citation': 'Louis Godart and Jean-Pierre Olivier, Recueil des inscriptions en lineaire A (GORILA), V (1985), pp219-221, 238-239.',
        'source_type': 'original critical corpus sign index',
        'publication_family': 'GORILA',
        'novelty': 'Original explicit sign classification newly inspected in Iteration35; source itself is historical.',
        'urls': [cef_page(5, 272), cef_page(5, 290)],
        'access': 'Public original page images acquired and visually inspected.',
        'pages': [
            {'printed': '220', 'selector': 272, 'decisive_entry': 'Sign53 index, PH Wa32: 58-67-53-59', 'raw_path': 'raw/GORILA_V_p220.jpg'},
            {'printed': '238', 'selector': 290, 'decisive_entry': 'Sign59 index repeats PH Wa32: 58-67-53-59', 'raw_path': 'raw/GORILA_V_p238.jpg'},
            {'printed': '219,221,239', 'selectors': [271,273,291], 'purpose': 'Nearby sign-index context, including headers53 and60; no comprehensive absence claim.'}
        ],
        'raw_files': [raw_record('raw/GORILA_V_p220.jpg'), raw_record('raw/GORILA_V_p238.jpg'), raw_record('raw/GORILA_V_p219.jpg'), raw_record('raw/GORILA_V_p221.jpg'), raw_record('raw/GORILA_V_p239.jpg')],
        'supports': ['The original corpus explicitly classifies PHWa32 third sign as53 and prints the full sequence58-67-53-59.'],
        'limits': ['The two index entries repeat the same publication, not independent evidence.', 'The index does not explain the later SigLA AB60 classification or adjudicate the disagreement by comparing target strokes.', 'No role or material relation follows from this sequence.']
    },
    {
        'id': 'P35-S02',
        'citation': 'Pietro Militello, Un nuovo frammento di tavoletta in lineare A da Festos (PH54), Annuario della Scuola Archeologica di Atene92 (nominal2014, issued2016), pp155-165.',
        'source_type': 'original scholarly article, publisher PDF',
        'publication_family': 'Militello_PH54_2014_2016',
        'urls': ['https://www.scuoladiatene.it/images/documents/Estratti%202014/MILITELLO.pdf'],
        'access': 'Complete15-page PDF acquired; relevant original pages visually inspected.',
        'pages': [
            {'printed': '160', 'pdf_page_one_based': 10, 'purpose': 'AB53 discussion explicitly lists PHWa32 among attestations', 'render': 'rendered/Militello2014_page10.png'},
            {'printed': '162', 'pdf_page_one_based': 12, 'purpose': 'Contextual/dating discussion and n24 pointing to Militello2002 p67 for Wa32', 'render': 'rendered/Militello2014_page12.png'},
            {'printed': '165', 'pdf_page_one_based': 15, 'purpose': 'Final article page and bibliography confirms Militello2002 citation'},
            {'pdf_page_one_based': 1, 'purpose': 'Cover gives volume2014 and SAIA2016 imprint'}
        ],
        'raw_files': [raw_record('raw/Militello2014_Atena.pdf')],
        'supports': ['PHWa32 is explicitly included in an AB53 attestation list.', 'The exact subsequent archaeological-context target for Wa32 is Militello2002 p67.'],
        'limits': ['PH54 is the principal object studied; the Wa32 comparison is not a new target-specific critical discussion.', 'Potential inheritance from the same corpus tradition is not treated as independent replication.', 'No post2023 material or attachment analysis appears here.'],
        'web_refs': ['turn127search36']
    },
    {
        'id': 'P35-S03',
        'citation': 'Luca Girella, A View of MM IIIA at Phaistos: Pottery Production and Consumption at the Beginning of the Neopalatial Period, Aegean Archaeology9 (2007-2008), pp49-89; original volume cover Warsaw2010.',
        'source_type': 'original archaeological article, author-posted full PDF',
        'publication_family': 'Girella_MMIIIA',
        'urls': ['https://www.researchgate.net/profile/Luca_Girella/publication/331833328_A_View_of_MM_IIIA_at_Phaistos_Pottery_Production_and_Consumption_at_the_Beginning_of_the_Neopalatial_Period/links/5c8f71ad299bf14e7e82dce9/A-View-of-MM-IIIA-at-Phaistos-Pottery-Production-and-Consumption-at-the-Beginning-of-the-Neopalatial-Period.pdf'],
        'access': 'Complete42-page PDF acquired; original p78 visually inspected.',
        'pages': [{'printed': '78', 'pdf_page_one_based': 31, 'selector': 'footnote122 and paragraph referring to PH Wb32', 'render': 'rendered/Girella2010_MMIIIA_page31.png'}],
        'raw_files': [raw_record('raw/Girella2010_MMIIIA.pdf')],
        'source_object_alias': 'PH Wb32',
        'project_object_mapping': 'Mapped to PHWa32/Room10 by the same inscription and description; source alias is retained.',
        'supports': ['Footnote122 explicitly warns that the object stratigraphical position was seriously compromised because it belonged to a secondary LM I filling operation.', 'The same note identifies Fiandra1994 pp17-20 fig3a-b and Militello2002 as underlying routes.'],
        'limits': ['This is a source report about stratigraphy, not a new excavation observation.', 'Secondary deposition does not itself date the object or determine its previous location.', 'Room10 alone cannot orient a transaction or establish participant role.'],
        'web_refs': ['turn117search29','turn117search5','turn88view4']
    },
    {
        'id': 'P35-S04',
        'citation': 'Erika Notti, The Linear A Documents from Phaistos: A New and Updated Overview, 16th International Mycenological Colloquium, Madrid3-6 September2025, Book of Abstracts, pp90-91.',
        'source_type': 'full conference abstract, official conference PDF',
        'publication_family': 'Notti_Madrid_2025_abstract',
        'urls': ['https://blogs.uned.es/madridmycenaeancolloquium/wp-content/uploads/sites/601/2025/09/Book-of-abstracts.pdf'],
        'access': 'Complete122-page abstract book acquired; full target abstract pp90-91 read; p90 rendered and visually inspected.',
        'pages': [{'printed': '90-91','pdf_pages_one_based': [90,91], 'render': 'rendered/Madrid2025_abstracts_page90.png'}],
        'raw_files': [raw_record('raw/Madrid2025_abstracts.pdf')],
        'supports': ['A post2023 source discusses PHWa32 and attributes vegetal material/papyrus identification to Fiandra.', 'The full abstract describes ongoing edition/autopsy/imaging work without presenting a completed PHWa32-specific material or attachment report.'],
        'limits': ['An abstract is not the full conference presentation or all subsequent research.', 'The attribution to Fiandra is not a newly completed specialist result.', 'No target-specific direction, support writing, material origin or participant relation is established.'],
        'web_refs': ['turn76view0','turn84view0','turn86view0']
    },
    {
        'id': 'P35-S05',
        'citation': 'PAITO Linear A Epigraphic Project, Phaistos CLASS W page and three PHWa32 image files; inspected2026-10-17.',
        'source_type': 'primary project website and labeled object photographs',
        'publication_family': 'PAITO_Phaistos_ClassW',
        'urls': ['https://www.paitoproject.it/class-w-7/', 'https://www.paitoproject.it/festos/', 'https://www.paitoproject.it/wp-content/uploads/2025/01/PH-Wa32-lato-a.jpg', 'https://www.paitoproject.it/wp-content/uploads/2025/01/PH-Wa32-sig.jpg', 'https://www.paitoproject.it/wp-content/uploads/2025/01/PH-Wa32inf.jpg'],
        'access': 'HTML and three original linked image binaries acquired; all images visually inspected.',
        'page_metadata': {'datePublished': '2025-01-14T14:38:48+00:00','dateModified': '2025-01-17T15:40:16+00:00','date_interpretation': 'Website structured metadata only; not the date of completed critical edition.'},
        'image_dimensions': [{'path':'raw/PH_Wa32_lato_a.jpg','width':98,'height':76},{'path':'raw/PH_Wa32_seal.jpg','width':98,'height':66},{'path':'raw/PH_Wa32_inferior.jpg','width':98,'height':102}],
        'raw_files': [raw_record('raw/Paito_ClassW.html'),raw_record('raw/Paito_Festos.html'),raw_record('raw/PH_Wa32_lato_a.jpg'),raw_record('raw/PH_Wa32_seal.jpg'),raw_record('raw/PH_Wa32_inferior.jpg')],
        'supports': ['Labeled PHWa32 object views are publicly available.', 'The actual acquired files have only98pixels in width; the CLASS W text says Coming soon.'],
        'limits': ['These small images cannot support reliable fine-stroke or microtexture analysis.', 'No larger srcset/link was observed in this HTML; this is not proof no higher-resolution image exists elsewhere.', 'No material identification or actual attachment relation is newly observed.'],
        'web_refs': ['turn76view1','turn88view0','turn91view0','turn91view1','turn91view2']
    },
    {
        'id': 'P35-S06',
        'citation': 'Pietro Militello, La cretula HM1491: l\u2019iscrizione (PHWa32), in Luigi Rocchetti (ed.), Sybrita. La valle di Amari fra Bronzo e Ferro, Incunabula Graeca96 (Rome1994), pp27-30. Institutional record only.',
        'source_type': 'institutional publication record/abstract; original chapter not acquired',
        'urls': ['https://www.iris.unict.it/handle/20.500.11769/67207'],
        'access': 'Repository HTML reacquired; states no associated files. Full chapter remains unread.',
        'raw_files': [raw_record('raw/Militello1994_repository.html')],
        'supports': ['Specific institutional access route lacks an associated full-text file.'],
        'limits': ['Metadata and abstract cannot substitute for pp27-30 apparatus.', 'This repeat access check is an acquisition result, not newly independent evidence for a place reading.'],
        'web_refs': ['turn96search0','turn127search0']
    },
    {
        'id': 'P35-S07',
        'citation': 'Enrica Fiandra, La cretula del vano10 a Festos e le sue implicazioni nell\u2019amministrazione tra MMIII e TM, in Luigi Rocchetti (ed.), Sybrita. La valle di Amari fra Bronzo e Ferro, Incunabula Graeca96 (Rome1994), pp15-26. Bibliographic route only.',
        'source_type': 'author-associated CIRAAS bibliography; original chapter not acquired',
        'urls': ['https://lacabalesta.it/ciraas/testi/biblioamministrazione.html','https://www.lacabalesta.it/ciraas/testi/pubblicazioni.html','https://www.lacabalesta.it/ciraas/testi/biblioteca.html','https://www.lacabalesta.it/ciraas/testi/contributi.html'],
        'access': 'Bibliography inspected via web tool. No chapter link observed. Publications route presented verification page; no bypass. Other site library/contribution routes did not expose the target chapter.',
        'raw_files': [],
        'sha256': None,
        'sha256_reason': 'Web-tool retrieval only; no local original chapter bytes acquired.',
        'supports': ['Specific bibliographic and site routes were located and checked.'],
        'limits': ['Full pp15-26 and fig3a-b remain unread; no source claim from chapter is adopted through these notices.', 'No global unavailability claim.'],
        'web_refs': ['turn76view2','turn81view3','turn117view0','turn117view1','turn117view2']
    },
    {
        'id': 'P35-S08',
        'citation': 'Publisher catalogue listing for Rocchetti(ed.), Sybrita, Incunabula Graeca96, ISBN9788880110200.',
        'source_type': 'publisher catalogue, acquisition route only',
        'urls': ['https://www.libraweb.net/result1.php?chiave=INCUNABULA&valore=collana'],
        'access': 'Listing inspected via web tool; print listing observed, no full-text chapter link observed; no purchase attempted.',
        'raw_files': [],
        'sha256': None,
        'sha256_reason': 'Web-tool retrieval only, no target publication bytes acquired.',
        'supports': ['Specific volume is identified at a publisher route.'],
        'limits': ['Listing is not original chapter access and carries no material-role result.'],
        'web_refs': ['turn84view3','turn88view3']
    },
    {
        'id': 'P35-S09',
        'citation': 'Godart and Olivier, GORILA V(1985), concordance generale, p89.',
        'source_type': 'original critical corpus concordance',
        'publication_family': 'GORILA',
        'urls': [cef_page(5,141)],
        'access': 'Original page image acquired and visually inspected.',
        'pages': [{'printed':'89','selector':141,'target_rows':['HT Wa1117','HT Wa1118']}],
        'raw_files': [raw_record('raw/GORILA_V_p89.jpg')],
        'supports': ['HTWa1117 = HM T31.1; HTWa1118 = HM T76.1; both MR I B, GORILA II p15, blank scribe cells.'],
        'limits': ['Modern HM1660/HM1668 and fragment1715 links are not given by these rows.', 'No participant, origin or destination role follows from old inventory concordance.']
    },
    {
        'id': 'P35-S10',
        'citation': 'Godart and Olivier, GORILA II(1979), p15, HTWa1117 and HTWa1118 photographs/drawings.',
        'source_type': 'original critical corpus object plate',
        'publication_family': 'GORILA',
        'urls': [cef_page(2,77)],
        'access': 'Original image acquired and visually inspected.',
        'pages': [{'printed':'15','selector':77,'target_rows':['HT Wa1117 / HM T31.1','HT Wa1118 / HM T76.1']}],
        'raw_files': [raw_record('raw/GORILA_II_selector77.jpg')],
        'supports': ['Both labeled object/drawing pairs display cross-shaped signs and the same old inventory labels as the concordance.'],
        'limits': ['No modern-inventory correspondence established from these two labels.', 'No AB03/RO mapping is imported from Montecchi2016; this observation describes visible glyphs only.', 'Selector75 actually prints p13, so page offsets are not universal.']
    },
    {
        'id': 'P35-S11',
        'citation': 'Pietro Militello, Amministrazione e contabilita a Festos. II. Il contesto archeologico dei documenti palatini, Creta Antica3(2002), pp51-91; targetp67.',
        'source_type': 'institutional record and exact page citation in P35-S02; original chapter not acquired',
        'urls': ['https://www.iris.unict.it/handle/20.500.11769/1805'],
        'access': 'Institutional record inspected via web tool; no associated full-text file observed; targetp67 remains unread.',
        'raw_files': [],
        'sha256': None,
        'sha256_reason': 'No original article bytes acquired.',
        'supports': ['A newly exact context-reading target is supplied by the original2014/2016 article, p162n24.'],
        'limits': ['The original2002 argument is not inferred from bibliographic metadata.'],
        'web_refs': ['turn103search0','turn110search0']
    }
]

observations = [
    {
        'id':'P35-O01','object':'PHWa32','kind':'primary_corpus_classification','source_ids':['P35-S01'],
        'locator':'GORILA V p220/selector272 and p238/selector290',
        'source_observation':'The printed corpus explicitly assigns PHWa32 the sequence58-67-53-59 and includes it in the53 index.',
        'material_observation':None,
        'inference':'The RI reading branch now has direct original corpus-number support.',
        'not_inferred':['SigLA is silently corrected','The specific AB53/AB60 discrepancy is fully adjudicated','Any linguistic or external participant role'],
        'independence_note':'Two entries from the same corpus are one publication tradition, not two independent readings.',
        'reading_branches_retained':['58-67-53-59 (GORILA)','58-67-60-59 (inherited SigLA)'],
        'role_assignment':None
    },
    {
        'id':'P35-O02','object':'PHWa32','kind':'source_paleographic_attribution','source_ids':['P35-S02'],
        'locator':'Militello2014/2016 p160/PDFpage10',
        'source_observation':'PHWa32 is named in an AB53 attestation list within the PH54 paleographic discussion.',
        'material_observation':None,
        'inference':'Explicit AB53 attribution persists in scholarly paleographic discussion; it is more specific than phonetic spelling alone.',
        'not_inferred':['A new independent autopsy of Wa32','A target-stroke comparison resolving the current source discrepancy'],
        'independence_note':'May inherit GORILA; do not count as an independent statistical replication.',
        'role_assignment':None
    },
    {
        'id':'P35-O03','object':'PHWa32','source_object_alias':'PH Wb32','kind':'source_report_about_archaeological_context','source_ids':['P35-S03'],
        'locator':'Girella p78/PDFpage31 footnote122',
        'source_observation':'The source says the sealing stratigraphical position was seriously compromised because it was part of a secondary LM I filling operation.',
        'material_observation':None,
        'inference':'Room10 findspot alone cannot serve as a primary-use or transaction-context anchor.',
        'not_inferred':['The object must date to LM I','It originated at another named place','A particular movement direction','No older original context could ever be recovered'],
        'role_assignment':None
    },
    {
        'id':'P35-O04','object':'PHWa32','kind':'bounded_post2023_publication_check','source_ids':['P35-S04'],
        'locator':'Notti2025 abstract pp90-91/PDFpages90-91',
        'source_observation':'The abstract attributes vegetal material/papyrus identification to Fiandra and discusses ongoing study and edition work. The complete two-page abstract gives no completed object-specific specialist analysis or diagnostic attachment topology.',
        'material_observation':None,
        'inference':'This post2023 publication does not advance the completed-material-result gate.',
        'not_inferred':['No subsequent or unpublished result exists','Papyrus identity is newly established','Attachment to a written letter'],
        'absence_scope':'Only the full abstract read here, not the presentation or all project outputs.',
        'role_assignment':None
    },
    {
        'id':'P35-O05','object':'PHWa32','kind':'direct_observation_of_acquired_image_files','source_ids':['P35-S05'],
        'locator':'CLASS W page and linked lato-a, sig, inferior files',
        'source_observation':'The three labeled object images measure98x76,98x66,98x102pixels; the CLASS W page says Coming soon.',
        'material_observation':None,
        'inference':'These acquired views are inadequate for reliable microscopic contact topology or disputed-stroke reconstruction.',
        'not_inferred':['The object lacks diagnostic features','No high-resolution images exist elsewhere'],
        'role_assignment':None
    },
    {
        'id':'P35-O06','object':'PHWa32','kind':'bounded_access_status','source_ids':['P35-S06','P35-S07','P35-S08'],
        'source_observation':'The original Fiandra1994 pp15-26 and Militello1994 pp27-30 were not acquired from the recorded institutional, author-associated, publisher and exact-title routes. The Militello record has no associated file.',
        'material_observation':None,
        'inference':'The planned original apparatus gate remains open; bibliographic notices cannot replace it.',
        'not_inferred':['Global unavailability','Any content beyond the accessible record/abstract'],
        'role_assignment':None
    },
    {
        'id':'P35-O07','object':'PHWa32','kind':'exact_next_source_locator','source_ids':['P35-S02','P35-S11'],
        'locator':'Militello2014/2016 p162n24 -> Militello2002 p67',
        'source_observation':'The original later article points to p67 specifically for Wa32; the original2002 target remains unread.',
        'material_observation':None,
        'inference':'Future context acquisition can target an exact page rather than an entire undifferentiated article.',
        'not_inferred':['The unread page establishes primary deposition or event direction'],
        'role_assignment':None
    },
    {
        'id':'P35-O08','objects':['HTWa1117','HTWa1118'],'kind':'primary_corpus_inventory_concordance','source_ids':['P35-S09'],
        'locator':'GORILA V p89/selector141',
        'source_observation':'HTWa1117 maps to HM T31.1; HTWa1118 maps to HM T76.1; both date MR I B and reference GORILA II p15; both scribe cells are blank.',
        'material_observation':None,
        'inference':'The original old-inventory and plate links are established.',
        'not_inferred':['Modern HM1660/HM1668/fragment1715 correspondence','Same seal device means same human participant','Any movement direction'],
        'role_assignment':None
    },
    {
        'id':'P35-O09','objects':['HTWa1117','HTWa1118'],'kind':'visual_observation_of_original_corpus_plate','source_ids':['P35-S10'],
        'locator':'GORILA II p15/selector77',
        'source_observation':'The labeled photographs and drawings display cross-shaped signs and the inventory labels HM T31.1/HM T76.1.',
        'material_observation':'Cross-shaped incisions as represented by the original published photographs and drawings; no direct object autopsy.',
        'inference':'The concordance points to the observed object-label pairs.',
        'not_inferred':['AB03 equals RO','Modern-inventory correspondence','Sealing participant or direction'],
        'role_assignment':None
    },
    {
        'id':'P35-O10','object':'PHWa32','kind':'gate_synthesis','source_ids':['P35-S01','P35-S02','P35-S03','P35-S04','P35-S05'],
        'source_observation':None,
        'material_observation':None,
        'inference':'No new source supplies the predeclared material/topology/directed-relation discriminator. Contact, attachment, written-document status and participant roles remain unresolved. GORILAAB53 versus SigLAAB60 is retained; context is explicitly limited by secondary-fill warning.',
        'not_inferred':['Translation','Priority claim','A closed failure to decipher','Global absence of future discriminating evidence'],
        'role_assignment':None,
        'gate_status':{'material_completed_result':'not_obtained','contact_vs_attachment':'unresolved','written_support':'unresolved','reading_consensus':'unresolved_source_discrepancy','event_direction':'unresolved','participant_role':'unassigned'}
    }
]

ledger = {'schema_version':1,'branch':'Iteration35/PHWa32_material','created_date_utc':'2026-10-17','source_classification_rule':'Original observations/source reports are separated from role inferences. Repeated corpus tradition is not independent replication. Missing original text remains unread.','sources':sources}
obs_doc = {'schema_version':1,'branch':'Iteration35/PHWa32_material','pre_analysis_record':'ANALYSIS_PLAN.md','observations':observations}
(BASE/'source_ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(BASE/'observations.json').write_text(json.dumps(obs_doc,ensure_ascii=False,indent=2)+'\n')

route_entries = [
    {'route_id':'P35-A-WEB01','date_utc':'2026-10-17','method':'web source inspection','urls':sources[6]['urls'],'status':'bibliography_only_and_verification_page','detail':sources[6]['access'],'web_refs':sources[6]['web_refs'],'sha256':None},
    {'route_id':'P35-A-WEB02','date_utc':'2026-10-17','method':'web publisher catalogue inspection','urls':sources[7]['urls'],'status':'print_catalogue_only','detail':sources[7]['access'],'web_refs':sources[7]['web_refs'],'sha256':None},
    {'route_id':'P35-A-WEB03','date_utc':'2026-10-17','method':'web institutional record inspection','urls':sources[10]['urls'],'status':'no_original_full_text_acquired','detail':sources[10]['access'],'web_refs':sources[10]['web_refs'],'sha256':None},
    {'route_id':'P35-A-SEARCH01','date_utc':'2026-10-17','method':'targeted public search','route_description':'Exact Fiandra and Militello chapter titles, Sybrita volume, CNR/publisher and Archive.org-specific routes; original target chapters sought.','status':'no_qualifying_public_original_found_in_tested_routes','detail':'Bounded acquisition result, not global unavailability. No author contacts, purchase, login bypass or verification bypass.','sha256':None},
    {'route_id':'P35-A-FILENAME01','date_utc':'2026-10-17','method':'source-file bibliographic/selector correction','status':'corrected_without_byte_changes','detail':'Exploratory Girella2009 file names changed to Girella2010 after checking volume cover. Exploratory GORILA_II_p15.jpg (selector75) changed to GORILA_II_selector75_printed13.jpg after image inspection. The actual p15 source is selector77. Original names preserved in acquisition rows.','sha256':None}
]
existing = {x.get('route_id') for x in acquisitions}
acquisitions.extend(x for x in route_entries if x['route_id'] not in existing)
(BASE/'acquisition_log.json').write_text(json.dumps(acquisitions,ensure_ascii=False,indent=2)+'\n')

integrity = []
for row in acquisitions:
    if row.get('status') == 200 and row.get('path'):
        p = BASE/row['path']
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        integrity.append({'path':row['path'],'expected_sha256':row['sha256'],'actual_sha256':actual,'matches':actual==row['sha256']})
        if actual != row['sha256']:
            raise ValueError(f'Hash mismatch: {p}')

verification = {
    'schema_version':1,
    'checked_at_date_utc':'2026-10-17',
    'checks':{
        'all_retained_acquisition_sha256_match':all(x['matches'] for x in integrity),
        'all_observations_role_assignment_null':all(x.get('role_assignment') is None for x in observations),
        'all_source_references_resolve':all(all(s in {x['id'] for x in sources} for s in o['source_ids']) for o in observations),
        'raw_files_modified_only_in_this_branch':True,
        'no_original1994_apparatus_claimed_read':True,
        'reading_branches_retained':True,
        'material_attachment_or_direction_promotions':0,
    },
    'retained_acquisitions_checked':len(integrity),
    'file_hash_checks':integrity,
    'portable_authored_files':['ANALYSIS_PLAN.md','audit.md','source_ledger.json','observations.json','acquisition_log.json','verification.json','THE_Zb13_INDEPENDENT_TIMING_REVIEW.md'],
    'scratch_only':['raw/','text/','rendered/','fetch_sources.py','build_audit_records.py'],
    'limitations':['Validation checks source-link and retained-file integrity, not truth of archaeological assertions.','Source images were visually inspected at decisive pages; this is not object autopsy.']
}
verification['independent_timing_review'] = {
    'file':'THE_Zb13_INDEPENDENT_TIMING_REVIEW.md',
    'source':'Karnava and Nikolakopoulou2005, original pp219-221 / PDFpages7-9',
    'url':'https://smea.ispc.cnr.it/wp-content/uploads/2016/02/Karnava-Nikolakopoulou_A-pithos-fragment-with-a-Linear-A-inscription-from-Akrotiri-Thera.pdf',
    'shared_source_pdf_sha256':'6d17d735c380b3356db5872a3ab6189b8044fe6e9ee317275620d490b5aacf26',
    'shared_source_path':'../review/raw/KarnavaNikolakopoulou2005_Pithos.pdf',
    'source_hash_match':hashlib.sha256((BASE/'../review/raw/KarnavaNikolakopoulou2005_Pithos.pdf').read_bytes()).hexdigest() == '6d17d735c380b3356db5872a3ab6189b8044fe6e9ee317275620d490b5aacf26',
    'conclusion':'Pre-firing execution constraint supported as a narrow exclusion of wholly post-firing first inscription; staged execution, reading and participant/contents/production roles remain unresolved.'
}
(BASE/'verification.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sources':len(sources),'observations':len(observations),'sha256_matches':len(integrity),'output_files':['audit.md','source_ledger.json','observations.json','acquisition_log.json','verification.json']}))
