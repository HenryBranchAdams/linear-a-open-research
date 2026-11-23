#!/usr/bin/env python3
"""Build the manually source-audited omission-opportunity ledger.

No blank is numerically imputed. A row is an analytical opportunity or an
explicit exclusion/control, not an independent physical object. The source
inspection judgments are human/model readings of published plates and apparatus,
not autopsy. Run this file after screen_younger_tables.py.
"""
from pathlib import Path
import csv
import hashlib
import itertools
import json
from collections import Counter

ROOT = Path(__file__).resolve().parent
GORILA = {
    "I": ROOT / "sources/GORILA-Vol1.pdf",
    "III": ROOT / "sources/GORILA-Vol3.pdf",
}
URLS = {v: f"https://lineara.xyz/papers/GORILA-Vol{ {'I':1,'III':3}[v] }.pdf" for v in GORILA}

objects = {}
def obj(id, vol, pages, images, site, context, hand=None, notes=""):
    objects[id] = dict(physical_object=id, edition=f"Godart and Olivier, GORILA {vol}",
                       printed_pages=pages, source_url=URLS[vol], source_file=GORILA[vol].relative_to(ROOT).as_posix(),
                       inspected_plate_files=images, inspection_status="published photograph, facsimile and edition inspected; no autopsy",
                       site=site, archaeological_context=context, hand=hand,
                       contextual_attribution="Younger/canonical metadata unless stated in apparatus", notes=notes)

obj("HT49", "I", [92,93], ["gorila_HT49_50-128.png","gorila_HT49_50-129.png"], "Hagia Triada", "Villa, magazine 59", notes="Only face a source-inspected for this dossier. Face b excluded from current opportunity count.")
obj("HT50", "I", [96,97], ["gorila_HT49_50-132.png","gorila_HT49_50-133.png"], "Hagia Triada", "Villa, magazine 59")
obj("HT86", "I", [134,135], ["gorila_I_170.png","gorila_I_171.png"], "Hagia Triada", "Casa del Lebete, room 7", "6 HT", "The original edition marks the entire current b text as erased and says it lies over an earlier palimpsest. Layout carryover/cohort work already investigated in Campaigns033–034.")
obj("HT89", "I", [140,141], ["gorila_I_176.png","gorila_I_177.png","HT89_total_edition_crop.png","HT89_total_facsimile_crop.png"], "Hagia Triada", "Casa del Lebete, room 7", "2 HT", "The tens8 in total87 is dotted in the edition; units7 unqualified and drawn as4+3 complete units in facsimile. Photo region survives but halftone does not independently resolve every stroke. Exact87 and units-only sensitivities kept separate.")
obj("HT102", "I", [168,169], ["gorila_I_204.png","gorila_I_205.png"], "Hagia Triada", "Casa del Lebete, room 7", "5 HT", "The first33 andKURO1060 are followed by damaged space. Do not treat1060 as exhaustive exact total without a reading assumption.")
obj("HT118", "I", [200,201], ["gorila_HT118-236.png","gorila_HT118-237.png"], "Hagia Triada", "Casa del Lebete; context as canonical", notes="All lines are over erased writing. Main quantity4 may instead be5 or4 with an erased1; final KI15[ is incomplete. Earlier project deficit interpretation was already downgraded.")
obj("KH5", "III", [24,25], ["gorila_III_049.png","gorila_III_050.png"], "Khania", "Katre archive, LMIB", "2 KH")
obj("KH7", "III", [28,29], ["gorila_III_053.png","gorila_III_054.png"], "Khania", "Katre archive, LMIB", "2 KH", "Only a source-inspected here; right/left damage carried in row judgments.")
obj("KH10", "III", [36,37], ["gorila_III_061.png","gorila_III_062.png"], "Khania", "LMIB context", "5 KH")
obj("KH11", "III", [38,39], ["gorila_III_063.png","gorila_III_064.png"], "Khania", "LMIB context", "2 KH")
obj("ZA15", "III", [182,183,184,185], ["gorila_III_207.png","gorila_III_208.png","gorila_III_209.png","gorila_III_210.png"], "Zakros", "Palace archive, LMIB", notes="GorilaIII183 already proposes reading the J-like mark after2 as an account separator; the balanced78/17 partition is therefore not a new discovery.")
obj("PH31", "I", [318,319], ["gorila_I_354.png","gorila_I_355.png"], "Phaistos? / possibly Hagia Triada", "Unknown; attribution disputed", notes="Following Fontán-Tejeiro’s2010 animal-sign corrections, Younger discusses the exceptional unnumberedOVISm and himself suggests the alternative phonetic modifier SI+AU[-RE]. Whole object badly broken. Canonical damaged designation warning is prior LA-026-001/027-001.")
obj("PH6", "I", [292,293], ["gorila_I_328.png","gorila_I_329.png"], "Phaistos", "VanoXXVIII, MMII", notes="Four physical lines; no numeral anywhere. Separate lexical formula/list function is an undefeated explanation; no comparable quantified construction establishes numeral slots.")
obj("KHWc2113", "III", [146], ["gorila_III_171.png"], "Khania", "LMIB context", notes="GORILA plate supplies face photograph/drawing only, not the stamped edge. Source inspection cannot adjudicate stamp order or an added impression. Younger3[4] is impression-count metadata, not a written numeral.")

