#!/usr/bin/env python3
"""Build the source-reviewed roundel opportunity ledger; no source fetches.

This is a curated evidence table, not an automatic corpus-wide classification.
Each record is an opportunity for one specified element on one physical object.
Numerals, stamp counts, and model-derived amounts are deliberately separate.
"""
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
ROWS = []


def add(oid, element, region, classification, observed, reason, **kw):
    row = dict(
        opportunity_id=f"C047-R{len(ROWS)+1:03d}", object_id=oid,
        document_type="roundel", site=oid[:2], region=region,
        expected_element=element, expectedness="conditional_comparison",
        expectation_basis=reason, omission_classification=classification,
        observed_values=observed, inferred_values=None,
        assumptions=[], preservation="See source observations; no autopsy performed.",
        available_space="No ruled or reserved numerical column.",
        traces="No unrecorded trace asserted.",
        surrounding_text=None, hand=None, archaeological_context=None,
        layout="Face and rim are separate information channels.",
        related_objects=[], relationship_evidence=None,
        event_identity="No independently linked administrative event or sequence across objects.",
        source_ids=["C047-S05"], source_locator=None,
        inspection_status="Published catalogue text read; source photographs/facsimiles inspected where specified.",
        image_paths=[], rivals=[], next_discriminating_observation=None,
        eligible_for_status_test=False,
        reason_not_eligible="The comparative slot is not independently established as obligatory or status-bearing.",
    )
    row.update(kw)
    ROWS.append(row)


pair1 = ["HTWc3001", "HTWc3002"]
for oid, mark in [(pair1[0], "J/A707"), (pair1[1], None)]:
    add(oid, "fractional qualification of a rim impression", "rim",
        "written_control" if mark else "intact_unwritten_optional_modifier",
        dict(fraction_sign=mark, seal_impressions=3, seal_type="Levi31", face_numeral=None),
        "The other member of the PA-SE-JA pair has the same face group, assigned hand107, seal type and three impressions.",
        surrounding_text="PA-SE-JA (source AB28 reading differs from later phonetic SE convention)",
        hand="GORILA107; Perna agrees", preservation=("3001 almost complete: part of impression3 lost at left; J is on impression1; three stamps remain countable." if mark else "3002 completely preserved in Perna; three clearly recognizable stamps; unmarked comparison is intact."),
        available_space="Perna notes free rim space on3001; fraction nevertheless cut over one seal impression.",
        traces="3001 fraction is superimposed on a stamp;3002 has no corresponding fraction in the catalogue.",
        related_objects=pair1, relationship_evidence="Same written group, assigned hand, seal and stamp count; not proof of one event.",
        source_locator="Perna1994 pp103–104,109,112–115,pl2; GORILAII p72",
        image_paths=["GORILA_II-132.png"],
        rivals=["One stamped unit replaced by fractionJ", "FractionJ added to three stamped units", "Fraction qualifies a different measure or component"],
        next_discriminating_observation="An independently linked explicit total or unequivocal account specifying whether a marked stamp contributesJ or1+J.")

for oid, mark, n in [("HTWc3004", "A713", 5), ("HTWc3005", None, 2)]:
    add(oid, "fractional qualification of a rim impression", "rim",
        "written_control" if mark else "intact_unwritten_optional_modifier",
        dict(fraction_sign=mark, seal_impressions=n, seal_type="Levi31", face_numeral=None),
        "Matching TA-NI-KA / SE inscriptions;3004 has a fraction over a stamp and3005 does not.",
        surrounding_text="TA-NI-KA / SE", hand="GORILA108 attribution disputed by Perna; do not control for common hand.",
        preservation="Both substantially preserved;3004 has five stamps,3005 two.",
        related_objects=["HTWc3004", "HTWc3005"], relationship_evidence="Same two face groups and seal; stamp count differs.",
        source_locator="Perna1994 pp103–104,109–110,117–120,pl3; GORILAII p73",
        image_paths=["GORILA_II-133.png"],
        rivals=["Fractional amount modifier", "Unit convention varies", "Additional account component"],
        next_discriminating_observation="Independent numerical statement for A713 in the same resource/unit construction.")

for oid, reverse, n in [("HTWc3007", None, 4), ("HTWc3008", "RU-JA-TA-DI", 3)]:
    add(oid, "additional reverse designation", "reverse",
        "written_control" if reverse else "intact_unwritten_optional_designation",
        dict(reverse_designation=reverse, seal_impressions=n, face_numeral=None, seal_type="Levi31"),
        "Matched WA-DI-NI obverse and assigned hand109; one reverse has an additional group.",
        surrounding_text="WA-DI-NI", hand="GORILA109; Perna comparison",
        preservation="3007 almost complete with uninscribed reverse;3008 complete, stamps slightly damaged but count three.",
        related_objects=["HTWc3007", "HTWc3008"], relationship_evidence="Same obverse, assigned hand and seal; count and object size differ.",
        source_locator="Perna1994 pp121–123; GORILAII p74",
        image_paths=["GORILA_II-134.png"],
        rivals=["Optional participant or destination", "Resource subtype", "Administrative stage", "Information known without writing"],
        next_discriminating_observation="Further complete WA-DI-NI objects with independently identified reverse referent or linked transaction.")

