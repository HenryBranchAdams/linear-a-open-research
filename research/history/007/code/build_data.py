"""Curated transcription excerpts, not a newly edited Linear A corpus.

The source texts were read through research tools. This script records the selected
observations explicitly, preserving the distinction between a sign reading, a word
boundary, and an uncertainty in the accompanying number. No translations are input.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
BASE='https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/'
SOURCES=[]
for doc in ['ZA10','ZA9','HT7','HT10','HT98','HT6','HT88','HT29','ZA20','KH20','KH7','KH16','KNZa10','IOZa6','ZA14','HT31','HT62[+]73','KNZa17','HTWc3014','HT17','ZAZb3']:
    SOURCES.append({'id':doc,'title':f'John G. Younger, {doc}: transcription and commentary (digital mirror)',
        'url':BASE+doc+'.html','type':'scholarly transcription and commentary',
        'access':'Text inspected; no new inspection of original object or facsimile.',
        'access_scope': 'Round 7 text check' if doc not in ['IOZa6','HT62[+]73'] else 'Round 6 / conversation-source transcription retained; not a new independent witness',
        'consulted_date':'2026-09-06'})
SOURCES.extend([
 {'id':'THOMAS','title':'Rose Thomas, Some reflections on morphology in the language of the Linear A libation formula',
  'url':'https://www.finnishsyntax.co.uk/wp-content/uploads/sites/3/2022/01/Reflections_on_Morphology_in_the_Language_of_the_Linear_A_Libation_Formula.pdf',
  'type':'author-hosted manuscript','access':'Parsed manuscript text inspected. Web screenshot requests failed; no new visual epigraphy.',
  'locator':'Discussion of ZA Zb 3, agreement and proposed -e ending, manuscript pp. 7-9.',
  'bibliographic_note':'Hosted manuscript has placeholder issue/page metadata. Do not use it as a newly verified final edition.'},
 {'id':'KARNAVA2016','title':'Artemis Karnava (2016), On sacred vocabulary and religious dedications: the Minoan libation formula',
  'url':"https://www.researchgate.net/publication/316285128_On_sacred_vocabulary_and_religious_dedications_the_Minoan_%27libation_formula%27",
  'type':'author-uploaded conference paper, in Metaphysis, Aegaeum 39, pp. 345-355',
  'access':'Relevant text and notes 61-63 inspected in author-upload HTML full text. Plate CVIIIb not successfully inspected.',
  'locator':'Paragraph on Cretan pithos imported to Akrotiri, AB 08-59-06-46; notes 61-63.',
  'bibliographic_note':'Conference was April 2014; proceedings publication is 2016, not 2014.'},
 {'id':'SIGLA7','title':'Salgarella and Castellan, SigLA, HT 7a',
  'url':'https://sigla.phis.me/document/HT%207a/index-word.html',
  'type':'researcher-maintained sign database','access':'Metadata page inspected; dynamically rendered sign sequences absent in current web parse. Not counted as a second transcription witness.'},
 {'id':'INDEX','title':'Inherited round-6 screening index derived from Linear A Explorer relations/nodes.js',
  'url':'https://github.com/mwenge/lineara.xyz/blob/master/relations/nodes.js',
  'type':'derived discovery index, NOT critical edition',
  'access':'Packaged CSV read locally. Source blob and manual-normalization caveats are retained in data/index_provenance.json.'}
])
OBS=[]
def add(id,doc,portion,form,*,display=None,q=None,qkind='written',qu=False,site=None,lb='closed_as_edited',rb='closed_as_edited',doubt=(),restored=(),seg=False,associated=(),following=None,notes='',source=None):
    OBS.append(dict(id=id,document=doc,portion=portion,signs=form.split('-'),display=display or form,
        left_boundary=lb,right_boundary=rb,doubtful_positions=list(doubt),restored_positions=list(restored),
        segmentation_disputed=seg,quantity_notation=q,quantity_kind=qkind if q else None,quantity_uncertain=qu,
        site=site,associated_signs=list(associated),following_expression=following,notes=notes,
        source_id=source or doc,independent_action=None,independent_participant_role=None))
add('za10_tanate','ZA10','a.1','TA-NA-TE',q='2',site='ZA')
add('za10_atanate','ZA10','a.2','A-TA-NA-TE',q='1',site='ZA')
add('ht7_tanati','HT7','a.4','TA-NA-TI',q='1',site='HT',associated=['VIR (at heading, not immediately after this word)'],notes='Listed below QE-TI • VIR and other quantity-bearing labels; no source/recipient role identified.')
add('ht10_tanati','HT10','b.4','TA-NA-TI',q='9 E',qkind='numeral and fraction sign',site='HT',notes='No commodity is explicitly written next to this entry. Fraction E is retained as a sign, not translated here.')
add('ht98_tanati','HT98','a.2','TA-NA-TI',q='J E',qkind='fraction signs',site='HT',notes='The two fraction signs are not converted into a claimed unit of measure.')
add('za9_atana_gap','ZA9','.4-5','A-TA-NA-?',display='A-TA-NA-[one unresolved sign]',q='2',qu=True,site='ZA',doubt=[3],associated=['OVIS+SI'],notes='Source default is A-TA-NA-[•]. Commentary suggests final TE tentatively. TI is NOT a supplied reading. Whole group is delimited as edited; last sign is unresolved.')
add('akrotiri_atana46','Akrotiri_pithos_Karnava2016','pre-firing inscription','A-TA-NA-*46',site='Thera (findspot); Crete (reported manufacture)',source='KARNAVA2016',notes='Transcription and pre-firing/import context reported by Karnava after Boulotis. Precise modern corpus ID not independently verified. AB46 is kept as a number: its JE value is not assumed. Not included in the inherited-index counts.')
add('ht6_kapa','HT6','a.1','KA-PA',site='HT',following='DA-TA-RA',notes='Heading ending in divider, without immediately assigned quantity.')
add('ht6_kapaqe','HT6','a.4-5','KA-PA-QE',q='5 J E',qkind='numeral and fraction signs',site='HT',following='DA-QE-RA',notes='More text follows. A subgroup may end here; cannot reject every coordination analysis.')
add('ht6_datara','HT6','a.1-2','DA-TA-RA',q='15',site='HT',associated=['TE','FIC'],notes='DA-TA-RA • TE • FIC 15.')
add('ht88_datare','HT88','.6','DA-TA-RE',q='1',site='HT',notes='One of the unit entries in the KI-RO section; name-like context is an interpretation.')
add('ht88_pajare','HT88','.5','PA-JA-RE',q='1',site='HT')
add('za10_pajare','ZA10','b.5-6','PA-JA-RE',q='1',site='ZA',notes='Identity of reference across sites is not established.')
add('ht6_sama','HT6','b.5-6','SA-MA',q='35',site='HT')
add('za10_sama','ZA10','b.3-4','SA-MA',q='5',site='ZA',notes='Control against a universal instruction to add SE to every HT label at ZA; not a counterexample to lexeme-specific inflection.')
add('ht29_rumata','HT29','.1','RU-MA-TA',q='2[',qu=True,site='HT',notes='Word is complete as edited; doubt and damage concern its quantity.')
add('za20_rumatase','ZA20','.3','RU-MA-TA-SE',q='3',site='ZA')
add('kh20_dureza','KH20','.4','DU-RE-ZA',display=']DU?-RE-ZA •',q='J',qkind='fraction sign',site='KH',lb='broken',doubt=[0],associated=['*303+E','FIC'],notes='Source also allows initial SE. Not a secure complete bare form.')
add('za10_durezase_a','ZA10','a.5','DU-RE-ZA-SE',q='2',qu=True,site='ZA')
add('za10_durezase_b','ZA10','b.1-2','DU-RE-ZA-SE',q='5',site='ZA',associated=['VINb'],notes='Same complete expression on both faces: the ending alone does not distinguish face A from face B.')
add('kh7_utaise','KH7','b.2','U-TA-I-SE',q='J[',qu=True,qkind='fraction sign, damaged continuation',site='KH',associated=['*303+D'])
add('kh16_utaisi','KH16','.2','U-TA-I-SI',display=']U-TA-I-SI',site='KH',lb='broken',associated=['*303+D'],notes='Same following composite sign as KH7, but missing left boundary and no readable quantity.')
add('kn10_face_a','KNZa10','face a, segment only','JA-SA-SA-RA-MA',display='JA-SA-SA-RA-MA-',site='KN',rb='continues_on_next_face',notes='Next face starts -NA. Do not count this as a complete MA-ending word.')
add('kn10_joined','KNZa10','faces a-b, one group','JA-SA-SA-RA-MA-NA',site='KN',notes='Same object and group as kn10_face_a, not another independent occurrence.')
add('io6_jasasara','IOZa6','third expression','JA-SA-SA-RA-ME',site='IO',notes='Inherited source-checked complete comparator. No new physical inspection.')
add('za14_panuqe','ZA14','.4','PA-NU-QE',q='2',site='ZA',following='JA-WI[',notes='There is written material after this QE-ending expression.')
add('za14_jawi','ZA14','.4','JA-WI',display='JA-WI[',site='ZA',rb='broken',notes='Only used as evidence that text follows PA-NU-QE, not as a complete word.')
add('ht31_pataqe','HT31','.6','PA-TA-QE',q='3000',site='HT',associated=['*402VAS'],notes='Spelled expression associated with a vessel sign. Index *815-PA-TA-QE merges the sign with the spelling. Vessel-name versus other qualifier is unresolved; grouped here as a spelling, not proof of an inflected noun.')
add('ht73_saroqe','HT62[+]73','small fragment HT73 .3','SA-RO-QE',display='SA-RO-QE[',site='HT',rb='broken',notes='Not three independent occurrences: alias pages HT62, HT73 and joined-display pages reuse the fragment.')
add('kn17_jaqe','KNZa17','preserved fragment','JA-QE',display=']-JA-QE •',site='KN',lb='broken',notes='Search excerpt checked; whole file not newly fetched. Left boundary is missing.')
add('wc3014_kuminaqe','HTWc3014','a-b','KU-MI-NA-QE',q='3',qkind='seal impressions, NOT written numeral',site='HT',associated=['CAP'],seg=True,notes='Modern cross-face grouping is provisionally adopted; older split analyses exist. Neither CAP association nor impressions translate QE.')
add('ht17_sidare','HT17','.3','SI-DA-RE',q='5',site='HT',associated=['VIN (heading)'],notes='GO2 SI-DA-RO comparator was not successfully retrieved this pass, so pair stays partially audited.')
for id,portion,form in [('zazb3_didikase','.1','DI-DI-KA-SE'),('zazb3_asamune','.1','A-SA-MU-NE'),('zazb3_ase','.1','A-SE')]:
    add(id,'ZAZb3',portion,form,site='ZA',notes='In sequence after VINa 32. Thomas discusses a possible shared -e ending; it remains a grammatical interpretation.')

PAIRS=[
 {'short':'KA-PA','long':'KA-PA-QE','suffix':'QE','observation_ids':['ht6_kapa','ht6_kapaqe'],'verdict':'Both complete as edited; different document positions, same referent unproved.'},
 {'short':'SA-RO','long':'SA-RO-QE','suffix':'QE','observation_ids':['ht73_saroqe'],'verdict':'Long form has broken right boundary; no securely bounded ending here.'},
 {'short':'RU-MA-TA','long':'RU-MA-TA-SE','suffix':'SE','observation_ids':['ht29_rumata','za20_rumatase'],'verdict':'Complete words; differing sites and unproved identity prevent semantic-role assignment.'},
 {'short':'DU-RE-ZA','long':'DU-RE-ZA-SE','suffix':'SE','observation_ids':['kh20_dureza','za10_durezase_a','za10_durezase_b'],'verdict':'Short form has broken left boundary and doubtful first sign; not a secure minimal pair.'}
]
AUDITS=[
 {'forms':['A-DA-RA','A-DA-RO'],'status':'index_only','ids':[]},
 {'forms':['DA-TA-RA','DA-TA-RE'],'status':'complete_written_comparison','ids':['ht6_datara','ht88_datare'],'caveat':'Different contexts do not establish same referent or morphology.'},
 {'forms':['JA-SA-SA-RA-MA','JA-SA-SA-RA-ME'],'status':'boundary_problem','ids':['kn10_face_a','kn10_joined','io6_jasasara'],'caveat':'Audited MA is a face segment continuing -NA; not an independent complete word.'},
 {'forms':['KU-*79-NA','KU-*79-NI'],'status':'index_only','ids':[]},
 {'forms':['SI-DA-RE','SI-DA-RO'],'status':'partial_source_audit','ids':['ht17_sidare'],'caveat':'GO2 retrieval failed; SI-DA-RO not reverified.'},
 {'forms':['TA-NA-TE','TA-NA-TI'],'status':'complete_written_comparison','ids':['za10_tanate','ht7_tanati','ht10_tanati','ht98_tanati'],'caveat':'TE/TI difference is perfectly confounded with site in these audited records.'},
 {'forms':['U-TA-I-SE','U-TA-I-SI'],'status':'boundary_problem','ids':['kh7_utaise','kh16_utaisi'],'caveat':'SI-form has missing left boundary; shared *303+D context is observed but not a directional anchor.'}
]
for name,data in [('sources.json',SOURCES),('observations.json',OBS),('suffix_pair_audit.json',PAIRS),('vowel_pair_audit.json',AUDITS)]:
    (ROOT/'data'/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print('Saved',len(OBS),'selected observation rows and',len(SOURCES),'sources.')