rows=[]
def row(id, object, face_line, element, designation, commodity, written_value, classification,
        expected_reason, preservation, layout, eligibility, alternatives="", assumptions="", inference=None, next_test="", relation=""):
    rows.append(dict(opportunity_id=id, physical_object=object, face_line_region=face_line,
                     expected_element=element, designation=designation, observed_commodity=commodity,
                     observed_value=written_value, inferred_value=inference, assumptions=assumptions,
                     omission_classification=classification, independent_expectation=expected_reason,
                     preservation_and_traces=preservation, layout_and_space=layout,
                     eligibility=eligibility, competing_explanations=alternatives,
                     next_discriminating_observation=next_test, linked_record_or_construction=relation,
                     source_locator=f"GORILA {objects[object]['edition'].split()[-1]} pp."+','.join(map(str,objects[object]['printed_pages'])),
                     inspected_plate_files=objects[object]['inspected_plate_files'],
                     edition_reading_alternatives="See object apparatus and row alternatives",
                     inspection_status=objects[object]['inspection_status']))

# Apparent blank fields that are actually written quantities in the original edition.
row("S001","HT49","a.7","numeral after KI",None,"KI","1","modern_editorial_omission_corrected_to_written",
    "A commodity/classifier followed by quantities in surrounding account rows", "Numeral1 visible in facsimile and original tabular transcription", "At right of physical line7 before ruling", "written_control",
    "Archived Younger quantity field is empty; canonical snapshot already has1", next_test="No further omission hypothesis for this occurrence")
row("S002","HT49","a.8","numeral after KI",None,"KI","1[","damage_after_written_quantity",
    "Same KI sign below ruling", "1 preserved; following space damaged", "Different ruled block", "partial_written_control", "Unknown continuation beyond1")
row("S003","HT50","a.3","quantity after OLE+E",None,"OLE+E","J","modern_editorial_omission_corrected_to_written",
    "Mixed-commodity entries require quantities", "J visible in facsimile, normalized and tabular readings", "Immediate fraction sign follows commodity", "written_control",
    "Archived Younger field empty; canonical correctly retainsJ", next_test="No ancient omission here")
row("S004","HT50","a.2 to a.3","quantity after OLE+MI",None,"OLE+MI",None,"layout_continuation_or_damage_unresolved",
    "Mixed-commodity template", "OLE+MI at preceding line end; ]J begins next physical line", "Possible line-wrapped amount; left margin broken", "excluded_damage_or_layout",
    "J continues OLE+MI / J belongs to another lost entry", next_test="Enough preceding margin or independent edition to establish attachment")
row("S005","KH11",".3","numeral after *306",None,"*306","4","written_quantity",
    "Same commodity in .6", "Intact sign and number", "Continuous mixed-commodity sequence", "written_control")
