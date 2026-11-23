#!/usr/bin/env python3
"""Apply source-reviewed additions without touching the frozen discovery snapshot.

The HT3024 face transcription is corrected in a new working copy. Supra-seal
marks are separately located observations; they are not appended to face text.
"""
from pathlib import Path
import argparse, copy, hashlib, json
from screen_omissions import numeric_info, object_key

def run(source, output):
    output.mkdir(parents=True,exist_ok=True)
    raw=source.read_bytes();corpus=json.loads(raw);working=copy.deepcopy(corpus)
    assert corpus['HTWc3024']['transliteratedWords']==['A-RA-TU-ME','\n','*22F']
    assert corpus['HTWc3024']['words']==['𐘇𐘴𐘹𐘋','\n','𐘓']
    working['HTWc3024']['transliteratedWords']=['A-RA-TU-ME','\n','*21F','6']
    working['HTWc3024']['words']=['𐘇𐘴𐘹𐘋','\n','𐘐','𐄌']
    working['HTWc3024']['source_qualification']={
        'transcription_corrected_in_working_copy':True,
        'source':'Hallager, Godart and Olivier 1989, BCH 113, pp. 431–437',
        'observed_logogram':'AB21f / OVISf','observed_quantity':'6',
        'frozen_index_issue':'*22F miscoded and written numeral 6 omitted; see OM-AUD-001.'}
    working['HT86b']['source_qualification']={
        'all_text_erased':True,
        'source':'GORILA I pp134–135; source_evidence agent inspected photo/facsimile and apparatus; Younger archived HTML',
        'classification':'erased_text',
        'terminal_DI_DE':'Truncated relative to DI-DE-RU on face a; do not infer an intact current numeral opportunity.'}
    working['GOWc3']['source_qualification']={
        'face_numerals':'Two vertical strokes interpreted2; two further horizontal strokes possibly20; relationship unresolved.',
        'raw_comma_groups_are_not_seal_references':True,
        'not_a_single_observed_quantity22':True,
        'rim_countermarks':'Two separate short slashes, probably1 each.',
        'source':'Younger in Watrous et al2015, Hesperia84 pp446–448 Fig33; primary full text inspected through author-uploaded ResearchGate copy'}
    working['PH(?)31b']['source_qualification']={
        'source':'GORILA I pp. 318–319; source team inspected original edition photo, facsimile and normalized transcription',
        'physical_line4':' ]-RU-MA-TI OVISm SUS+SI[ ',
        'index_reading_not_diplomatic':True,
        'qualification':'Frozen complete RI-RU-MA-TI and AU-SI-RE suppress damage/restoration. Retain tokens for discovery only; do not infer the same complete designation or a preserved RE.',
        'numeral_between_sheep_and_next_group':'not written in source edition',
        'separate_commodity_slot_expected':'conditional on segmentation',
        'alternative':'The following compound may modify the sheep sign and have a lost quantity at the broken edge.',
        'quantity_observed':None,'quantity_inferred':None}
    corrections=[{
        'id':'OM-AUD-001','object':'HTWc3024','kind':'editorial_or_database_omission_and_logogram_miscoding',
        'source':'Hallager, Godart and Olivier 1989, BCH113 pp431–437; lead source inspection; corroborating Anastasiadou2026 pp35–42',
        'url':'https://www.persee.fr/doc/bch_0007-4217_1989_num_113_2_4733',
        'before':corpus['HTWc3024'],'after':working['HTWc3024'],
        'quantity_observed':'6','quantity_inferred':None,
        'effect':'Removes HTWc3024 from face-numeral-absent candidates. Adds one numerical index record to discovery screen; restores explicit-six control.',
        'not_changed':'Frozen input and historical outputs; C046 positive-amount tests.'
    },{
        'id':'OM-AUD-002','object':'HTWc3004','kind':'regional_coverage_omission',
        'source':'Perna1994, The Roundels of Haghia Triada, table1 pp102–104; lead source report',
        'url':'https://www.academia.edu/2115721/The_Roundels_of_Haghia_Triada_Kadmos_33_1994',
        'observation':'A713 fraction mark supra sigillum reported; absent from frozen token arrays',
        'region':'over a seal impression on rim','observed_sign':'A713','observed_value':None,
        'effect':'Additional numerical graphic on object, recorded as side-channel evidence; face text unchanged because it is not an ordinary face numeral slot.',
        'qualification':'Mark presence does not establish its arithmetic contribution or the amount of a face entry.'
    },{
        'id':'OM-AUD-003','object':'HT86b','kind':'preservation_metadata_loss',
        'source':'GORILA I pp134–135; source_evidence agent inspection',
        'observation':'Entire extant face text erased; normalized arrays omit erasure brackets. Terminal DI-DE has no number but is not an intact current ledger entry.',
        'before':'No damage or erasure flag in frozen words/transliteratedWords',
        'after':working['HT86b']['source_qualification'],
        'effect':'Preservation overlay excludes terminal DI-DE from intact-omission evidence while retaining the erased observation.',
        'not_changed':'Frozen transcription and quantitative values; no inference that erasure means paid, fulfilled or cancelled obligation.'
    },{
        'id':'OM-AUD-004','object':'GOWc3','kind':'mixed_numeric_token_parser_coverage',
        'source':'Younger in Watrous et al2015, Hesperia84 pp446–448 Fig33',
        'url':'https://www.researchgate.net/publication/281443284_Excavations_at_Gournia_2010-2012',
        'observation':'Frozen comma-separated numeric token 𐄑,𐄈 encodes face numeral groups. Original publication reads logogram2(20), separately from possible1 marks supra sigillum.',
        'before':'Strict all-numeral-character parser excludes a token containing a comma.',
        'after':'Count numerical presence and retain separate numeric groups without adding20+2 or choosing a single amount.',
        'effect':'Adds GOWc3 to numerical-presence coverage and to the primary face-numeral cohort; there is no syllabic designation on this object.'
    },{
        'id':'OM-AUD-005','object':'PH(?)31b','kind':'damage_and_restoration_metadata_loss',
        'source':'GORILA I pp. 318–319; source_evidence agent original edition inspection',
        'before':'Index supplies full RI-RU-MA-TI and AU-SI-RE without the primary edition qualifications.',
        'after':working['PH(?)31b']['source_qualification'],
        'effect':'Prevents an unqualified entity match and preserves the lost-edge/modifier rival. No numeral value is supplied and uncertain token segmentation is not silently rewritten.'
    }]
    controls=[{
        'id':'OM-AUD-C01','object':'HT49a','region':'GORILA physical line7',
        'source':'GORILA I pp92–93; source_evidence agent photo/facsimile/normalized/tabular inspection',
        'source_reading':'KI1','upstream_issue':'Archived Younger table leaves this numerical cell blank',
        'frozen_corpus_contains_written_quantity':True,
        'decision':'No correction to frozen token arrays needed; exclude proposed ancient omission.'
    },{
        'id':'OM-AUD-C02','object':'HT50a','region':'GORILA physical line3',
        'source':'GORILA I pp96–97; source_evidence agent photo/facsimile/normalized/tabular inspection',
        'source_reading':'OLE+E J','upstream_issue':'Archived Younger table leaves this fraction cell blank',
        'frozen_corpus_contains_written_quantity':True,
        'decision':'No correction to frozen token arrays needed; exclude proposed ancient omission.'
    },{
        'id':'OM-AUD-C03','object':'KH11','region':'GORILA physical line6',
        'source':'GORILA III pp38–39; source_evidence agent photo/facsimile/normalized/tabular inspection',
        'source_reading':'*3061','upstream_issue':'Archived Younger table leaves this numerical cell blank',
        'frozen_corpus_contains_written_quantity':True,
        'decision':'No correction to frozen token arrays needed; exclude proposed ancient omission.'
    }]
    # Regression checks distinguish actual explicit source symbols from the
    # misleading blank cells in one accessible modern presentation.
    for key,label,quantity in [('HT49a','KI','1'),('HT50a','OLE+E','¹⁄₂'),('KH11','*306','1')]:
        ts=working[key]['transliteratedWords']; assert any(ts[i]==label and ts[i+1]==quantity for i in range(len(ts)-1))
    roundels=[k for k,r in corpus.items() if r['support']=='Roundel']
    before=[k for k in roundels if any(numeric_info(w) for w in corpus[k]['words'])]
    after=[k for k in roundels if any(numeric_info(w) for w in working[k]['words'])]
    classes={
        'HTWc3001':{'quantity_kind':'written_fraction','region':'supra_sigillum','raw_signs':'J','number_on_face':False,'source':'Perna1994 table1'},
        'HTWc3019':{'quantity_kind':'written_fraction','region':'supra_sigillum','raw_signs':'E','number_on_face':False,'source':'Perna1994 table1'},
        'HTWc3004':{'quantity_kind':'source_reported_fraction','region':'supra_sigillum','raw_signs':'A713','number_on_face':False,'source':'Perna1994 table1','outside_frozen_tokens':True},
        'KEWc2':{'quantity_kind':'written_fractions','region':'unresolved','raw_signs':'D / B B','number_on_face':None,'source':'frozen Unicode layer; physical regional assignment requires edition'},
        'MAWc<5>':{'quantity_kind':'written_integer_with_fractional_logogram','region':'reverse_face','raw_signs':'GRA+E 4','number_on_face':True,'source':'Anastasiadou2026 pp35–42; lead source report','arithmetic_alternatives':['4+E','4 times fractional unit E'],'observed_integer':'4'},
        'PHWc41':{'quantity_kind':'written_integer_and_fraction','region':'face','raw_signs':'VIN1J','number_on_face':True,'source':'Anastasiadou2026 pp35–42; lead source report','chronology':'Protopalatial','observed_integer':'1','observed_fraction_sign':'J'},
        'GOWc1b':{'quantity_kind':'written_integer','region':'face_b','raw_signs':'BOSm5','number_on_face':True,'source':'Anastasiadou2026 pp35–42; lead source report','observed_integer':'5'},
        'HTWc3024':{'quantity_kind':'written_integer_recovered_from_edition','region':'face','raw_signs':'AB21f6','number_on_face':True,'source':'Hallager et al1989; lead source inspection','observed_integer':'6'},
        'ZAWc2':{'quantity_kind':'reading_branch','region':'face','raw_signs':'final2 versus MI','number_on_face':None,'source':'Original disputed reading; Anastasiadou2026 autopsy supports2; internally inconsistent seal-count reports','counted_in_secure_numeric_census':False},
        'HTWc3016':{'quantity_kind':'reading_branch','region':'face','raw_signs':'possible strokes versus damage','number_on_face':None,'source':'Anastasiadou2026 pp35–42; lead source report','counted_in_secure_numeric_census':False},
        'GOWc3':{'quantity_kind':'written_face_numeric_groups_with_unresolved_relation','region':'face_and_separate_rim_marks','raw_signs':'2(20); two possible1 countermarks on rim','number_on_face':True,'source':'Younger in Watrous et al2015 pp446–448','syllabic_designation_presence':False,'quantity_observed_scalar':None},
        'PYRWc4':{'quantity_kind':'possible_supra_sigillum_units','region':'rim_over_each_of_five_impressions','raw_signs':'five short strokes, probably1 each','number_on_face':False,'source':'Rehak and Younger1995 via Younger2015 p447 and Weingarten2017 n6; primary original figure not inspected in analysis team','counted_in_secure_numeric_census':False},
    }
    inventory=[]
    for k in roundels:
        inventory.append({'record':k,'object_id_provisional':object_key(k),'raw_has_numerical_token':k in before,
                          'corrected_index_has_numerical_token':k in after,
                          'source_region_classification':classes.get(k),
                          'entire_object_lacks_numeric_sign':False if k in after or k=='HTWc3004' else 'not_assessed',
                          'eligible_omission_opportunity':'not_assessed'})
    results={'source_sha256':hashlib.sha256(raw).hexdigest(),
             'raw_roundel_index_records':len(roundels),'provisional_roundel_objects':len(set(object_key(k) for k in roundels)),
             'raw_numeric_index_records':before,'raw_numeric_index_record_count':len(before),
             'corrected_numeric_index_records':after,'corrected_numeric_index_record_count':len(after),
             'source_reported_numeric_object_additions':['HTWc3004'],
             'possible_rim_numeral_additions':['PYRWc4'],
             'numeric_records_plus_located_additional_object_marks_count':len(after)+1,
             'interpretation':'Counts are discovery coverage only. Supra-seal fractions, ordinary written face numerals and disputed strokes are separate. Non-numbered records are not automatically omissions.',
             'corrections':corrections,'false_positive_controls':controls,'region_classification':classes}
    for fn,obj in [('working_discovery_snapshot.json',working),('omission_pipeline_corrections.json',results),('roundel_source_aware_inventory.json',inventory)]:
        (output/fn).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in results.items() if k not in ['corrections','false_positive_controls','region_classification']},ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--corpus',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.corpus,a.output)
