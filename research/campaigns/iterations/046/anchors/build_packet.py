"""Build C046 archaeological packet from explicitly reviewed sources.

This writes only the agent's working folder. It does not alter the frozen corpus.
The categorical comparison is qualitative: no probability is inferred from a
post-selected, four-occurrence sample.
"""
from pathlib import Path
import hashlib
import json

ROOT = Path('/workspace/scratch/d054f73438ae')
OUT = ROOT / 'phase046_agents/anchors'


def dump(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def local_meta(relative):
    path = ROOT / relative
    return {'local_path': str(path), 'bytes': path.stat().st_size,
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


sources = [
    {'id': 'MONTECCHI2024',
     'citation': 'Barbara Montecchi, Design and Origins of Linear A Picture-Based Signs, in Writing from Invention to Decipherment (2024), 171–188, especially 186–188 and fig.9.12.',
     'url': 'https://academic.oup.com/book/58672/chapter/485388397',
     'download_url': 'https://cris.unibo.it/retrieve/ace556f3-9a7d-4db0-8d30-5b37fdd7ab1e/OUP_writing.pdf',
     'authority': 'Original scholarly iconographic hypothesis; sign drawings derive from GORILA, not newly discovered ancient inscriptions.',
     'read_scope': 'Printed 186–188 text; printed 187 fig.9.12 actual pixels; referenced images compared with original GORILA pages.',
     'page_map': 'Printed 186=PDF205 (one-based); printed 187=PDF206.',
     'prior_exposure': 'C039 considered AB118; its bounded scope excluded A321. This packet evaluates an already-published A321 hypothesis, with no claim of scholarly priority.',
     **local_meta('phase046_root/sources/OUP_Writing_2024.pdf')},
    {'id': 'GORILA_I',
     'citation': 'Louis Godart and Jean-Pierre Olivier, Recueil des inscriptions en linéaire A, I (1976).',
     'url': 'https://lineara.xyz/papers/GORILA-Vol1.pdf',
     'authority': 'Original critical edition accessed through a public mirror.',
     'read_scope': 'Printed 12–13 HT6;168–169 HT102;326–327 TY3. Photos, facsimiles, normalized drawings, and relevant apparatus visually inspected.',
     'page_map': 'Zero-based PDF index = printed page +35.',
     **local_meta('phase045_agents/corpus/sources/GORILA-Vol1.pdf')},
    {'id': 'GORILA_III',
     'citation': 'Louis Godart and Jean-Pierre Olivier, Recueil des inscriptions en linéaire A, III (1976).',
     'url': 'https://lineara.xyz/papers/GORILA-Vol3.pdf',
     'authority': 'Original critical edition accessed through a public mirror; acquired by normal HTTP.',
     'read_scope': 'Printed 190–191 ZA18: photograph, facsimile, normalized drawing and apparatus visually inspected.',
     'page_map': 'Zero-based PDF index = printed page +24.',
     **local_meta('phase046_agents/anchors/sources/GORILA-Vol3.pdf')},
    {'id': 'GORILA_V',
     'citation': 'Louis Godart and Jean-Pierre Olivier, Recueil des inscriptions en linéaire A, V (1985).',
     'url': 'https://lineara.xyz/papers/GORILA-Vol5.pdf',
     'authority': 'Original critical edition addenda, corrigenda, and sign index, through public mirror.',
     'read_scope': 'Printed 28–29 IOZa7;298 A321 index;73–74 corrigenda checked, including HT102.4 correction of a different word. Actual pixels inspected.',
     'page_map': 'Zero-based PDF index = printed page +52.',
     **local_meta('phase045_agents/corpus/sources/GORILA-Vol5.pdf')},
    {'id': 'PHILLIPS2008',
     'citation': 'Jacqueline Phillips, Aegyptiaca on the Island of Crete in Their Chronological Context: A Critical Review, II: Catalogue (2008),35–36, no. 53.',
     'url': 'https://www.austriaca.at/0xc1aa5572%200x001bd0f0.pdf',
     'authority': 'Archaeological object catalogue and comparative assessment; catalogue explicitly says object not handled, so not a new autopsy.',
     'read_scope': 'No.53 HM Π 27695 and surrounding context/chronological caveat, printed 35–36, text and pixels.',
     'page_map': 'Supplied part begins printed 11; printed 35=PDF25.',
     'critical_caution': 'Archanes wooden slats are restored. Three perforated discs, frame and holes are ancient; restoration must not count as independent surviving wood. Egyptian-direction argument contested here.',
     **local_meta('phase046_agents/anchors/sources/Phillips2008_Catalogue_Part1.pdf')},
    {'id': 'FERRENCE_GIUMLIAMAIR2014',
     'citation': 'Susan Ferrence and Alessandra Giumlia-Mair, Bronze Age Metal Objects from East Crete, Greece, ISIJ International 54(5) (2014),1139–1146, especially 1145.',
     'doi': '10.2355/isijinternational.54.1139',
     'url': 'https://www.jstage.jst.go.jp/article/isijinternational/54/5/54_1139/_pdf/-char/en',
     'authority': 'Published scientific material study, by one of the analysts; sistrum results explicitly repeat Giumlia-Mair 2011, not a second experiment.',
     'read_scope': 'Metadata, relevant methods/context and1145 sistrum discussion; printed 1145 actual pixels inspected.',
     'page_map': 'Printed 1145=PDF7.',
     'critical_caution': 'This paper says Mochlos sistrum but does not print HMN 14398 at the analysis paragraph. Cross-publication joining to the pictured find is reasonable at object/site level, not an analytical specimen-ID join proved by this paragraph alone.',
     **local_meta('phase046_agents/anchors/sources/Ferrence_GiumliaMair2014.pdf')},
    {'id': 'MOCHLOS_PROJECT',
     'citation': 'Mochlos Archaeological Project, Rare Finds: The Bronze Sistrum.',
     'url': 'https://www.mochlosarchaeologicalproject.org/copy-of-mochlos-the-town-10',
     'authority': 'Excavation project account; corroborates instrument and local-manufacture interpretation, not a Linear A inscription.',
     'access': 'Web text acquired; image fetch failed; Fig. 9.12 supplies inspected object pixels.'},
    {'id': 'WEINGARTEN2025',
     'citation': 'Judith Weingarten, Letting the Cretan-hieroglyphic cat out of the bag, in M.E. Alberti, G. Dionisio and A.M. Jasink (eds), Meaningful Practices (2025),311–326, especially319–324.',
     'url': 'https://books.fupress.com/catalogue/meaningful-practices/15898',
     'download_url': 'https://media.fupress.com/files/pdf/24/15898/46241',
     'doi': '10.36253/979-12-215-0765-2',
     'authority': 'Original scholarly synthesis; figs13–14 reproduce or modify Melena 1987. Already-exposed seal169 evidence is not independent new ancient evidence.',
     'read_scope': 'Printed 319–324 text;323–324 figs 13–14 and wording actual pixels inspected.',
     'page_map': 'Printed 323=PDF336;324=PDF337.',
     'critical_caution': 'Melena 1987 not acquired; universal Bronze Age plucking assertion is not used as an established premise. Wicker/leather bag contents, washing/carding and movement to centre remain author hypotheses.',
     **local_meta('phase046_root/sources/Meaningful_Practices_2025.pdf')},
    {'id': 'NOSCH_ULANOWSKA2021',
     'citation': 'Marie-Louise Nosch and Agata Ulanowska, The materiality of the Cretan Hieroglyphic script: textile production-related referents to hieroglyphic signs on seals and sealings from Middle Bronze Age Crete, in The Social and Cultural Contexts of Historic Writing Practices (2021),73–100, especially87–88,97.',
     'doi': '10.2307/j.ctv2npq9fw.10',
     'url': 'https://www.researchgate.net/publication/361351692_The_materiality_of_the_Cretan_Hieroglyphic_script_textile_production-related_referents_to_hieroglyphic_signs_on_seals_and_sealings_from_Middle_Bronze_Age_Crete',
     'authority': 'Author-uploaded original scholarly analysis; comparator of multifunctional comb imagery, not direct A74 reading authority.',
     'read_scope': 'Web full-text relevant 87–88,97; methodology caution 75–76 and Table 5.1 comb row. PDF download unavailable; figure 5.5 not independently visually inspected in this packet.',
     'critical_caution': 'Authors do not class their cited comb motifs as script signs; these are not direct CH045 attestations. Image-to-operation ambiguity explicitly retained.'},
    {'id': 'DEL_FREO2024',
     'citation': 'Maurizio Del Freo, Rapport2016–2021 sur les textes en écriture hiéroglyphique crétoise, en linéaire A et en linéaire B, KO-RO-NO-WE-SA, Ariadne Supplement 5 (2024),87–124.',
     'url': 'https://ejournals.lib.uoc.gr/Ariadne/article/download/1843/1753/3478',
     'authority': 'Critical inscription report and bibliography, used for acquisition screening.',
     'read_scope': 'New-inscription inventory, especially94–95 Zominthos tablet and relevant KN/KH objects. No decisive positive claim based on this screening.',
     **local_meta('phase046_agents/anchors/sources/DelFreo2024.pdf')},
    {'id': 'MELENA1987_UNACQUIRED',
     'citation': 'José L. Melena, On the Linear B Ideogrammatic Syllabogram ZE, Minos 20–22 (1987),389–457/458.',
     'authority': 'Original source behind Weingarten 2025; located bibliographically, not acquired/read.',
     'access': 'Both search engines found references only; official Minos archive omits20–22. No contact or purchase attempted.',
     'official_archive': 'https://revistas.usal.es/dos/index.php/0544-3733/en/issue/archive'},
]
dump('SOURCE_LEDGER.json', {
    'campaign': 'C046 archaeological anchors', 'date': '2026-11-11',
    'source_independence_rule': 'New publication date and newly acquired file do not create a new ancient object or independent observation.',
    'sources': sources,
    'rights': 'Full PDFs and original-page renderings are private research references. Parent should preserve privately; do not publish source images without appropriate rights. Derived reports/JSON state original analytical conclusions with citations.',
    'rendering_warning': 'Preliminary navigation and mistaken-page renderings were discarded. Only explicitly cited target pages remain in figures/.'})

rows = [
    {'object_id': 'HT6a', 'inventory': 'HM8', 'source': 'GORILA_I', 'printed_pages': [12,13],
     'support': 'clay tablet', 'physical_line': '3, quantity continues in 4',
     'local_sequence': 'MA-*321 10', 'preceding_syllabograms': ['MA'],
     'preceding_word_boundary': 'entry begins after preceding fraction',
     'right_boundary': 'numeral 10, across line break', 'word_end_observed': True,
     'separate_commodity_after': None, 'A321_status': 'accepted',
     'picture': 'Small open/tapering top, three horizontal levels with short ticks, stem and foot; facsimile more schematic than TY/ZA.'},
    {'object_id': 'TY3a', 'inventory': 'HM1373+1375', 'source': 'GORILA_I', 'printed_pages': [326,327],
     'support': 'clay tablet', 'physical_line': '1',
     'local_sequence': ']ZA-*321 OLE+KI 15 [fraction sign retained without needing numerical value]',
     'preceding_syllabograms': ['ZA'], 'preceding_word_boundary': 'left broken',
     'right_boundary': 'separate oil-compound logogram', 'word_end_observed': True,
     'separate_commodity_after': 'OLE+KI', 'A321_status': 'accepted',
     'picture': 'Arch/frame, two transverse bars, several short vertical ticks, lower stem and foot.'},
    {'object_id': 'ZA18a', 'inventory': 'Face a: HM1631+1634+1635+1643+1646+1647+14 fragments; face b separate HM1632+2 fragments',
     'source': 'GORILA_III', 'printed_pages': [190,191],
     'support': 'clay tablet', 'physical_line': '1',
     'local_sequence': 'KU-*321 · GRA+PA 2 [two fraction signs]',
     'preceding_syllabograms': ['KU'], 'preceding_word_boundary': 'preceding lost text and divider retained separately',
     'right_boundary': 'word-divider then separate grain-compound logogram', 'word_end_observed': True,
     'separate_commodity_after': 'GRA+PA', 'A321_status': 'accepted',
     'picture': 'Arch/frame, two transverse bars, internal short marks, long stem and foot; very close to sistrum structure.'},
    {'object_id': 'IOZa7', 'inventory': 'HM3784', 'source': 'GORILA_V', 'printed_pages': [28,29],
     'support': 'fragmentary stone libation table', 'physical_line': 'single extant line',
     'local_sequence': 'A-TA-I-*301-WA-JA · JA-TI-*321[',
     'preceding_syllabograms': ['JA','TI'], 'preceding_word_boundary': 'divider after first formulaic group',
     'right_boundary': 'broken immediately after sign; end of word NOT preserved', 'word_end_observed': False,
     'separate_commodity_after': None, 'A321_status': 'accepted but damaged at right edge',
     'picture': 'Partly lost frame and bars near broken edge, stem/foot; standardized index form is not additional surviving ancient detail.'},
    {'object_id': 'HT102', 'inventory': 'HM1320', 'source': 'GORILA_I', 'printed_pages': [168,169],
     'support': 'clay tablet', 'physical_line': 'MA at end 3, disputed sign at start 4',
     'local_sequence': 'MA-ZỤ 3 [GORILA normalization] OR MA-*321̣ 3 [Montecchi 2024 proposal]',
     'preceding_syllabograms': ['MA'], 'preceding_word_boundary': 'entry after preceding numeral 10',
     'right_boundary': 'numeral 3', 'word_end_observed': True,
     'separate_commodity_after': None, 'A321_status': 'disputed; optional fifth occurrence only',
     'picture': 'Round/arched top and bars visible; lower half substantially damaged. Possible A321 outline resembles other examples but is not a secure additional token.'},
]
dump('READING_OVERLAYS.json', {
    'principle': 'Physical-line and entry structure separated; no source uncertainty silently repaired. Roman phonetic labels are conventional transferred readings, not proof of Linear A pronunciation.',
    'occurrences': rows,
    'corrections_to_discovery_metadata': [
        'HT102 target is GORILA I168–169 and HM1320, not the discovery metadata I176–177/HM1333.',
        'IOZa7 target is GORILA V28–29 and HM3784, not discovery metadata IV14/unknown museum number.',
        'IOZa7 right-hand break and TY3a left-hand break must be retained although transliteratedWords omits them.',
        'ZA18 two fraction signs are kept as signs; frozen label double mina is not treated as a proven unit.',
        'HT102 doubtful A321 is alternative to ZU after MA, not the separate VIR-like entry earlier on the tablet.',
    ],
    'primary_index': {'source':'GORILA_V','printed_page':298,'A321_entries':['TY3a.1','IOZa7','HT6a.3','ZA18a.1'],'HT102_in_A321_index':False},
    'corrigenda_scope': 'GORILA V 73 corrects another HT102.4 word (I-KA); it does not settle the damaged MA-ZU/A321 reading.'})

dump('OBJECT_LEDGER.json', {
    'written_objects': rows,
    'material_comparators': [
        {'object_id':'Archanes-Phourni-sistrum','inventory':'HM Π 27695','sources':['MONTECCHI2024','PHILLIPS2008'],
         'context':'Burial Building9, southern room3, middle burial layer beside a child burial in pithoid vessel; catalogue date MM IA(–B?) context, MM IA object.',
         'material':'clay','dimensions_cm':{'length':18,'max_width':6.9,'frame_height':10},
         'observed_or_catalogued_features':['flat handle','oval/arched frame','two holes each side','three separate perforated discs'],
         'restoration':'wooden crossbars lost and restored; cannot count visible restored wood as surviving ancient component',
         'inscribed_A321':False,'join_class':'typological/pictorial comparator, no same-object writing/content join'},
        {'object_id':'Mochlos-sistrum','inventory':'HMN 14398 in Montecchi fig. 9.12; analytical paragraph does not repeat inventory',
         'sources':['MONTECCHI2024','FERRENCE_GIUMLIAMAIR2014','MOCHLOS_PROJECT'],
         'context':'Late MinoanI; Merchant’s Hoard in published analytical account. A cache ready for trade is the authors’ interpretation, not a transaction independently identified in Linear A.',
         'material':'copper-based metal with differentiated crosspin/disc alloys',
         'image_features':['closed elongate frame','handle','two crosspins with projecting bent ends','remaining disc'],
         'reported_component_analyses_mass_percent':{'crosspins':{'Ag':8,'Sn':5},'discs':{'Ag':5,'Sn':5},'handle':{'Sn_approx':2}},
         'analytical_independence':'2014 repeats2011 results; counted as one analytical source family',
         'inscribed_A321':False,'join_class':'pictorial comparator with independently studied instrument construction; no object inscription'},
    ],
    'A74_comparators': {
        'source':'WEINGARTEN2025','figures':[13,14],
        'chain_proposed_by_author':'CH045 → A74 → B*235; separate from Linear B ZE',
        'Linear_B_contexts_reported_by_author':['KN K740.5','KN R1562+1563'],
        'original_Melena 1987_read':False,
        'raw_material_seal_bridge_prior_exposed':'CMS VS1A169 and the *164/A301/A74 document association already considered in prior campaigns; not new or independently replicated by2025 paper.',
        'serious_operational_alternatives':['wool plucking','preparing fibres for spinning','weft beating','other toothed tool or conventional symbol'],
        'independent_comparator_scope':'Nosch/Ulanowska 2021 discusses actual seal-image contexts for multifunctional combs; no direct identification of those comb motifs with CH045 or A74 is claimed here.'
    }})

accepted = [x for x in rows if x['A321_status'].startswith('accepted')]
optional = [x for x in rows if x['A321_status'].startswith('disputed')]
summary = {
    'accepted_objects':len(accepted), 'optional_objects':len(optional),
    'accepted_with_preceding_syllabograms':sum(bool(x['preceding_syllabograms']) for x in accepted),
    'accepted_with_observed_right_word_end':sum(x['word_end_observed'] for x in accepted),
    'accepted_with_right_break_instead_of_word_end':[x['object_id'] for x in accepted if not x['word_end_observed']],
    'accepted_with_following_separate_commodity_logogram':[x['object_id'] for x in accepted if x['separate_commodity_after']],
    'phonetic_value_recovered':None,'lexeme_translation_recovered':None,
    'model_results':[
        {'model':'Sistrum supplied the image behind A321','grade':'favored pictorial hypothesis',
         'basis':'Composite handle/frame/bar/disc-like structure and Cretan material comparators.',
         'rival':'Another handled open-frame implement, conventional schematic motif, or unknown pictorial prototype; no exhaustive candidate universe scored.'},
        {'model':'A321 functions as a phonogram in the reviewed words','grade':'favored functional inference',
         'basis':'All four accepted occurrences follow other syllabograms; two precede distinct commodity logograms; one is in a non-accounting formula on a stone table.',
         'rival':'A non-phonetic class marker attached to written groups or mixed phonetic/logographic use remains possible.'},
        {'model':'A321 is exclusively a free-standing count-logogram for instruments','grade':'disfavored by reviewed occurrence structure',
         'basis':'No accepted free-standing instrument-count entry in this packet; commodity counting is separately marked in TY/ZA.',
         'rival':'Broader mixed-use or specialized instrument-related language is not excluded.'},
        {'model':'A74 marks a wool-plucking operation or delivery of plucked wool','grade':'unresolved stronger interpretation',
         'basis':'Published toothed-tool comparison plus inherited textile-domain association make this a substantive candidate.',
         'rival':'Other textile operations, raw-material classes, a tool label, or administrative category explain the same observations without exact plucking or delivery.'}
    ],
    'statistics_note':'Descriptive counts only. No p-value, independence multiplier, or numerical confidence assigned to selected hypotheses.'
}
dump('MODEL_COMPARISON.json', summary)
print(json.dumps(summary,ensure_ascii=False,indent=2))