row("S006","KH11",".6","numeral after *306",None,"*306","1","modern_editorial_omission_corrected_to_written",
    "Same commodity has written4 at .3", "Clear1 in photograph/facsimile and edition", "One between *306 andSI", "written_control",
    "Archived Younger blank is editorial; no ancient omission", next_test="No missing-quantity hypothesis for this occurrence")

# HT118: four primary entries; the absent element is the entire KI group.
for id,ln,name,primary,ki in [("S007",".1–2","MA-DI","15","10"),("S008",".2–3","QA-QA-RU","6","4"),("S009",".3–4","A-RI-SU","4 (alternative5)","1")]:
    row(id,"HT118",ln,"secondary KI plus quantity",name,"KI",ki,"written_secondary_group",
        "Three of four consecutive label/primary-quantity entries carry a KI group", "Current writing over earlier erasure; KI quantity readable", "Continuous writing, no ancient two-column grid", "written_control",
        assumptions=f"Primary quantity observed as{primary}; secondary role not translated")
row("S010","HT118",".4 after RI-RU-MA10","entire secondary KI plus quantity","RI-RU-MA",None,None,"absent_secondary_group_scope_unresolved",
    "Three preceding primary entries haveKI quantities; matching fourth group is a hypothesis", "RI-RU-MA10 readable over earlier erased surface", "10 ends physical line4 near rightedge; next line startsKURO; no reserved empty KI column", "conditional_opportunity",
    "Nonapplicable KI scope / implicit0 / unfinished supplementary accounting / earlier editing", "q=T−15 only if summary includes exactly these4 secondary opportunities and no other amounts", {"conditional_on_T15":0,"general":"q=T−15; finalT incomplete"},
    "Secure exact KI summary and independent proof fourth primary entry belongs to its scope")
row("S011","HT118",".5","KI summary quantity","KU-RO","KI","15[","damaged_summary",
    "Summary marker andKI followKURO30", "Break after visible15", "Bottom/right margin damaged", "partial_written_control",
    "T=15 or larger; fraction/units beyond break unresolved", "Primary total30 vs main35/36 is separate scope inconsistency")

# Erased/unfinished copied text must not become a clean missing number.
for id,ln,name,value in [("S012","b.1–2","KU-NI-SU","20"),("S013","b.2","SA-RU","20")]:
    row(id,"HT86",ln,"numeral",name,"GRA+K+L2" if name=="KU-NI-SU" else None,value,"erased_written_control",
        "Same names/order/quantities on facea", "Entire faceb current text in[[erasure]] over earlier palimpsest", "Upper part of faceb; remainder largely blank/erased traces", "excluded_erasure",
        relation="Same physical tablet a.1–3; not independent object or event")
row("S014","HT86","b.3","designation completion and numeral","DI-DE",None,None,"erased_and_apparently_unfinished_entry",
    "Facea sequence hasDI-DE-RU20 after sameKU-NI-SU20 andSA-RU20", "All b writing erased; earlier faint traces extend lower", "Current text stops afterDI-DE; ample lower space but erased surface", "excluded_erasure_unfinished",
    "Abandoned/cancelled copy / different labelDI-DE / meaningful completed status cannot be ruled out linguistically", "20 can be predicted only under exact-copy model; it is not observed onb", next_test="Fresh physical sequence evidence establishing completedDI-DE rather than unfinishedDI-DE-RU", relation="Same-object written control faceaDI-DE-RU20")