for oid, reverse in [("HTWc3011", None), ("HTWc3012", "RE-RO")]:
    add(oid, "additional reverse designation", "reverse",
        "written_control" if reverse else "intact_unwritten_optional_designation",
        dict(reverse_designation=reverse, seal_impressions=2, possible_covered_impressions=1 if reverse else None, face_numeral=None, seal_type="Levi31"),
        "Same ZU-DI-RA, assigned hand110, seal and two remaining impressions.",
        surrounding_text="ZU-DI-RA", hand="GORILA110; Perna agrees",
        preservation="3011 reverse blank apart from a small crack;3012 clay patch possibly covers third stamp. The latter is qualified in catalogue wording.",
        related_objects=["HTWc3011", "HTWc3012"], relationship_evidence="Matched inscription/hand/seal/current count; original count and correction differ or remain uncertain.",
        source_locator="Perna1994 pp126–127,pl12; GORILAII p75",
        image_paths=["GORILA_II-135.png"],
        rivals=["Optional second referent", "Correction annotation", "Different documentary scope"],
        next_discriminating_observation="Physical superposition ordering RE-RO relative to the clay addition, plus an independent occurrence identifying its function.")

for oid, resource, n in [("HTWc3015", "A303", 3), ("HTWc3016", "A630 composite", 2)]:
    add(oid, "numeral associated with a face resource sign", "reverse face",
        "unresolved_possible_numeral" if oid.endswith("3016") else "no_independently_required_numeral_slot",
        dict(face_numeral=None, disputed_strokes="2 / stylus test / damage" if oid.endswith("3016") else None, seal_impressions=n, resource_sign=resource),
        "Both have KA-KU-PA on obverse, but reverse resource expression and seal differ; a number after each is not obligatory.",
        surrounding_text="KA-KU-PA", preservation="Both complete in catalogue.",
        related_objects=["HTWc3015", "HTWc3016"], relationship_evidence="Shared obverse only; no common resource or event established.",
        source_locator="Perna1994 pp130–134; GORILAII pp76–77; Anastasiadou2026 p37",
        image_paths=["GORILA_II-136.png", "GORILA_II-137.png"],
        rivals=["No numerical slot in this construction", "Quantity represented by stamp count", "3016 strokes numeral2", "3016 strokes nonnumerical"],
        next_discriminating_observation="Microscopic/3D comparison of3016 strokes with deliberate numerals and stylus damage, without using stamp count to decide reading.")

add("HTWc3019", "fractional qualification of a rim impression", "rim",
    "written_control", dict(fraction_sign="E/A704", seal_impressions=3, face_numeral=None, seal_type="Levi132"),
    "Independent fraction-on-stamp witness, not a face-numeral control.",
    surrounding_text="WA/AB54 on face; reverse blank", preservation="Complete.",
    traces="E incised deeply over stamp3, damaging its image.",
    source_locator="Perna1994 pp136–137,pl4; GORILAII p78",
    image_paths=["GORILA_II-138.png"],
    rivals=["Replacement:2+E", "Addition:3+E", "Other unit qualification"],
    next_discriminating_observation="Independent aggregate or explicit quantity tied to the same event and unit.")

add("HTWc3024", "face quantity following OVISf", "recto line2",
    "modern_index_omission_corrected_to_written", dict(face_integer=6, commodity="OVISf/AB21f", seal_impressions=6, covered_impressions=1),
    "Commodity+numeral actually survives; six strokes are visible in the edition drawing and photograph. Frozen index dropped6 and misidentified animal sign.",
    expectedness="written_element", surrounding_text="A-RA-TU-ME / OVISf6", hand="Unidentified",
    preservation="Fully preserved object; minor surface damage affects glyph details, not the six-stroke reading.",
    archaeological_context="Surface find1987 at Haghia Triada; not a sealed context proving an event link.",
    source_ids=["C047-S06", "C047-S08"], source_locator="Hallager,Godart,Olivier1989 pp431–437 figs1–6; Perna1994 p141; Anastasiadou2026 figs1.2,1.4",
    image_paths=["sources/bch_0007-4217_1989_num_113_2_T1_0432_0000_1.png", "sources/bch_0007-4217_1989_num_113_2_T1_0432_0000_3.png"],
    rivals=["Written quantity duplicates current stamp count", "Six written to clarify a corrected stamp count"],
    next_discriminating_observation="Material sequence relating incised numeral6 to the patch; independent account connecting the object to a transaction.")

