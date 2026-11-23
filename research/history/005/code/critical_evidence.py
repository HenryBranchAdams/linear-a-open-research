"""Manually curated readings for a selected source audit, not a critical edition.

Signs and uncertainty are separate fields. An unqualified sign means that the
consulted transcription does not flag it; it is not an independent rereading.
"""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://github.com/mwenge/lineara.xyz/blob/master/commentary/'
sources = {
 'INDEX': {'title':'Derived network-label index', 'author':'mwenge / Linear A Explorer', 'url':'https://github.com/mwenge/lineara.xyz/blob/master/relations/nodes.js', 'blob_sha':'a300fc577064f91aa0edc1748585c220c8485dc1', 'kind':'Screening index; suppresses uncertainty and includes nonwords'},
 'HTWc3009': {'title':'HT Wc 3009', 'edition':'GORILA II:74; Hallager, Roundel 2:21'},
 'HTWc3010': {'title':'HT Wc 3010', 'edition':'GORILA II:75; Hallager, Roundel 2:22'},
 'HTWc3014': {'title':'HT Wc 3014', 'edition':'GORILA II:76; Hallager, Roundel 2:26', 'blob_sha':'d9253dd5aa7120190e96616472e453d4ea0db230'},
 'HT54': {'title':'HT 54', 'edition':'GORILA I:104–105', 'blob_sha':'3c40d9ed723cd53c4ccd300735b1fca027571299'},
 'NAGY2019': {'title':'Minoan and Mycenaean fig trees: some retrospective and prospective comments, section 3', 'author':'Gregory Nagy', 'url':'https://classical-inquiries.chs.harvard.edu/minoan-and-mycenaean-fig-trees-some-retrospective-and-prospective-comments/', 'kind':'Author research essay; relevant section retrieved through web search extracts. Full page open timed out. Proposes Linear A ku-mi-na as cumin, citing his 1963 study. Not treated as an established translation; historical reference Cr IV 51 not reconciled to modern catalogue in this session.'},
 'RAISON1959': {'title':'État actuel des travaux sur le linéaire A', 'author':'Jacques Raison', 'url':'https://www.persee.fr/doc/bude_0004-5527_1959_num_1_3_3865', 'kind':'Research survey, pp. 323–325; search-accessible text already reports a speculative cumin interpretation of ku-mi-na-qe. Used only to establish that such an interpretation predates this project.'},
 'PKZa20': {'title':'PK Za 20', 'edition':'Driessen 1994', 'blob_sha':'dde3cc7bd3b5adf5126726ae400d780f0ee926bf'},
 'TLZa1': {'title':'TL Za 1', 'edition':'GORILA IV:58–59', 'blob_sha':'386781454d8f10a438e9f8e1076d0d8f4d6626c7'},
 'HT26': {'title':'HT 26', 'edition':'GORILA I:46–47'},
 'HT7': {'title':'HT 7', 'edition':'GORILA I:14–15'},
 'HT10': {'title':'HT 10', 'edition':'GORILA I:20–21'},
 'HT98': {'title':'HT 98', 'edition':'GORILA I:160–161'},
 'HT97': {'title':'HT 97', 'edition':'GORILA I:158–159'},
 'ZA10': {'title':'ZA 10', 'edition':'GORILA III:168–171', 'blob_sha':'ae05a6934579931d3341ec1fd926f68298c3c5da'},
 'HT103': {'title':'HT 103', 'edition':'GORILA I:170–171', 'blob_sha':'ebc6d100aef44ddeebb1906314cbe70da0a6f1c4'},
 'HT104': {'title':'HT 104', 'edition':'GORILA I:170–171', 'blob_sha':'d915dc27b1c61dc3459e67b063fdc0e15c3c27be'},
 'HT119': {'title':'HT 119', 'edition':'GORILA I:202–203'},
 'SIGLA': {'title':'SigLA: The Signs of Linear A, a palaeographical database', 'author':'Ester Salgarella and Simon Castellan', 'url':'https://www.inscribercproject.com/SigLA/paper.html', 'kind':'Methodological research: variable sign function; uncertainty; transliteration limits'},
 'PRIOR_ZA10': {'title':'The Decipherment of Minoan Linear A, Volume I (author website)', 'author':'Peter G. van Soesbergen', 'url':'https://sites.google.com/view/minoan-script/volume-i', 'kind':'Prior discussion of the same ZA 10 resemblances. Author advocates a Hurrian decipherment; those translations are not adopted here.'}
}
for key,s in sources.items():
 if 'url' not in s:
  s.update(author='John G. Younger',url=BASE+key+'.html',kind='Author transcription/commentary mirrored by Linear A Explorer')
 s['accessed']='2026-09-06'
 s['edition_note']='Edition references copied from the consulted source; citing an edition does not imply its plates were inspected in this session.'