# Commodity carryover controls, split at the observed rule.
for id,ln,name,c,q,block in [("S015","a.1–2","KU-NI-SU","GRA+K+L2","20","upper"),("S016","a.2","SA-RU",None,"20","upper"),("S017","a.3","DI-DE-RU",None,"20","upper"),("S018","a.3","QA-RA2-WA",None,"10","upper"),("S019","a.4","DA-ME","GRA+B","20","lower"),("S020","a.5","MI-NU-TE",None,"20","lower")]:
    row(id,"HT86",ln,"commodity/classifier",name,c,q,"written_commodity" if c else "layout_inheritance_candidate",
        f"First quantity in {block} ruled block explicitly identifies grain; further entries have positive numerals", "Relevant amounts and adjacency retained; MI-NU-TE sign includes correction noted in apparatus", f"{block} block; visible rule separates upper3+1 entries from lower2", "written_control" if c else "conditional_layout_ellipsis_control",
        "Same resource carried forward / omitted narrower qualifier / a distinct category not marked", "Commodity identity depends on same-block continuity; no event/direction inferred", {"commodity_if_carryover":"GRA+K+L2" if block=="upper" else "GRA+B"} if not c else None,
        "Parallel explicit resource assignment for an otherwise matching label entry", "Prior Campaign034 block-scope comparison; retained as validated control")

# HT89: quantities with absent classifier still belong to the exhaustive87 sum.
for id,ln,name,c,q in [("S021",".1","A-SA-RA2","*307 / *305","23"),("S022",".2",None,"JU+*317-QE","22"),("S023",".2","MA-I-MI",None,"24"),("S024",".3",None,"VIR+*313a","13"),("S025",".3","TA-RA",None,"5")]:
    row(id,"HT89",ln,"commodity/classifier",name,c,q,"written_classifier" if c else "layout_inheritance_candidate",
        "Three explicitly classified amounts alternate with two label+amount entries beforeKURO", "Quantities readable; no blank quantity; total affected by nearby break", "Continuous upper account, followed byKURO87 at .4", "written_control" if c else "conditional_layout_ellipsis_control",
        "Nearest prior classifier carries forward / different unmarked class; both fit inclusion", "All5 numbers in one exhaustive positive-sum account andKURO=87", {"included_in_total_if_exhaustive87":True,"exact_classifier":"not independently fixed"},
        "Independent repeated record explicitly classifyingMA-I-MI/TA-RA in this construction")
row("S026","HT89",".4","total","KU-RO",None,"87 (tens8 dotted; units7 unqualified)","written_total_with_reading_caution",
    "Five immediately preceding amounts sum87", "Facsimile gives4upper+3lower unitstrokes; fracture affects lower tensstroke and runs just below units; photo halftone limits independent stroke reading", "Before lower commodity section; rightmargin retained after units", "written_total_control",
    "Alternative tens reading weakens all-five inclusion but not units-only rejection of universal exclusion of unclassified entries")

# HT102: do not turn absent classifier into zero or unqualified GRA+PA.
for id,ln,name,c,q in [("S027",".1–2","SA-RA2","GRA","976"),("S028",".2","PA3-NI","GRA+PA","33["),("S029",".3","]VIR","GRA+PA","33"),("S030",".3","DI-RI-NA",None,"10"),("S031",".3–4","MA-ZU",None,"3"),("S032",".4","WI",None,"10"),("S033",".4","I-KA",None,"5")]:
    row(id,"HT102",ln,"commodity/classifier",name,c,q,"written_commodity" if c else "layout_inheritance_candidate",
        "Earlier entries explicitly identifyGRA/GRA+PA; subsequent amounts positive", "Object fractured; individual label/number adjacency retained where unbracketed", "Continuous list withGRA+PA preceding unmarked entries", "written_control" if c else "conditional_layout_ellipsis_control",
        "GRA+PA carryover / broaderGRA domain / unmarked subtype", "No assumption that1060[ is exact or enclosing; noSA-RA2 semantic update", {"exact_commodity":None} if not c else None,
        "Independent matched explicit classifier or secure account-boundary evidence")
row("S034","HT102",".5","total","KU-RO",None,"1060[","damaged_summary",
    "KURO follows list", "Break after numeral group; original edition records[", "Lower surface fracture", "partial_written_control",
    "Visible total may be incomplete; positive entries sum1070 before any missingfraction", next_test="Image evidence resolving damaged total rather than deleting one10 to balance")

