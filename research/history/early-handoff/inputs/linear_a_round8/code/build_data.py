"""Curated observations, not automatically inferred translations.

Sources were read during iteration 8. Source documents are linked, not reproduced.
The Linear B name is reported by Davis & Valerio, not a new autopsy of KN Dc 1618.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
SOURCES=[
 {'id':'HT7','author':'John G. Younger, transcription and commentary after GORILA I','title':'HT 7, GORILA I 14–15','url':'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT7.html','access':'Complete HTML transcription read; human heading and TA-NA-TI entry checked.','kind':'scholarly_transcription_mirror'},
 {'id':'HT10','author':'John G. Younger, transcription and commentary after GORILA I','title':'HT 10, GORILA I 20–21','url':'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT10.html','access':'Complete HTML transcription read.','kind':'scholarly_transcription_mirror'},
 {'id':'HT98','author':'John G. Younger, transcription and commentary after GORILA I','title':'HT 98, GORILA I 160–161','url':'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/HT98.html','access':'HTML transcription read, including fractional entries.','kind':'scholarly_transcription_mirror'},
 {'id':'ZA10','author':'John G. Younger, transcription and commentary after GORILA III','title':'ZA 10, GORILA III 168–171','url':'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA10.html','access':'Complete HTML transcription read; two complete TE forms rechecked.','kind':'scholarly_transcription_mirror'},
 {'id':'ZA9','author':'John G. Younger, transcription and commentary after GORILA III','title':'ZA 9, GORILA III 166–167','url':'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/commentary/ZA9.html','access':'Complete HTML transcription read; tentative TE retained as a proposal, not a certain reading.','kind':'scholarly_transcription_mirror'},
 {'id':'ZA9_DRAWING','author':'Louis Godart and Jean-Pierre Olivier; GORILA drawing mirrored by Linear A Explorer','title':'ZA 9 facsimile','url':'https://raw.githubusercontent.com/mwenge/lineara.xyz/master/images/ZA9-Facsimile.jpg','access':'Drawing displayed and visually inspected in the web tool. No new fourth-sign reading obtained. Original photograph/full plate not successfully inspected. Image not redistributed.','kind':'published_facsimile'},
 {'id':'ZA9_ITEM','author':'Linear A Explorer / mwenge','title':'ZA9 item page, reading-spec and source links','url':'https://github.com/mwenge/lineara.xyz/blob/master/items/ZA9.html','access':'Lines 60–120 retrieved with GitHub; image provenance and differing machine encoding noted. Not used to settle the unread sign.','kind':'derived_machine_transcription'},
 {'id':'DAVIS_VALERIO2020','author':'Brent Davis and Miguel Valério','title':'Names and designations of people in Linear A: A contextual study of tablets HT 85 and 117','publication':'NEOTEROS, Aegaeum 44 (2020), 23–32; relevant discussion pp. 27 and 29','doi':'10.2307/j.ctv1q26kwq.9','url':'https://www.researchgate.net/publication/352343395_Names_and_designations_of_people_in_Linear_A_A_contextual_study_of_tablets_HT_85_and_117','access':'Author-uploaded full manuscript read as HTML. The ta-na-ti/ta-na-to comparison and scribal-variation discussion checked.','kind':'primary_research_author_manuscript'},
 {'id':'DAVIS_METADATA','author':'University of Melbourne, School of Historical and Philosophical Studies','title':'2020 publications: Davis and Valério chapter','url':'https://arts.unimelb.edu.au/school-of-historical-and-philosophical-studies/our-research/publications/classics-and-archaeology','access':'Institutional bibliographic record checked.','kind':'institutional_metadata'},
 {'id':'KARNAVA2016','author':'Artemis Karnava','title':'On sacred vocabulary and religious dedications: the Minoan ‘libation formula’','publication':'METAPHYSIS, Aegaeum 39 (2016), 345–355; relevant p.351 and notes 61–63','url':'https://www.researchgate.net/publication/316285128_On_sacred_vocabulary_and_religious_dedications_the_Minoan_%27libation_formula%27','access':'Author manuscript text read, including p.351 and notes61–63. Illustrated plate not inspected. Original Boulotis2008 publication not obtained.','kind':'primary_research_author_manuscript'},
 {'id':'LIBER_V52','author':'LiBER, Consiglio Nazionale delle Ricerche','title':'KN V52+52bis+8285','url':'https://liber.cnr.it/tablet/view/658','access':'Institutional transcription read. No inference that a-ta-na is demonstrably a place name.','kind':'institutional_primary_corpus'},
 {'id':'SIGLA_HT7','author':'Ester Salgarella and Simon Castellan','title':'SigLA: HT 7a','url':'https://sigla.phis.me/document/HT%207a/index-word.html','access':'Document metadata accessed. Sequence content not fully exposed in this retrieval; not counted as a second verification of all signs.','kind':'primary_corpus_metadata'},
]
def obs(id,doc,form,site,source,**kwargs):
 d=dict(id=id,document=doc,script='Linear A',form=form,site=site,source_id=source,
        complete_as_edited=True,quantity=None,adjacent_or_heading_sign=None,
        actor_role=None,action=None,notes='')
 d.update(kwargs);return d
OBS=[
 obs('za10_tanate','ZA10 a.1','TA-NA-TE','ZA','ZA10',quantity='2'),
 obs('za10_atanate','ZA10 a.2','A-TA-NA-TE','ZA','ZA10',quantity='1'),
 obs('ht7_tanati','HT7 a.4','TA-NA-TI','HT','HT7',quantity='1',adjacent_or_heading_sign='VIR in heading, not beside this name',notes='Personnel-related context does not prove the word is itself a personal name, nor a giver/recipient.'),
 obs('ht10_tanati','HT10 b.4','TA-NA-TI','HT','HT10',quantity='9 E',notes='E retained as a fraction-sign label; no commodity or measure silently supplied.'),
 obs('ht98_tanati','HT98 a.2','TA-NA-TI','HT','HT98',quantity='J E',notes='Fraction-sign labels preserved. Header broken; not a direct headcount.'),
 obs('za9_unknown','ZA9 .4–5','A-TA-NA-?','ZA','ZA9',complete_as_edited=False,quantity='2?',adjacent_or_heading_sign='OVIS+SI',notes='One unresolved sign; tentative editorial TE is not confirmation of TI. Complete-word status deliberately withheld.',editorial_candidate='TE',independently_resolved_final_sign=None,visual_source_id='ZA9_DRAWING'),
 obs('jar_atana46','Akrotiri pithos, Karnava2016 p.351','A-TA-NA-*46','Thera findspot; reported Cretan manufacture','KARNAVA2016',notes='Reported pre-firing text on imported vessel. Exact modern inscription ID not independently confirmed; *46 kept unpronounced. Not a reading from an examined plate.'),
 obs('lb_tanato','KN Dc1618+7171+7174','TA-NA-TO','KN','DAVIS_VALERIO2020',script='Linear B',complete_as_edited=None,notes='Reported as a male personal name by the authors on p.29. The full primary edition of this tablet was not obtained. No ancient individual is equated across scripts.',reported_classification='male personal name'),
 obs('lb_atanapotnia','KN V52 .1','A-TA-NA-PO-TI-NI-JA','KN','LIBER_V52',script='Linear B',quantity='1',notes='Compound is directly transcribed. The independent semantic category of its A-TA-NA component is not thereby determined.'),
 obs('control_teki','HT Scribe9 spelling inventory','TE-KI','HT','DAVIS_VALERIO2020',complete_as_edited=None,notes='Published table7 reports both TE-KI and TE-KE for Scribe9. This is a literature-level control, not a new token-level audit.'),
 obs('control_teke','HT Scribe9 spelling inventory','TE-KE','HT','DAVIS_VALERIO2020',complete_as_edited=None,notes='Authors interpret the pair as scribal variation; that interpretation is retained as a proposal.'),
]
CLAIMS=[
 {'id':'C1','claim':'TA-NA-TI occurs under a human logogram on HT7.','status':'Observed in the consulted edition','inference_limit':'The heading scope gives a personnel context, not a grammatical subject or transfer direction.','sources':'HT7','novelty':'Published observation rechecked'},
 {'id':'C2','claim':'TA-NA-TI has a published comparison with Linear B personal name ta-na-to.','status':'Published comparison; not a demonstrated identity','inference_limit':'Final-vowel correspondence and transfer of name classification remain assumptions.','sources':'DAVIS_VALERIO2020','novelty':'Existing scholarship brought into this iteration'},
 {'id':'C3','claim':'Under a final-vowel-tolerant matching rule, both TA-NA-TE and TA-NA-TI match ta-na-to.','status':'Exact result under an explicitly selected rule','inference_limit':'Not an estimate of historical likelihood, sound laws, or lexical identity.','sources':'ZA10;HT7;DAVIS_VALERIO2020','novelty':'Analysis performed here; publication priority not claimed'},
 {'id':'C4','claim':'The published ZA9 facsimile provides a confirmed TI reading.','status':'Not established','inference_limit':'A displayed drawing is not a successful new reading; TE remains only a tentative editorial candidate.','sources':'ZA9;ZA9_DRAWING','novelty':'Access improvement, not epigraphic discovery'},
 {'id':'C5','claim':'A-TA-NA-*46 independently translates *46 as FROM.','status':'Not established','inference_limit':'Physical import history does not identify the function or referent of the written label.','sources':'KARNAVA2016','novelty':'Published hypothesis reassessed'},
 {'id':'C6','claim':'The available TE/TI occurrences distinguish a grammatical ending from a site-sensitive spelling rule.','status':'No separation in this selected sample','inference_limit':'The endings are completely confounded with site; no p-value is computed from repeated tokens.','sources':'ZA10;HT7;HT10;HT98','novelty':'Recomputed inherited constraint'},
 {'id':'C7','claim':'A complete 2x2 spelling pattern would by itself identify giver/recipient case.','status':'False inference','inference_limit':'A pattern of names, compounds, or spelling variants can generate the same forms. Independent referents and semantic contexts are still required.','sources':'','novelty':'Logical limitation, not a discovery about the ancient language'},
 {'id':'C8','claim':'One Linear A sentence with independently supported action and participant roles has been established.','status':'No','inference_limit':'No investigated action or source/recipient role has independently been identified.','sources':'','novelty':'Current project verdict'},
]
def main():
 for name,obj in [('sources.json',SOURCES),('observations.json',OBS),('claim_ledger.json',CLAIMS)]:
  (ROOT/'data'/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
