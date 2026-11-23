"""Manually curated, source-linked excerpts. Not a download of the complete corpus."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parent
BASE = 'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/'

def seq(text):
    """P=preserved reading; D=doubtful reading; R=restoration; G=gap.
    ?SIGN marks D, [SIGN] marks R, ... marks G. These are editorial labels,
    not probabilities, and are not fresh autopsy of the original object.
    """
    result=[]
    for token in text.split('-'):
        if token == '...': status='G'; token=None
        elif token.startswith('?'): status='D'; token=token[1:]
        elif token.startswith('[') and token.endswith(']'): status='R'; token=token[1:-1]
        else: status='P'
        result.append({'sign': token, 'status': status})
    return result

def record(doc, fields, **notes):
    return {'id':doc, 'source':BASE+doc.replace(' ','')+'.html',
            'sequences':{k:seq(v) for k,v in fields.items()}, **notes}

ritual=[
 record('KO Za 1', {
  'opening':'A-TA-I-*301-WA-JA','variable':'TU-RU-SA',
  'middle_1':'?DU-PU3-?RE','middle_2':'I-DA-A',
  'una':'U-NA-KA-NA-SI','ipina':'I-PI-NA-MA','siru':'SI-RU-TE'},
  genre='stone ritual object', sasara_absent_in_preserved_formula=True,
  notes='PU3 is the transcription used in this mirror. DU and RE are doubtful. No SASARA word in this preserved formula.'),
 record('SY Za 1', {'opening':'?A-TA-I-*301-WA-JA','variable':'I-DA-MI','following':'JA-...'},
  genre='stone ritual object', notes='Fragmentary beyond the variable word; absence of later words is not evidence of omission.'),
 record('SY Za 2', {'opening':'A-TA-I-*301-WA-JA','variable':'JA-SU-MA-TU',
  'una':'U-NA-KA-NA-SI','extra':'A-JA'}, genre='stone ritual object',
  following_logograms={'variable':'OLIV_or_RE','una':'OLE'},
  sasara_absent_in_preserved_formula=True,
  notes='OLIV versus syllabic RE is uncertain. OLE follows UNA sequence on face b. Surfaces have different orientations; this is not a continuous prose sentence.'),
 record('SY Za 3', {'opening':'A-TA-I-*301-WA-[JA]',
  'other':'...-?SE-KA-NA-SI','next':'?TE-...','siru':'SI-RU-TE'},
  genre='stone ritual object', notes='SE and isolated TE are especially doubtful; not used as UNA family forms.'),
 record('IO Za 2', {'opening':'A-TA-I-*301-WA-JA','variable':'JA-DI-KI-TU',
  'sasara':'JA-SA-SA-RA-[ME]','una':'[U]-[NA]-[KA]-[NA]-SI',
  'ipina':'I-PI-NA-MA','siru':'SI-RU-TE','closing':'TA-NA-RA-TE-U-TI-NU',
  'last':'I-...'}, genre='stone ritual object',
  notes='Most of UNA sequence and final ME of SASARA are supplied in the gap; not independent complete attestations. Word divider before IPINAMA is uncertain.'),
 record('PK Za 11', {'opening':'?A-TA-I-*301-WA-E','sasara':'?A-SA-SA-RA-ME',
  'una':'U-NA-RU-KA-NA-TI','ipina':'I-PI-?NA-?MI-?NA',
  'siru':'SI-RU-...','closing':'I-NA-JA-PA-QA'}, genre='stone ritual object',
  notes='Middle fragments omitted here, not absent on object. Final SIRU sign disputed (TE/DU); not silently restored. First SASARA sign doubtful.'),
 record('PK Za 12', {'opening':'?A-TA-I-*301-WA-JA','sasara':'...-RA-ME-...',
  'una':'U-NA-RU-KA-[NA]-JA-SI'}, genre='stone ritual object',
  notes='RU and terminal JA-SI survive; NA in the one-sign lacuna is only a proposed restoration. Other middle and final fragments not transcribed here.'),
 record('TL Za 1', {'opening':'A-TA-I-*301-WA-JA','variable':'O-SU-QA-RE',
  'sasara':'JA-SA-SA-RA-?ME','una':'U-NA-KA-?NA-[SI]',
  'ipina':'[I]-[PI]-NA-MA','siru':'SI-?RU-[TE]'}, genre='stone ritual object',
  notes='Final SI, initial I-PI, and final TE supplied across breaks; not a fully preserved standard tail.'),
 record('IO Za 16', {'before':'...-*123','sasara':'JA-SA-SA-RA-ME',
  'una':'U-NA-RU-KA-...'}, genre='stone ritual object',
  notes='No terminal NA-SI counted; those signs are a suggested completion, not preserved. SASARA JA and UNA RU survive.'),
 record('PK Za 8', {'sasara':'JA-SA-...','una':'U-NA-KA-NA-?SI',
  'ipina':'I-?PI-...'}, genre='stone ritual object',
  notes='Earlier heavily disputed fragments not transcribed. UNA terminal SI treated as doubtful; no confident opening reconstructed.'),
 record('PK Za 15', {'variable':'JA-DI-KI-TE-TE-?DU-PU2-RE'},
  genre='stone ritual object', notes='Single surviving formula-associated word; not a complete sentence.'),
 record('PS Za 2', {'opening':'TA-NA-I-*301-TI','sasara':'JA-SA-SA-RA-ME'},
  genre='stone ritual object', notes='Intervening fragment not transcribed. Root and opening are not obtained by completion.'),
 record('IO Za 6', {'opening':'TA-NA-I-*301-U-TI-NU',
  'variable':'I-NA-TA-I-?ZU-DI-SI-KA','sasara':'JA-SA-SA-RA-ME'},
  genre='stone ritual object', notes='Possible internal word boundary in middle sequence; retained as in primary reading rather than imposed.'),
 record('IO Za 15', {'ipina':'I-PI-NA-MA','siru':'SI-?RU-[TE]'},
  genre='stone ritual object', notes='Fragmentary; does not independently preserve complete SIRUTE.'),
 record('AP Za 2', {'una_fragment':'...-NA-SI','ipina':'I-PI-NA-MA',
  'other':'...-PI-MI-NA-TE'}, genre='stone vessel',
  notes='Fragment order/reassembly disputed. Only local sequences retained; not used to infer whole-formula order.'),
 record('ZA Zb 3', {'opening_related':'A-?TA-I-*301-DE-KA',
  'following_1':'A-RE-PI-RE-NA','following_2':'TI-TI-KU'},
  genre='wine storage jar', logogram_quantity={'sign':'VINa','quantity':32},
  notes='TA doubtful. Related I-*301 form appears in a storage-jar text; not automatically a cultic declaration. No specific liter conversion assumed.')
]

def arithmetic(id, doc, amounts, total, marker='KU-RO', caveat='', quality='preserved'):
    return {'id':id, 'document':doc, 'source':BASE+doc+'.html',
            'amounts':[str(a) for a in amounts], 'written_total':str(total),
            'marker':marker, 'quality':quality, 'caveat':caveat}

sums=[
 arithmetic('HT85a_personnel','HT85',[12,12,6,24,5,3,4],66,
            caveat='Entity readings partly doubtful, but amounts retained as published. Not a random corpus sample.'),
 arithmetic('HT88_KIRO_section','HT88',[1]*6,6,
            caveat='Only the six one-unit entries after KIRO; not the personnel/fig quantities above the blank line.'),
 arithmetic('HT94b_KIRO_section','HT94',[1]*5,5, quality='doubtful total',
            caveat='Total 5 is underlined/doubtful in the source. Later entries belong to another section.'),
 arithmetic('HT117a_first_list','HT117',[1]*10,10,
            caveat='First list only, before dividing line. Later lists are not included.'),
 arithmetic('HT94a_mixed_personnel_categories','HT94',[62,20,7,18,4],110,
            caveat='Source explicitly notes non-reconciliation; no numeral is silently changed.'),
 arithmetic('HT13_literal_damaged_reading','HT13',['11/2',56,'55/2',18,19,5],'261/2',quality='damaged first amount',
            caveat='RE-ZA number damaged; 5 + J is taken literally, J=1/2. This is a conditional residual, not proof of a scribal error.'),
 arithmetic('HT122_include_postsubtotal_entry','HT122',[31,1,65],97,'PO-TO-KU-RO',quality='doubtful final digit',
            caveat='Final 7 of 97 is doubtful. KU-DA 1 follows first subtotal. B-side itemization incomplete; this checks published higher-level figures only.'),
 arithmetic('HT122_omit_postsubtotal_entry','HT122',[31,65],97,'PO-TO-KU-RO',quality='deliberately incomplete scope',
            caveat='Negative control: omits the surviving KU-DA 1 entry. Not a different ancient account.')
]

paired=[
 {'id':'HT28', 'source':BASE+'HT28.html',
  'headings':{'a':['A-SI-JA-KA'],'b':['A-SI-JA-KA','U-MI-NA-SI']},
  'category':'SA-RA2',
  'values':{'a':{'OLE+DI':'1','FIC':'2','VINa':'3'},
            'b':{'GRA':'20','OLE+DI':'5','FIC':'2','VINa':'4'}},
  'uncertainty':{'b.VINa':'Both logogram and numeral 4 doubtful'},
  'caveat':'Selected SARa2 bundles only, not complete sides. Interpretation of a/b as fulfilled/outstanding is a hypothesis, not a directly translated label. Missing GRA on a is not automatically numeric zero.'},
 {'id':'HT95','source':BASE+'HT95.html',
  'headings':{'a':['DA-DU-MA-TA'],'b':['A-DU']},
  'commodity':'GRA on a; inherited type on b is assumed for comparison',
  'values':{'a':{'DA-ME':'10','MI-NU-TE':'10','SA-RU':'20','KU-NI-SU':'10','DI-DE-RU':'10','QE-RA2-U':'7'},
            'b':{'DA-ME':'10','MI-NU-TE':'10','SA-RU':'10','KU-NI-SU':'10','DI-DE-RU':'10','QE-RA2-U':'10'}},
  'uncertainty':{'a.MI-NU-TE':'NU doubtful','a.KU-NI-SU':'SU doubtful'},
  'caveat':'Same six labels on both sides, order differs. a-minus-b is not interpreted as paid/owed without independent evidence.'}
]
context=[
 {'id':'HT30','source':BASE+'HT30.html',
  'observed_headings':['SA-RA2','KI-RO'], 'absent_term':'A-DU',
  'commodity_overlap':['*303','FIC','VINa','BOSm','OLE+TA'],
  'notes':'First *303 quantity/gap complex; no complete matched original assessment. *303 not called copper. This document alone cannot test A-DU = SA-RA2 + KI-RO.'},
 {'id':'HT88','source':BASE+'HT88.html',
  'groups':[{'heading':'A-DU','type':'VIR+KA','amount':20},
            {'heading':'RE-ZA','type':'personnel?','amount':6},
            {'heading':'KI-KI-NA','type':'FIC','amount':7}],
  'notes':'People and a fig commodity have incompatible units absent a conversion. Duhoux previously proposed double writing FIC + KI-KI-NA; literal fig versus variety/attribute remains uncertain.'}
]
metadata={
 'title':'Linear A: targeted recheck, not a decipherment',
 'date':'2026-09-04','curation':'Manual entry of selected published readings and excerpts viewed in this conversation.',
 'primary_epigraphic_basis':'John G. Younger, Linear A Texts, mirrored by LinearA Explorer; most entries cite Godart and Olivier, GORILA.',
 'not_done':['No complete corpus download or corpus-wide parsing','No fresh physical or photographic autopsy of all signs',
             'No blind held-out evaluation','No language-family likelihood computation','No English translation validated'],
 'selection_bias':'Cases selected for diagnostic value. Counts apply only to this sample; no population frequencies or p-values follow.',
 'transliteration':'Linear B-derived sign labels are working labels, not confirmed Minoan pronunciation.',
 'status_legend':{'P':'preserved in consulted reading','D':'doubtful reading','R':'restored, not surviving','G':'unfilled gap'},
 'additional_primary_sources':[
  {'author':'Rose Thomas','title':'Some reflections on morphology in the language of the Linear A libation formula','doi':'10.1515/kadmos-2020-0001','access':'Publisher abstract only'},
  {'author':'Orazio Monti','title':'Some observations on the language of Linear A','doi':'10.1515/kadmos-2022-0005','access':'Publisher abstract only'},
  {'author':'Ester Salgarella and Simon Castellan','title':'SigLA','url':'https://sigla.phis.me/about.html','access':'About, browse, and selected metadata pages; not a complete SigLA export'},
  {'author':'Ester Salgarella','title':'Writing in Bronze Age Crete','doi':'10.1017/9781009520041','access':'Publisher summary, not complete text'}
 ]}
data={'metadata':metadata,'ritual_excerpts':ritual,'arithmetic_cases':sums,'paired_accounts':paired,'context_checks':context}
(ROOT/'evidence.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Wrote {len(ritual)} ritual/vessel records, {len(sums)} arithmetic cases, 2 paired accounts, 2 context checks.')
