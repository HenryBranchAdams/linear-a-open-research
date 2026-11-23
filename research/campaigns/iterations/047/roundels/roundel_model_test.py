#!/usr/bin/env python3
"""Exact, conditional rival calculations for the selected roundel constructions.

No ancient missing value is replaced by zero or one. The models below are
declared alternatives, not an estimated probability distribution.
"""
from fractions import Fraction
import json


def calculate():
    # N is the published count of physical seal impressions, not a face numeral.
    # Proper fractional f is a modeling condition; the symbolic sign is observed.
    n = 3
    examples = []
    for f in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 3)):
        replacement = n - 1 + f
        addition = n + f
        examples.append({"illustrative_fraction_not_new_reading":str(f),
                         "unmarked_total_under_unit_mapping":str(n),
                         "replacement":str(replacement), "addition":str(addition),
                         "replacement_minus_unmarked":str(replacement-n),
                         "addition_minus_unmarked":str(addition-n)})
    # An identifiability check: two different histories yield identical surviving
    # inscriptions and impressed/covered clay. Neither relies on an earlier '7'.
    histories = [
        {"model":"clerical_correction", "real_units_before":6,
         "real_units_after":6, "initial_stamps":7, "stamps_covered":1,
         "visible_stamps":6, "surviving_face_numeral":6,
         "earlier_written_numeral":None},
        {"model":"changed_represented_quantity", "real_units_before":7,
         "real_units_after":6, "initial_stamps":7, "stamps_covered":1,
         "visible_stamps":6, "surviving_face_numeral":6,
         "earlier_written_numeral":None},
    ]
    keys=("initial_stamps","stamps_covered","visible_stamps","surviving_face_numeral","earlier_written_numeral")
    signatures=[{k:m[k] for k in keys} for m in histories]
    return {
        "scope":"Exact logical consequences of explicitly declared models; not a statistical or semantic validation.",
        "fraction_pair":{
            "objects":["HTWc3001","HTWc3002"],
            "independently_observed_shared_features":["PA-SE-JA group","assigned hand107","seal31","three impressions"],
            "changed_feature":"J/A707 incised over one stamp on3001 only",
            "domain":"0<f<1; common counted unit and N=3 assumed",
            "replacement_formula":"Qmarked=N-1+f; Qunmarked=N",
            "addition_formula":"Qmarked=N+f; Qunmarked=N",
            "replacement_predicts":"marked amount smaller than unmarked",
            "addition_predicts":"marked amount larger than unmarked",
            "amount_order_identified":False,
            "examples":examples,
            "published_rivals":"Perna1994 pp103–104; Weingarten2017 p101 n6; Younger2015 p447 n117",
            "required_discriminator":"Independent explicit total tied to same event, resource, and unit."},
        "correction":{
            "object":"HTWc3024", "material_count_transition":[7,6],
            "histories":histories,
            "observed_signatures_equal":signatures[0]==signatures[1],
            "number_of_competing_histories_demonstrated":2,
            "claim":"Physical removal of one visible impression does not identify change in real stock or an obligation.",
            "unestablished":["numeral6 written before/after patch","earlier numeral7","receipt versus issue","settlement or exemption"]},
        "stamp_to_written_unit_sensitivity":{
            "GOWc1":{"written":5,"stamps":5,"literal_unit_equality":True},
            "HTWc3024":{"written":6,"stamps":6,"literal_unit_equality":True},
            "PHWc41":{"written":"1+J","corrected_stamps":2,
                        "proper_fraction_domain":"0<J<1",
                        "literal_unit_equality_possible":False,
                        "period":"Protopalatial; not pooled with Neopalatial examples",
                        "rival":"stamps count containers/batches or metrological convention differs"},
            "MAWc5":{"written_structure":"GRA E 4", "stamp_alternatives":[1,2],
                      "multiplicative_E_required":["1/4","1/2"],
                      "additive_4_plus_proper_E_equals_1_or_2":False,
                      "note":"Requirements of a chosen unit model, not independent fraction estimates."},
            "GOWc3":{"written_groups":["2","(20)"],"stamps":2,
                       "scalar_quantity":None,
                       "note":"Two groups are not silently added to22; collective/batch reading remains an interpretation."}},
        "matched_reverse_designations":{
            "pairs":[
                {"objects":["HTWc3007","HTWc3008"],"common_group":"WA-DI-NI","reverse":[None,"RU-JA-TA-DI"],"stamp_counts":[4,3],"confound":"count differs"},
                {"objects":["HTWc3011","HTWc3012"],"common_group":"ZU-DI-RA","reverse":[None,"RE-RO"],"stamp_counts":[2,2],"confound":"3012 possible covered third stamp; no time ordering of reverse annotation"}],
            "status_identified":False,
            "surviving_models":["optional participant/destination","resource or scope distinction","correction note","administrative stage"],
            "next_discriminator":"Further same-group objects plus an independent referential or temporal bridge."},
        "omission_as_zero_or_one":{
            "recorded_zero_count":0,
            "meaning_of_this_zero":"Modern count of records in this curated set that explicitly write a recognized zero; not an ancient value.",
            "quantity_imputations_performed":False,
            "result":"No universal blank-to-value rule is licensed; physical stamp count and face inscription must remain separate fields."}
    }


if __name__ == "__main__":
    print(json.dumps(calculate(),ensure_ascii=False,indent=2))
