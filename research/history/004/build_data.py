"""Create the manually curated, source-linked observations used in this round.
No automatic whole-corpus scrape is represented here. Readings are not translations.
"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
BASE = 'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/'
records=[]
def add(id, kind, labels, seal, count=None, hand=None, hand_uncertain=False,
        label_uncertain=False, note='', faces=None, source_file=None, count_kind='exact'):
    records.append(dict(id=id,kind=kind,labels=labels,seal=seal,count=count,
        count_kind=count_kind,hand=hand,hand_uncertain=hand_uncertain,
        label_uncertain=label_uncertain,faces=faces or {},note=note,
        source=BASE+(source_file or id)+'.html'))
ht=[
(3001,'PA-SE-JA',142,3,'HT:107',False,False,{'b':['J']},'Fraction modifies an impression; count of impressions is not automatically a quantity of 3.'),
(3002,'PA-SE-JA',142,2,'HT:107',False,False,{},''),
(3003,'KA-RE-RO',142,3,None,False,False,{},''),
(3004,'TA-NI-KA',142,4,'HT:108',False,False,{'b':['SE']},''),
(3005,'TA-NI-KA',142,2,'HT:108',False,True,{'b':['SE']},'Final KA is treated conservatively as uncertain; not used in the strict hand test.'),
(3006,'WA-O-MI',142,2,None,False,False,{'b':['RA-PU3-RA']},'Reported coarser temper; physical provenance not reassessed.'),
(3007,'WA-DI-NI',142,2,'HT:109',False,False,{},''),
(3008,'WA-DI-NI',142,3,'HT:109',False,False,{'b':['RU-JA-TA-DI']},'Reported coarser temper; physical provenance not reassessed.'),
(3009,'*333-DI-SU-KA',142,4,'HT:109',True,False,{'b':['*188']},'Published hand is 109?; raw HTML checked. Reverse has *188.'),
(3010,'*333-DI-NA-SU-KA',142,4,'HT:109',True,False,{},'Published hand is 109?; raw HTML checked. Blank table cell is not independently verified absence of all reverse writing.'),
(3011,'ZU-DI-RA',142,2,'HT:110',False,False,{},''),
(3012,'ZU-DI-RA',142,2,'HT:110',False,False,{'b':['RE-RO']},''),
(3013,'*188',148,1,None,False,False,{},''),
(3014,'KU-MI-NA-QE',77,3,None,False,False,{'b':['CAP']},'Word spans faces a-b.'),
(3015,'KA-KU-PA',11,3,None,False,False,{'b':['*303']},'Commentary also reports a suggested erased *303+D; not treated as secure visible text.'),
(3016,'KA-KU-PA',21,2,'HT:111',False,False,{'b':['*304+PA','*303+D']},''),
(3017,'QA-KU-RE',21,5,None,False,False,{'a_extra':['DI','*306'],'b':['*625']},'DI and *306 may be separate logograms or DI-*306; not silently joined.'),
(3019,'TELA',33,3,None,False,False,{'b':['E']},'Three impressions corroborated by Weingarten 2017; fraction E on one impression. TELA not automatically equated with *164.'),
]
for num,label,seal,n,hand,hu,lu,faces,note in ht:
    add(f'HTWc{num}','roundel',[label],f'CMS II.6 {seal}',n,hand,hu,lu,note,faces)
# Eight fully transcribed selected cloth roundels; four damaged/unassigned entries
# are retained separately rather than used in the strict graph.
kh=[(2036,'*164d',5,169,'KH:55'),(2037,'*164d',5,169,'KH:55'),
(2038,'*164d',2,169,'KH:55'),(2039,'*164d',2,169,'KH:55'),
(2040,'*164b',1,169,None),(2041,'*164c',1,169,None),
(2042,'*164a',2,169,None),(2043,'*164a',3,165,None)]
for num,label,n,seal,hand in kh:
    add(f'KHWc{num}','roundel',[label],f'CMS V Supp.1A {seal}',n,hand)
for num,label,n,seal,hand in [(2010,'*409',9,158,None),(2017,'*411',3,170,'KH:54'),(2032,'*568',9,170,None)]:
    add(f'KHWc{num}','roundel',[label],f'CMS V Supp.1A {seal}',n,hand,
        note='Catalogue category; vessel versus human-composite interpretation is not an English word reading.')
add('KHWa1011','hanging_nodule',['*301'],'CMS V Supp.1A 169',None,'KH:51',
    note='Single sign on nodule; must not be conflated with *301 embedded in a ritual word.')
# Separate observation type for the two-seal object; seal IDs do not by themselves
# prove two distinct human individuals.
add('PYRWc4','roundel',['TI-?-I-SI?'],None,None,label_uncertain=True,
    note='Unknown sign after TI, last SI doubtful. Reverse category unknown; possible gold comparison is not adopted.',
    faces={'b':['UNKNOWN_LOGOGRAM']})
aux=[
 dict(id='KHWc2044+2096',label='*164a',seal='CMS V Supp.1A 165',count_lower_bound=5,
      status='possible_join',source=BASE+'KHWc2044+2096.html',
      note='Mirror joins 2044+2096; 2017 article discusses a possible relation of 2096 to 2095. Requires collation.'),
 dict(id='KHWc2045',label='*164d',seal=None,count_reported=6,status='seal_unassigned_and_format_unchecked',source=BASE+'KHWc2045.html',note='No seal catalogue entry supplied in consulted mirror; not filled from neighbouring records.'),
 dict(id='KHWc2095',label='*164d',seal='CMS V Supp.1A 165',count_lower_bound=2,status='reading_uncertainty_not_fully_verified',source=BASE+'KHWc2095.html',note='Clean-text extraction loses typographic apparatus; excluded from strict graph.'),
 dict(id='KHWc2111',label='*164d',seal='CMS V Supp.1A 169',count_lower_bound=1,status='fragmentary_count',source=BASE+'KHWc2111.html',note='Not combined with exact counts for an exact total.'),
]
weingarten='https://www.academia.edu/35702481/WHEN_ONE_EQUALS_ONE_THE_MINOAN_ROUNDEL'
data=dict(metadata=dict(title='Linear A: seal-linked constraints, round 4',date='2026-09-06',
    transcription_source='John G. Younger commentary mirrored by mwenge/lineara.xyz; manual selected extraction.',
    scope='31 core individually identified objects, four auxiliary damaged/unassigned records; not the complete corpus.',
    inspected_facsimiles=False,ground_truth_translations=False,
    warning='Readings and scribal assignments inherited from scholarship, not new autopsy. Clean-text extraction may flatten apparatus; flagged cases are excluded where relevant.'),
    records=records,auxiliary=aux,
    aggregate_edges=[dict(sign='*74',kind='hanging_nodule',seal='CMS V Supp.1A 169',
        source=weingarten,locator='printed p.105',note='Published six nodules but cited range 1006-1010 lists only five IDs. One aggregate edge, no invented sixth document; not added to specimen count.')],
    allocation=dict(id='PYRWc4',seals=[dict(seal='CMS II.6 234',impressions=2,ones_per_impression=[1,1]),dict(seal='CMS II.6 235',impressions=3,ones_per_impression=[1,1,1])],
        one_marks_source=weingarten,one_marks_locator='printed p.101, n.6',
        seal_mapping_status='Order of 2+3 is associated with ordered seal listing in the consulted commentary; confirm against original plate before treating exact association as definitive.',
        alternative_mapping_permitted=True,
        assumptions=['An impression represents an accountable unit.','A seal group identifies a responsibility stream, not necessarily a unique individual.'],
        semantic_unknowns=['action','transfer_direction','commodity','personal_names','written_word_meanings']),
    search_audit=dict(ht_numeric_paths_attempted=22,ht_successfully_read_ids=[r['id'] for r in records if r['id'].startswith('HTWc')],
        failed_plain_paths=['HTWc3018','HTWc3020','HTWc3021','HTWc3022'],
        search_resolved_not_fetched=['HTWc<3018>'],
        queries=[dict(query='AT 132',result='Search returned only HT Wc3019 and HT Wc<3018> entries plus duplicate item pages; no nodule connection identified. Search absence is not a corpus-wide absence proof.')],
        full_corpus_downloaded=False),
    literature=[dict(id='W2017',author='Judith Weingarten',year=2017,title='When one equals one: The Minoan roundel',url=weingarten,
        access='Author-posted HTML text; images/plates were not inspected.',license='Volume states CC BY 4.0.'),
    dict(id='W2024',author='Judith Weingarten',year=2024,title='The Cat in the Cretan Hieroglyphic Script: ma, What It Means, and Where It Leads',url='https://doi.org/10.1093/oso/9780198908746.003.0008',access='HTML chapter consulted; related argument, not independent replication.'),
    dict(id='W2025',author='Judith Weingarten',year=2025,title='Letting the Cretan-Hieroglyphic Cat Out of the Bag',url='https://bsa.academia.edu/judithweingarten/Papers',access='Author abstract only; no claim to have exhaustively checked novelty against full chapter.'),
    dict(id='BERG2025',author='Ina Berg',year=2025,title='Shaping Minoan Clay Tablets and Hanging Nodules: Contributions from Experimental Research and X-radiography',url='https://exarc.net/issue-2025-1/rev/shaping-minoan-clay-tablets',access='Research summary and description of document functions consulted; not used as new evidence for a lexical meaning.')])
assert len(records)==31,len(records)
(ROOT/'data/evidence.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
print(f'Wrote {len(records)} core objects + {len(aux)} auxiliary records')