# Khania internal unnumbered strings: lack of an expected slot is the main obstacle.
for id,ob,ln,label,control in [("S035","KH5",".1–2","A-DA-KI-SI-KA • A-RA-U-DA •","WI-SA-SA-NE *303+E2 VINb+WI2"),("S036","KH5",".3","WI-NA-DU • *301-NA •","KU-PA-ZU *303+[ ]3[A"),("S037","KH7","a.3","I-JA-PA-ME • TA-TA •","QA-TI-KI VIR+*313b4"),("S038","KH7","a.4","SE-*305 •","KU-[•]-KO-E VIR+*313b18/28/38"),("S039","KH10",".3","I-PA-SA-JA • QA-*118","A-KI-PI-E-TE GRA90")]:
    row(id,ob,ln,"hypothesized numeral after label",label,None,None,"no_expected_slot_established",
        "Unnumbered strings occur among quantity-bearing records, but their role is not matched to the latter", "Letters largely read; adjacent damaged areas retained in edition", "Continuous text; separators and label grouping; no reserved blank numeral column", "excluded_unproven_construction",
        "Heading/descriptor of following entry / compound phrase / numeral omitted", next_test="Independent parallel showing this exact string occupies a quantified entry role rather than heading", relation=control)
row("S040","KH5",".2","numeral","WI-SA-SA-NE","*303+E","2","written_quantity","Nearby unnumbered headings contrast only at construction level","Readable numeral","Multiple commodities follow one designation","written_control")
row("S041","KH7","a.4","numeral","QA-TI-KI","VIR+*313b","4","written_quantity","Explicit designation/classifier/quantity construction","KI written in smaller module, possibly insertion; quantity4 present","Immediately after preceding unnumbered string","written_control")
row("S042","KH10",".3–4","numeral","A-KI-PI-E-TE","GRA","90","written_quantity","Explicit designation/classifier/quantity construction","Readable90; object upper edge missing","Word continues between physical lines3 and4","written_control")

# ZA15: internal bareVIN is a scope/heading problem, not established zero.
row("S043","ZA15","a.1","hypothesized numeral","*47-KU-NA","SA VIN",None,"no_expected_slot_established",
    "VIN followed by quantity elsewhere, but this occurrence is in opening heading", "Heading retained; possible punctuation beforeVIN disputed in apparatus", "End of first physical line", "excluded_header",
    "Header naming resource / distinct quantified entry", next_test="Matching opening formula with demonstrable entry quantity")
row("S044","ZA15","a.3 after I-TI-NI-SA10","hypothesized numeral",None,"ME VIN",None,"scope_or_heading_unresolved",
    "Bare VIN occurs between quantified labels; same role as numberedVIN not independently shown", "ME/VIN readable; no numeral present before next label", "End of physical line3; line4 beginsMI-ZA-SE; no allocated numeral column", "conditional_opportunity",
    "Internal resource qualifier/heading / postpositive qualification of preceding10 / separate zero-valued entry / grouped amount", "78/17 balance requiresJ-like markafter2 to be separator, not1/2, and chosen account partition", next_test="Independent parallel assigningME VIN a quantified entry role")
for k,(ln,label,q) in enumerate([("a.2","QE-SI-ZU-E","57"),("a.3","I-TI-NI-SA","10"),("a.4","MI-ZA-SE","3"),("a.4–5","I-NU-MA-RE","6"),("a.5","SI-PI-KI","2 plusJ-like mark"),("a.6","JA-SA-MU","5"),("a.6–7","SA-MI-DA-E","4"),("a.7","SO-KE-MA-SE","5"),("b.1","KA-DI","3")],45):
    row(f"S{k:03d}","ZA15",ln,"numeral",label,"VIN" if ln=="b.1" else None,q,"written_quantity",
        "Successive label/quantity account", "Visible amounts; surface damaged in middle but reading alternatives retained", "Continuous writing across faces; rule afterb.1", "written_control",
        "J-like markafter2 may be fraction or separator" if ln=="a.5" else "", assumptions="Transcriptions of labels differ slightly among editions; no identity/event inference")
