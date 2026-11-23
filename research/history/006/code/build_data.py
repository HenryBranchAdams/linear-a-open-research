"""Curated transcription-level observations; not a scrape or new epigraphic edition."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
BASE='https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/'
sources=[]
def source(sid,title,url,access='Full text inspected through research tools; no new physical-object reading',kind='scholarly transcription / commentary',locator=''):
    sources.append(dict(id=sid,title=title,url=url,kind=kind,access=access,locator=locator,consulted='2026-09-06'))
source('S01','Salgarella and Castellan, SigLA: ZA 10a','https://sigla.phis.me/document/ZA%2010a/',kind='researcher-maintained sign database',locator='29-sign view and sequence view')
for sid,name in [('S02','ZA10'),('S03','HTWc3014'),('S06','HT6'),('S07','HT62[+]73'),('S08','PKZa4'),('S09','IOZa16'),('S10','IOZa12'),('S11','IOZa2'),('S12','IOZa6'),('S13','PKZa11'),('S14','IOZa5'),('S15','KH7'),('S16','HTWc3024'),('S17','ZA7'),('S18','HT29'),('S19','KH20'),('S20','ZA20'),('S24','HT54')]:
    source(sid,'John G. Younger, '+name+' transcription and commentary (digital mirror)',BASE+name+'.html')
source('S04','Gregory Nagy (1963), Greek-like Elements in Linear A, GRBS 4, 181–211','https://grbs.library.duke.edu/index.php/grbs/article/download/11991/4031',access='PDF text obtained through Exa; PDF rendering/download attempts failed. No plate inspection.',kind='primary research article',locator='p. 187, item 1: Cr IV 5a; ku-mi-na on one side, qe-L67 countermark on the other')
source('S05','Gregory Nagy (2019, corrected 2020), Minoan and Mycenaean fig trees','https://classical-inquiries.chs.harvard.edu/minoan-and-mycenaean-fig-trees-some-retrospective-and-prospective-comments/',kind='author retrospective on earlier research',locator='§§1–3; older corpus identifiers not automatically equated with modern ones')
source('S21','Rose Thomas, Some reflections on morphology in the language of the Linear A libation formula (author-posted manuscript)','https://www.finnishsyntax.co.uk/wp-content/uploads/sites/3/2022/01/Reflections_on_Morphology_in_the_Language_of_the_Linear_A_Libation_Formula.pdf',access='Full parsed PDF inspected. web screenshot calls failed invalid-ref resolution; download also failed. File carries placeholder page/DOI header.',kind='primary research manuscript',locator='Explicit assumptions in abstract; nominal/verbal alternatives in body. Bibliographic indexing identifies Kadmos 59 (2020), 1–23, DOI 10.1515/kadmos-2020-0001; final publisher version not inspected.')
source('S22','Salgarella and Castellan, SigLA methodological description','https://www.inscribercproject.com/SigLA/paper.html',kind='primary project methodology',locator='Epigraphic uncertainty, sign function and limitations of existing transcriptions')
source('S23','Jean Raison (1959), Aux approches du linéaire A','https://www.persee.fr/doc/bude_0004-5527_1959_num_1_3_3865',kind='historical scholarly survey',locator='p.323: ku-mi-na-qe with tentative et du cumin interpretation and old HT53 designation; identifier mapping not verified')
obs=[]
def add(oid,doc,part,form,src,*,left='closed_as_edited',right='closed_as_edited',doubt=(),restore=(),seg=False,q=None,qkind=None,note='',quantity_uncertain=False):
    obs.append(dict(id=oid,document=doc,portion=part,signs=form.split('-'),display=form,left_boundary=left,right_boundary=right,doubtful_positions=list(doubt),restored_positions=list(restore),segmentation_disputed=seg,quantity=q,quantity_kind=qkind,quantity_uncertain=quantity_uncertain,source_ids=src,notes=note,independent_action=None,independent_participant_role=None))
add('za10_tanate','ZA10','a.1','TA-NA-TE',['S01','S02'],q='2',qkind='written numeral')
add('za10_akumina','ZA10','a.1–2','A-KU-MI-NA',['S01','S02'],q='1',qkind='written numeral')
add('za10_atanate','ZA10','a.2','A-TA-NA-TE',['S01','S02'],q='1',qkind='written numeral')
add('za10_amidau','ZA10','a.3','A-MI-DA-U',['S01','S02'],q='1',qkind='written numeral')
add('za10_adukumina','ZA10','a.3–4','A-DU-KU-MI-NA',['S01','S02'],q='1',qkind='written numeral')
add('za10_daipita','ZA10','a.4–5','DA-I-PI-TA',['S01','S02'],q='1',qkind='written numeral')
add('za10_durezase_a','ZA10','a.5','DU-RE-ZA-SE',['S01','S02'],q='2',qkind='written numeral',quantity_uncertain=True)
add('za10_durezase_b','ZA10','b.1–2','DU-RE-ZA-SE',['S02'],q='5',qkind='written numeral',note='Followed by VINb.')
add('wc3014','HTWc3014','a–b','KU-MI-NA-QE',['S03'],seg=True,q='3',qkind='seal impressions, NOT written numeral',note='Modern joined reading across faces; CAP after divider on b. Comparison with older split interpretation requires a verified identifier concordance. Suffix analysis is not an observation.')
add('ht54','HT54','a.2','KU-MI-NA-QE',['S24'],left='broken',right='broken',note='Both boundaries open: ]KU-MI-NA-QE[. Not a second complete word.')
add('ht6_kapa','HT6','a.1','KA-PA',['S06'],note='Heading followed by divider; no immediately assigned quantity.')
add('ht6_kapaqe','HT6','a.4–5','KA-PA-QE',['S06'],q='5 J E',qkind='written numeral and fraction signs',note='Entry later on same face. Preceded by O-RA2-DI-NE 2; followed by DA-QE-RA heading. No meaning for QE inferred.')
add('ht73_saroqe','HT73','small fragment .3','SA-RO-QE',['S07'],right='broken',note='One occurrence duplicated in several digital commentary files: HT62, HT73, HT62[+]73. No secure terminal QE.')
add('pk4_asasara','PKZa4','sole surviving group','A-SA-SA-RA',['S08'],right='broken',note='A-SA-SA-RA[ is not an independently established suffixless word.')
add('io16_face_a','IOZa16','a, final group','JA-SA-SA-RA',['S09'],right='continues_next_face',note='The text continues with -ME on b; actual continuation, not a restoration.')
add('io16_joined','IOZa16','a–b, joined group','JA-SA-SA-RA-ME',['S09'],note='ME preserved on b and followed by divider.')
add('io12_face_b','IOZa12','b, beginning','SA-RA-ME',['S10'],left='continues_previous_face',doubt=(0,2),note='Continuation of JA-SA- on a; SA and ME underlined as doubtful. Not independent SA-RA-ME.')
add('io12_joined','IOZa12','a–b, joined group','JA-SA-SA-RA-ME',['S10'],doubt=(2,4),note='Joined word crosses faces; no signs inserted.')
add('io2_visible_prefix','IOZa2','line1, before gap','JA-SA-SA-RA',['S11'],right='broken',note='Editor supplies ME in subsequent gap; supplied continuation cannot prove a bare shorter word.')
add('io6_jasasara','IOZa6','third group','JA-SA-SA-RA-ME',['S12'])
add('pk11_asasarame','PKZa11','b–c','A-SA-SA-RA-ME',['S13'],doubt=(0,),note='Initial A doubtful; crosses b/c. No assumption of an additional independent word on c.')
add('io5_ijapa','IOZa5','after divider','I-JA-PA',['S14'],right='broken',note='I-JA-PA[; the shorter member does not establish absence of ME.')
add('kh7_ijapame','KH7','a.3','I-JA-PA-ME',['S15'],note='Heading I-JA-PA-ME • TA-TA •. Religious interpretation in commentary remains a hypothesis.')
add('za7_aratu','ZA7','a.1–2','A-RA-TU',['S17'],q='4',qkind='written numeral')
add('wc3024_aratume','HTWc3024','a','A-RA-TU-ME',['S16'],doubt=(3,),q='6',qkind='seal impressions',note='Final ME is doubtful. OVISf on b, seal CMS II.6 21 [AT112].')
add('ht29_rumata','HT29','.1','RU-MA-TA',['S18'],q='2[',qkind='written numeral, damaged',quantity_uncertain=True,note='Word unqualified in edition; uncertainty pertains to quantity.')
add('za20_rumatase','ZA20','.3','RU-MA-TA-SE',['S20'],q='3',qkind='written numeral')
add('kh20_dureza','KH20','.4','DU-RE-ZA',['S19'],left='broken',doubt=(0,),q='J',qkind='fraction sign',note=']DU?-RE-ZA •; alternative initial SE is explicitly possible. *303+E follows; FIC E also in line.')
add('za20_durezase_prefix','ZA20','.1–2','DU-RE-ZA-SE',['S20'],left='broken',right='broken',doubt=(1,),note=']DU-RE?-ZA-SE-[ and ]MI[. Not a complete additional form.')
# Variant readings are recorded as separate hypotheses, never double-counted attestations.
variants=[dict(id='old_nagy_roundel',source='S04',source_identifier='Cr IV 5a',reading_a=['KU','MI','NA'],reading_b=['QE','L67'],reading_b_function='countermark in Nagy interpretation',modern_identifier_hypothesis='HTWc3014',identifier_equivalence_verified=False,note='Do not turn old and modern versions into two independent objects. Do not treat the older segmentation as physical proof of a word boundary.'),dict(id='modern_wc3014',source='S03',source_identifier='HTWc3014',joined_reading=['KU','MI','NA','QE'],following_logogram='CAP',join_is_new_analysis=False)]
issues=[dict(label='A-SA-SA-RA',observations=['pk4_asasara'],reason='right fracture; no demonstrated complete shorter form in audited citations'),dict(label='JA-SA-SA-RA',observations=['io16_face_a','io2_visible_prefix'],reason='face continuation or right fracture, not demonstrated absence of ME'),dict(label='SA-RA-ME',observations=['io12_face_b'],reason='continuation from previous face; additionally doubtful signs')]
(ROOT/'data/sources.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2))
(ROOT/'data/observations.json').write_text(json.dumps(obs,ensure_ascii=False,indent=2))
(ROOT/'data/reading_variants.json').write_text(json.dumps(variants,ensure_ascii=False,indent=2))
(ROOT/'data/grid_boundary_audit.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2))
print(f'{len(obs)} observations in {len(set(o["document"] for o in obs))} documents; {len(sources)} sources')