add("HTWc3024", "seal impression intentionally removed from visible count", "rim",
    "covered_impression_not_unwritten_numeral", dict(original_stamp_count=7, visible_stamp_count=6, face_integer=6),
    "Published autopsy describes added clay and smoothing over one impression; this is removal rather than original omission.",
    expectedness="material_correction", surrounding_text="A-RA-TU-ME / OVISf6",
    preservation="Patch and smoothing striations reported by original investigators; reviewed photograph is low contrast.",
    traces="Smoothing striations continue from added clay to original surface; fingerprint holding evidence reported in1989 n25.",
    source_ids=["C047-S06"], source_locator="Hallager,Godart,Olivier1989 pp434,436–437 fig6,n25",
    image_paths=["sources/bch_0007-4217_1989_num_113_2_T1_0433_0000_4.png"],
    rivals=["Correction of an erroneous seventh stamp", "Change to the represented count after an administrative change"],
    next_discriminating_observation="Independent prior state showing seven real units or a linked account; no earlier written7 is known.")

add("GOWc1", "face numeral following BOSm", "verso",
    "written_control", dict(face_integer=5, commodity="BOSm", seal_impressions=5),
    "Explicit five adjacent to bovine sign, independently reported five rim impressions.",
    expectedness="written_element", surrounding_text="A-SA-SU-MA-I-SE / BOSm5",
    source_ids=["C047-S04", "C047-S07", "C047-S08"], source_locator="GORILAII p2; Younger2015, Great Islands pp67–70; Anastasiadou2026 pp37–40,figs1.2,1.4",
    image_paths=["GORILA_II-064.png"],
    rivals=["Count duplicates quantity", "Count concerns bundles matching numeral here"],
    next_discriminating_observation="A comparable unnumbered bovine roundel tied to an explicit independent count.")

add("GOWc3", "face numeral after a logogram", "recto",
    "parser_mixed_token_omission_corrected_to_written", dict(face_numerals=["2", "(20)"], commodity="unidentified circle with two dots", seal_impressions=2, rim_countermarks=["1?", "1?"]),
    "Primary edition explicitly records2 and discusses additional20; frozen raw token contains comma-packed numeric signs.",
    expectedness="written_element", preservation="Badly burned and deeply cracked; full original photograph, drawing, and description inspected.",
    surrounding_text="Unidentified logogram; no syllabic designation; verso vacat.",
    archaeological_context="Palace room16, LMIB context, excavation inventory12.183",
    source_ids=["C047-S09"], source_locator="Younger in Watrous etal2015 pp446–448 fig33 (PDF52)",
    image_paths=["GO3_primary-52.png"],
    rivals=["Two counted items", "Twenty items in two batches", "Different interpretation of extra horizontal marks"],
    next_discriminating_observation="A second legible instance of the new logogram with independently constrained units and number; do not sum2+20 silently.")

add("GOWc3", "syllabic designation on a face-numeral roundel", "both faces",
    "no_independently_required_designation_slot", dict(syllabic_designation=None, face_numeral_present=True),
    "GO1,HT3024,MA5 and a ZA2 reading have A-initial groups; GO3 has the same carrier and face numbers but no such group.",
    preservation="As preceding record; published verso is blank.",
    surrounding_text="Unidentified logogram2(20)", source_ids=["C047-S09", "C047-S08"],
    source_locator="Younger2015 fig33 and pp446–448; Anastasiadou2026 pp37–41",
    image_paths=["GO3_primary-52.png"],
    rivals=["No lexical designation needed for this function", "Designation implicit in seal/context", "Different status requiring no designation"],
    next_discriminating_observation="Matched resource and account function with an independently typed designation contrast. A-prefix alone cannot type absent text.")

add("MAWc5", "face quantity with fractional unit", "verso",
    "written_control_lost_object", dict(face_integer=4, fractional_sign="E/A704 immediately after GRA", seal_impressions_alternatives=[1,2]),
    "Published old photograph/transcription gives a numeral; the count of stamps differs between original report and reconstruction.",
    expectedness="written_element", preservation="Object lost; no new autopsy possible in accessible record.",
    surrounding_text="A-SA-DA-KA / GRA E4", archaeological_context="Malia attribution; exact context not secured here.",
    source_ids=["C047-S08", "C047-S10"], source_locator="Anastasiadou2026 pp37–40; Perna1994 Zakro pp35–37",
    rivals=["4 fractional units", "4 whole plusfraction", "Stamp counts containers/batches"],
    next_discriminating_observation="Recovery of object or complete rim documentation and independently calibrated fractional unit; no fitting E solely to stamp count.")