row("S054","ZA15","b.2","total","KU-RO","VIN","78","written_total","Totals section after rule","Readable numeral","Next lineVIN+RA17","written_total_control")
row("S055","ZA15","b.3","total/subtotal",None,"VIN+RA","17","written_total","Totals section after rule","Readable numeral","Remaining lowerfacevacant","written_total_control")

# PH(?)31 livestock contrast: surviving absence depends on segmentation.
row("S056","PH31","a.2","numeral afterOVISm","MA-DI","OVISm","1","written_quantity","Same commodity as candidateb.4","Reading retained","After label","written_control")
row("S057","PH31","a.4","OVISm summary","KU-RO","OVISm","5","written_quantity","Explicit commodity summary","Reading retained","FollowingCAPm+KU1","written_total_control")
row("S058","PH31","b.3","numeral afterOVISm","TE-RI","OVISm",None,"physical_damage",
    "Same quantity-bearing commodity construction","Rightedge lost immediately afterOVISm","Followingb.4 begins damaged traces and1 of uncertain attachment","excluded_damage",
    "A numeral continued into next line or lost at rightedge", next_test="Enough restored surface to join1 without conjecture")
row("S059","PH31","b.4","numeral betweenOVISm and following compound","]-RU-MA-TI (Younger RI-RU-MA-TI)","OVISm",None,"genuine_unwritten_interval_but_segmentation_unresolved",
    "OVISm has explicit quantities at a.2/a.4/b.5; separate amount expected only if following sign is a newcommodity",
    "Interval afterOVISm and before next compound retained; designation initialdamage and rightedge after compound lost",
    "OVISm immediately precedesSUS+SI[ inGorila; no large reserved blank", "conditional_opportunity",
    "SUS+SI is separate pigcommodity with implicit/sharedquantity / followingSI+AU[-RE] modifiesOVISm and quantity lies at lostedge / implicit1 / implicit0",
    "No restoration ofRE or numeral1; no crossface exhaustive animal total assumed", next_test="Independent reading of following compound and matched complete construction withOVISm +modifier +writtenamount")
row("S060","PH31","b.5","numeral afterOVISm","A-MI-DA-O","OVISm","1[","damage_after_written_quantity","Same commodity as candidate","1 preserved; following rightedge lost","Bottom row","partial_written_control")
row("S061","PH31","a.3","numeral after disputed compound","KU-PA3-NU","SUS+SI+RE / SI+AU+RE","1","written_quantity",
    "Parallel following compound with explicit1 on same physical object", "Reading of compound not uniquely linguistic/commodity", "After label, not after explicitOVISm", "written_control",
    "Pigcommodity / phonetic livestock qualifier sharing priorresource", next_test="Independent complete occurrence fixing role of compound")

# Different documentary function: entire word-only tablet.
for k,(ln,label) in enumerate([(".1","I-NA-WA • A-RI"),(".2","I-ZU-RI-NI-TA"),(".3","A-RI"),(".4","I-DA-PA3-I-SA-RI")],62):
    row(f"S{k:03d}","PH6",ln,"hypothesized numeral",label,None,None,"no_expected_slot_established",
        "No numbered parallel in same construction; listed solely to prevent numerical-schema imputation", "Tablet largely complete; no written numerals", "Physical lines host words/formula;line3 short with free space", "excluded_document_function",
        "Lexical/formula text / nonquantitative register / unspecified omitted quantity", next_test="Independent quantified parallel in same formula construction")
row("S066","KHWc2113","inscribed face","face numeral",None,"*301+*311",None,"carrier_candidate_preservation_unresolved",
    "Roundel count mechanism may substitute sealimpressions; face numerals require withinclass controls", "Partial width[2.50]cm; face glyph present; no edgeviews inplate", "One compound sign on face", "excluded_from_tablet_numeral_denominator",
    "Quantity encoded by stamps / label only / lostface numeral", "Do not confuse3[4]impression metadata with writtennumber or stagedaddition", next_test="Hallager1996II146 and edgephotographs showing stampcounts/overlap/possible addition")

