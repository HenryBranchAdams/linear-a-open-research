"""Create the selected, source-linked dataset for the third research pass."""
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
OLD=HERE/'baseline_evidence.json'
d=json.loads(OLD.read_text())
base='https://raw.githubusercontent.com/mwenge/lineara.xyz/master/'
sources=dict(d['sources'])
for key,edition in [('ZA20','GORILA III, 192–193'),('KH53','GORILA III, 76–77'),('HT96','GORILA I, 156–157'),('ZA4','GORILA III, 148–150'),('ZA15','GORILA III, 182–185')]:
    sources[key]={'url':base+'commentary/'+key+'.html','author':'John G. Younger, mirrored edition/commentary','edition':edition,'access_this_pass':'Text retrieved; no fresh physical or high-resolution collation.'}
sources['EXPLORER']={'url':base+'LinearAInscriptions.js','author':'Linear A Explorer, derived from Douros/GORILA','access_this_pass':'Searched via browser. Full file NOT downloaded or parsed. Selected strings manually copied and separately collated where possible. translatedWords NOT used.'}
sources['HT15_DERIVED']={'url':base+'LinearAInscriptions.js','locus':'HT15, transliteratedWords','access_this_pass':'Derived corpus only; original mirror fetch failed. Internal-sign negative control, not affirmative restoration evidence.'}
sources['SCOPE_NOTE']={'url':'','access_this_pass':'The baseline was inherited from the prior attached research bundle, not newly collated in full. Old access notes refer to that earlier pass.'}
def group(ident,obj,locus,labels,source,*,statuses=None,left=True,right=True,note='',q=None):
    statuses=statuses or ['P']*len(labels)
    return {'id':ident,'object':obj,'locus':locus,'signs':[{'sign':x,'status':s} for x,s in zip(labels,statuses)],'left_complete':left,'right_complete':right,'source':source,'quantity_as_edited':q,'semantic_role':'unassigned','notes':note,'boundary_basis':'grouping in the consulted transcription; not a new autopsy'}
new=[
 group('ZA20:.3:TE-*123','ZA 20','.3',['TE','*123'],'ZA20',q='12',note='Complete group in the consulted edition. Calling it a group does not settle whether *123 is syllabic or logographic.'),
 group('KH53:.1:partial-A-ME-*123','KH 53','.1',['A','ME','*123'],'KH53',statuses=['D','P','P'],left=False,note='Initial A is underlined/doubtful in the edition; left edge lost. A right divider survives. This is not a complete lexical candidate.'),
 group('HT96:a.1-2:A-*123-TE','HT 96','a.1–2',['A','*123','TE'],'HT96',note='The group is followed by a divider. *123 is internal, so it must NOT match a fragment ending at *123.'),
 group('HT15:DU-*123-A','HT 15','a.1–2',['DU','*123','A'],'HT15_DERIVED',q='684',note='Explorer string DU-AROM-A. Neutral alias conversion is source-specific; internal-sign negative control only.')
]
# These are the published reduced lists, not complete diplomatic tablet transcriptions.
rows=[
 ('HT85a',[1,2,3,4,5,6,7],False,'construction'),
 ('HT7',[7,8],False,'construction'),
 ('HT85b',[8,9,10,11,12,13],False,'construction'),
 ('HT122a',[3,4,6,13,14,15,19,1],False,'construction'),
 ('HT9a',[14,15,16,17,18],False,'construction'),
 ('HT49',[18,19],False,'construction'),
 ('HT93',[2,1,2],False,'additional'),
 ('HT122b',[3,7],False,'additional'),
 ('HT13',[8,6,5,4],True,'additional'),
 ('HT10a',[7,3,1,9],True,'additional'),
 ('HT6b',[11,10,2],True,'additional'),
 ('PH(?)31',[12,19],False,'additional'),
 ('HT3',[12,19,12],False,'additional'),
 ('HT9b',[14,15,16,17],False,'additional')]
cycle_rows=[{'tablet':t,'labels':xs,'published_as_retrograde':rev,'phase':phase,'source':'DV2020','representation':'Reduced list from Table 8, with the three starred rows restored to their written order. Repetitions and omitted exceptions are not a full new collation.'} for t,xs,rev,phase in rows]
cycle_names=['DA-RI-DA','PA3-NI / PA3-NI-NA','U-*325-ZA / U-DE-ZA','DA-SI-*118','KU-ZU-NI','TE-KI / TE-KE','DA-RE','TE-TU','ME-ZA','RA-TI-SE / RE-DI-SE','WA-DU-NU-MI','MA-DI','QA-*310-I','PA-DE','*306-TU','*324-DI-RA','TA-I-*123','A-RU','KU-PA3-NU']
accounts=[
 {'label':'QE-SI-ZU-E','ZA4':'4','ZA15':'57','label_preserved_both':True,'source':['ZA4','ZA15']},
 {'label':'Ib-NU-MA-RE','ZA4':'13','ZA15':'6','label_preserved_both':True,'source':['ZA4','ZA15'],'note':'Ib is retained as the edition’s variant designation, not interpreted as a suffix.'},
 {'label':'SI-PI-KI','ZA4':'5','ZA15':'5/2','label_preserved_both':False,'source':['ZA4','ZA15'],'note':'PI doubtful on ZA15. Quantity 2 J uses conditional J=1/2; excluded from strict name-pair test.'},
 {'label':'KA-DI','ZA4':'3','ZA15':'3','label_preserved_both':True,'source':['ZA4','ZA15']}]