add("ZAWc2", "terminal face numeral", "recto line2 end",
    "unresolved_numeral_vs_sign_and_crack", dict(terminal_readings=["2", "MI / erasedMI"], seal_impressions_alternatives=[2,4]),
    "Two autopsy-based studies favor2; GORILA and qualified Hallager branch allowMI;2026 chapter contradicts itself on stamp count.",
    surrounding_text="A-TI-KA-A-DU-KO; segmentation disputed", preservation="Terminal fissure causes reading disagreement; do not treat as an intact blank.",
    source_ids=["C047-S04", "C047-S08", "C047-S10"], source_locator="GORILAII p98; Perna1994 Zakro pp29–37; Anastasiadou2026 pp37–40 figs1.2–1.4",
    image_paths=["GORILA_II-158.png"],
    rivals=["2 quantifies KO or a longer group", "MI is a syllabogram", "No distinct commodity or quantity slot"],
    next_discriminating_observation="Full rim inventory and microscopic/3D image of terminal strokes, decided independently of numerical matching.")

add("PHWc41", "face quantity following VIN", "recto",
    "written_control_different_period", dict(face_quantity="1 J", seal_impressions_alternatives=["2 in corrected autopsy", "1 in older source"]),
    "Numeral and fraction explicit; Protopalatial example tests unrestricted carrier rules but is excluded from Neopalatial comparison.",
    expectedness="written_element", surrounding_text="VIN1J", archaeological_context="Protopalatial Phaistos",
    source_ids=["C047-S04", "C047-S10", "C047-S08"], source_locator="GORILAII p95; Perna1994 Zakro pp35–37; Anastasiadou2026 p37",
    image_paths=["GORILA_II-155.png"],
    rivals=["Stamp counts containers rather than whole written units", "Different metrological convention", "Older stamp count wrong"],
    next_discriminating_observation="Independent unit/container mapping; chronology must not be silently pooled.")

add("HTWc3023", "face inscription", "both faces",
    "intact_uninscribed_carrier_no_obligatory_text_slot", dict(face_inscription=None, seal_impressions=1, seal_type="Levi31"),
    "Same seal type as many inscribed HT roundels; does not by itself establish that any particular words or number were due.",
    preservation="Almost completely preserved; minor edge crack, fingerprints both faces, no inscription in Perna catalogue.",
    source_locator="Perna1994 p140,pl1",
    rivals=["Resource/context understood", "Different document function", "Unfinished document"],
    next_discriminating_observation="Independent find-context/object association or writing-stage evidence demonstrating the intended content.")

for oid, obs, loc in [
    ("HTWc3006", dict(seal_impressions_visible=2, possible_lost_impressions=1), "Perna1994 pp120–121; GORILAII p73"),
    ("HTWc3018", dict(seal_impressions_alternatives=[2,3]), "Perna1994 pp135–136; GORILAII p77"),
    ("HTWc3020", dict(seal_impressions=1, class_alternatives=["roundel", "nodulus"]), "Perna1994 pp138–139; Hallager1990 p121; GORILAII p78"),
    ("HTWc3021", dict(classification="direct sealing, not roundel"), "Hallager1995 p87; GORILAII p78"),
]:
    add(oid, "face numeral", "object",
        "excluded_preservation_or_object_class", obs,
        "Preserved in the denominator audit as an exclusion; no eligible absence counted.",
        document_type={"HTWc3020":"disputed roundel or nodulus", "HTWc3021":"direct sealing in published reclassification"}.get(oid,"roundel"),
        source_ids=(["C047-S04","C047-S17"] if oid=="HTWc3021" else ["C047-S04","C047-S05"] + (["C047-S15"] if oid=="HTWc3020" else [])),
        image_paths=[{"HTWc3006":"GORILA_II-133.png", "HTWc3018":"GORILA_II-137.png", "HTWc3020":"GORILA_II-138.png", "HTWc3021":"GORILA_II-138.png"}[oid]],
        source_locator=loc,
        preservation="Lost edge/object or disputed carrier category; exact reason in observations.",
        next_discriminating_observation="Resolve physical completeness or carrier classification before numerical comparison.")


def main():
    payload = {
        "schema_version": "1.0",
        "scope": "Curated primary-source opportunity comparisons selected from broad index screen; not corpus-wide prevalence.",
        "independence": "Different elements on one object are dependent; multiple editions/photos do not add witnesses.",
        "rows": ROWS,
    }
    (HERE / "roundel_opportunities.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2)+"\n")
    with (HERE / "roundel_opportunities.csv").open("w", newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(ROWS[0]));writer.writeheader()
        for row in ROWS:
            writer.writerow({k: json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in row.items()})
    print(json.dumps({"opportunities":len(ROWS), "objects":len({r['object_id'] for r in ROWS}), "rows_claiming_identified_status":sum(r['eligible_for_status_test'] for r in ROWS)}))


if __name__ == "__main__":
    main()