# Numerical rival constraints are intentionally conditional rather than estimates.
values=[23,22,24,13,5]
subsets=[]
units_subsets=[]
for bits in itertools.product((0,1), repeat=len(values)):
    total=sum(q*b for q,b in zip(values,bits))
    if total==87:subsets.append({"included":bits,"total":total})
    if total%10==7:units_subsets.append({"included":bits,"total":total,"unclassified_included":[name for i,name in [(2,"MA-I-MI24"),(4,"TA-RA5")] if bits[i]]})
results={
    "HT89": {"observed_quantities":values,"assumed_total":87,"all_subset_assignments_tested":32,
              "solutions":subsets,"excluding_MAIMI24_total":63,"excluding_TARA5_total":82,
              "excluding_both_unmarked_total":58,
              "scope_assumptions":["all5 primary entries exhaust relevant account","each counted once","no unobserved amount","KURO87 reading accepted"],
              "result":"At87 all5 positive entries are required. Commodity/classifier absence is compatible with inclusion, not exclusion, under these assumptions.",
              "units_only_sensitivity":{"assumption":"Total has finalunits7 and is a subset sum of shown5 integer amounts, each at mostonce, with no unobserved additions/subtractions","solutions":units_subsets,"all_solutions_include_at_least_one_unclassified":all(x['unclassified_included'] for x in units_subsets),"result":"Even rejectingtens8, every eligible subset ending7 includesMA-I-MI24 orTA-RA5. Universal exclusion of both unclassified entries is impossible in this boundedmodel."},
              "sensitivity":"All-five inclusion depends on87; at-least-one unclassified inclusion depends only onunits7 and boundedsubsetscope. Extra/unobserved amounts, nonadditive operations, repeatedcounting or rejectionof7 defeat the respective result. Exact classifier and operation remain unresolved."},
    "HT118":{"KI_written_sum":15,"conditional_missing_group_q":"T−15","q_at_exact_T15":0,
             "primary_readings":{"main4":35,"main5":36,"written_KURO":30},
             "source_obstacle":"T=15[ incomplete; missing element iswholeKIgroup; same summary scope not independent"},
    "ZA15":{"first_group_integer_sum":78,"first_group_if_J_half":78.5,"second_group_sum":17,
            "written_totals":[78,17],"source_history":"GorilaIII183 already proposesJ-like markas separation; no new decipherment",
            "obstacle":"Balance depends onreading and partition; doesnot proveMEVIN numeral slot"},
    "HT102":{"minimum_named_entry_sum":1070,"visible_total":"1060[",
             "obstacle":"Uncertain total andfirst33[ prevent automatic balancing; removing a10 is a model choice, not observation"},
}

if __name__=="__main__":
    manifest=[]
    for path in sorted(set(GORILA.values()) | {ROOT/"younger_ht.html", ROOT/"younger_misc.html"}):
        manifest.append({"path":path.relative_to(ROOT).as_posix(),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size})
    payload={"version":"source-team2026-11-13", "unit":"opportunity/control/exclusion within a construction; object dependence explicit", "objects":objects,"opportunities":rows,
             "coverage":{"physical_objects_with_published_sources_inspected":len(objects),"ledger_rows":len(rows),"classifications":dict(Counter(r['omission_classification'] for r in rows)),"eligibility":dict(Counter(r['eligibility'] for r in rows))},
             "source_manifest":manifest,
             "limitations":["Source inspection is of published images and facsimiles, not original objects","Canonical corpus screen denominator is maintained by pipeline agent","No estimate of population omission frequency is warranted","Published prior observations are separately credited in SOURCE_INSPECTION.md"]}
    (ROOT/"omission_source_ledger.json").write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    with (ROOT/"omission_source_ledger.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        for r in rows:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in r.items()})
    (ROOT/"source_constraint_results.json").write_text(json.dumps(results,indent=2,ensure_ascii=False)+"\n")
    (ROOT/"source_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(json.dumps(payload['coverage'],indent=2))