za15=[('QE-SI-ZU-E','57','a.2','P'),('I-TI-NI-SA','10','a.3','P'),('MI-ZA-SE','3','a.4','P'),('Ib-NU-MA-RE','6','a.4–5','P'),('SI-PI-KI','5/2','a.5','D'),('JA-SA-MU','5','a.6','D'),('SA-MI-DA-E','4','a.6–7','P'),('SO-KE-MA-SE','5','a.7','P'),('KA-DI','3','b.1','P')]
data={
 'metadata':{'title':'Linear A: competing completions and independent role constraints','date':'2026-09-05','scope':'Targeted expansion and deterministic audits; NOT full-corpus computation, blind validation, or a decipherment.','baseline_occurrences':len(d['lexical_occurrences']),'new_group_records':len(new),'status_legend':{'P':'preserved/read without uncertainty mark in consulted transcription','D':'doubtful reading','R':'restored','G':'gap'},'prior_access_note':'Inherited baseline includes prior-pass source-access claims; only access_this_pass describes this pass.'},
 'sources':sources,
 'lexical_occurrences':d['lexical_occurrences']+new,
 'io16_fragment':next(x for x in d['fragments'] if x['object']=='IO Za 16'),
 'standalone_candidate':group('hypothesis:standalone-*123','IO Za 16','a',['*123'],'IO16',note='Control interpretation; NOT an additional cross-register lexical occurrence.'),
 'alias_audit':[{'source':'EXPLORER','location':'HT9a','display':'TA-I-AROM','neutral':['TA','I','*123']},{'source':'EXPLORER','location':'ZA20','display':'TE-AROM','neutral':['TE','*123']},{'source':'EXPLORER','location':'HT96a','display':'A-AROM-TE','neutral':['A','*123','TE']},{'source':'EXPLORER','location':'HT15','display':'DU-AROM-A','neutral':['DU','*123','A']}],
 'cycle':{'source':'DV2020','names':dict(enumerate(cycle_names,1)),'rows':cycle_rows,'model':'A fixed circle, unknown start, either direction, omissions permitted; at most one traversal for distinct groups.','warning':'Information audit only. Published list selection, variant unification, and exceptions were not independently validated. No combined p value is calculated.','HT9b_sensitivity':{'source':'HT9','selected_groups':[{'label':14,'status':'D','why':'PA and DE underlined'},{'label':15,'status':'D','why':'TU underlined'},{'label':16,'status':'D','why':'*324 underlined'},{'label':17,'status':'D','why':'I underlined'}]}},
 'accounts':{'shared':accounts,'ZA15_entries':[{'label':a,'quantity':q,'locus':l,'label_status':s} for a,q,l,s in za15],'ZA15_closing_totals':['78','17'],'assumptions':['Shared groups denote the same account entities solely for the conditional test.','All quantities are comparable units solely for the conditional test.','J=1/2 for SI-PI-KI quantity; do not erase its half-unit.','No inter-tablet temporal ordering is independently established.','Do not identify physical source/recipient from English editorial glosses.'],'strict_model':'A single closed assessment/settlement relation, with no advances, revisions, overpayments, carryovers, or differences in accounting interval.'},
 'decision_targets':[{'observation':'A preserved immediately preceding divider','effect':'Rejects both longer IO16 completions.'},{'observation':'Exactly one missing sign in this same group, established physically','effect':'Among the two complete multisign candidates, permits TE-*123 but not TA-I-*123; unknown words remain possible.'},{'observation':'Joining fragment preserving TA-I before *123 with no divider','effect':'Supports TA-I-*123; establishes identity more than semantics.'},{'observation':'Independently directed sealed delivery linked to the same written entity and commodity','effect':'Can break source/recipient reversal; does not automatically translate the verb.'}]
}
for key in ['HTWc3015','HTWc3016']:
    data['sources'][key]={'url':base+'commentary/'+key+'.html','author':'John G. Younger, mirrored edition/commentary','access_this_pass':'Text retrieved; seal identifiers and impression counts transcribed, not new seal-image attribution.'}
data['sources']['MUSEUM_ROUNDEL']={'url':'https://ca.heraklionmuseum.gr/ca/pawtucket/index.php/Detail/objects/347','author':'Heraklion Archaeological Museum','access_this_pass':'Indexed official catalogue text retrieved. Direct page timed out. The outgoing-transaction interpretation is the catalogue’s interpretation, not newly proved here.'}
data['roundels']={
 'records':[
  {'id':'HT Wc 3015','written_group':['KA','KU','PA'],'group_status':'P','impressions':3,'seal_id':'CMS II.6 11 / AT125','reverse_groups':['*303'],'source':'HTWc3015','note':'An erased *303+D on side a is separately proposed in the commentary; not included among the visible fields.'},
  {'id':'HT Wc 3016','written_group':['KA','KU','PA'],'group_status':'P','impressions':2,'seal_id':'CMS II.6 21 / AT112','reverse_groups':['*304+PA','*303+D'],'source':'HTWc3016'}],
 'museum_control':{'id':'Museum Π-Ν83','commodity':'bovine','written_quantity':5,'seal_impressions':5,'distinct_seal_designs':1,'source':'MUSEUM_ROUNDEL','name_or_predicate_read':False},
 'model_warning':'A different seal design is not proof of a different human. No seal is independently assigned to a named person here.',
 'hypotheses':[
  {'id':'one_written_group_identifies_one_seal_design','prediction':'Every occurrence of the same group carries one seal design.'},
  {'id':'personal_name_multiple_seals_or_agents','prediction':'Different seals are permitted; personal identity remains unproved.'},
  {'id':'institution_or_account_category','prediction':'Different seals are permitted; lexical meaning remains unproved.'},
  {'id':'transaction_expression','prediction':'Different seals are permitted; action remains unproved.'}]}
(HERE/'evidence.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('records',len(data['lexical_occurrences']))