records=[]
def add(rid,doc,line,text,*,left_open=False,right_open=False,uncertain=(),restored=(),ambiguous=False,q=None,q_uncertain=False,**kw):
 records.append(dict(id=rid,document=doc,line=line,signs=text.split('-'),left_open=left_open,right_open=right_open,uncertain_positions=list(uncertain),restored_positions=list(restored),segmentation_ambiguous=ambiguous,quantity=q,quantity_uncertain=q_uncertain,source=doc,**kw))
add('wc9','HTWc3009','a','*333-DI-SU-KA',q='4',quantity_kind='seal_impressions',seal='CMS II.6 142',scribe='109?',reverse_catalogue='*188')
add('wc10','HTWc3010','a','*333-DI-NA-SU-KA',q='4',quantity_kind='seal_impressions',seal='CMS II.6 142',scribe='109?',reverse_catalogue=None)
add('pk20','PKZa20','preserved fragment','U-NA-KA',left_open=True,right_open=True,display='] U-NA-KA-[')
add('tl1','TLZa1','b','U-NA-KA-NA',right_open=True,uncertain=(3,),display='U-NA-KA-NA?-[SI',editorial_continuation='SI; restored after the break, not an observed terminal sign')
add('ht26','HT26','a.2','TA-TI',q='21',quantity_kind='entry_quantity',scribe='3')
add('ht97','HT97','a.5','TA-TI',q='2',quantity_kind='entry_quantity',scribe='7')
add('ht7','HT7','a.4','TA-NA-TI',q='1',quantity_kind='entry_quantity',scribe='11')
add('ht10','HT10','b.4','TA-NA-TI',q='9+E',quantity_kind='entry_quantity',note='E retained symbolically; no conversion to litres or persons.')
add('ht98','HT98','a.2','TA-NA-TI',q='J+E',quantity_kind='entry_quantity',note='Fraction signs retained symbolically.')
add('za10_tanate','ZA10','a.1','TA-NA-TE',q='2',quantity_kind='entry_quantity',scribe='ZA 4',record_class='label then quantity')
add('za10_akumina','ZA10','a.1–2','A-KU-MI-NA',q='1',quantity_kind='entry_quantity',scribe='ZA 4',record_class='label then quantity')
add('za10_atanate','ZA10','a.2','A-TA-NA-TE',q='1',quantity_kind='entry_quantity',scribe='ZA 4',record_class='label then quantity')
add('za10_amidau','ZA10','a.3','A-MI-DA-U',q='1',quantity_kind='entry_quantity',scribe='ZA 4',record_class='label then quantity')
add('za10_adukumina','ZA10','a.3–4','A-DU-KU-MI-NA',q='1',quantity_kind='entry_quantity',scribe='ZA 4',record_class='label then quantity')
add('za10_daipita','ZA10','a.4–5','DA-I-PI-TA',q='1',quantity_kind='entry_quantity',scribe='ZA 4',record_class='label then quantity')
add('ht103_open','HT103','.2','DA-KU-SE-NE',right_open=True,q='6+J',q_uncertain=True,display='DA-KU-SE-NE[ ]6? J',scribe='3')
add('ht103_dakuna','HT103','.4','DA-KU-NA',q='1',scribe='3')
add('ht103_closed','HT103','.4–5','DA-KU-SE-NE',q='1',scribe='3')
add('ht104a','HT104','.1–2','DA-KU-SE-NE-TI',uncertain=(1,),ambiguous=True,q='45+J',scribe='5',alternative='DA-KU?-SE-NE | TI',note='KU is underlined in the source; no independent rereading.')
add('ht104b','HT104','.2–3','I-DU-TI',ambiguous=True,q='20+J',q_uncertain=True,scribe='5',alternative='I-DU | TI',note='The second J is underlined in the source.')
add('ht104c','HT104','.3–4','PA-DA-SU-TI',uncertain=(0,1,2,3),ambiguous=True,q='29',scribe='5',alternative='PA?-DA?-SU? | TI?',note='All four signs underlined in the source.')
add('ht104_total','HT104','.5','KU-RO',q='95',scribe='5')
add('ht119_ti','HT119','.3','TI',q='7',note='Listed separately in the logogram column; this does not force that use on HT 104.')
add('wc14','HTWc3014','a–b','KU-MI-NA-QE',q='3',quantity_kind='seal_impressions',seal='CMS II.6 77 / AT84',following_sign='CAP',preceding_divider_for_following_sign=True,note='Word runs across faces a–b in the consulted transcription. CAP is the conventional goat logogram identification, not a pronunciation. Three impressions are not three securely measured goats without a transaction-unit assumption.')
add('ht54','HT54','a.2','KU-MI-NA-QE',left_open=True,right_open=True,display=']KU-MI-NA-QE[',note='Occurrence corroborates the sequence only; both word boundaries are missing and quantity is not preserved in this line.')
(ROOT/'data/critical_records.json').write_text(json.dumps(records,indent=2,ensure_ascii=False))
(ROOT/'data/sources.json').write_text(json.dumps(sources,indent=2,ensure_ascii=False))
print('Wrote',len(records),'critical records and',len(sources),'source entries')
