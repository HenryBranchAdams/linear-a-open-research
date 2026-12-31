"""Use DĀMOS order. Distinguish a lexical label from the thing numbered."""
SOURCE_IDS = {
    "57": ["L 661", "FM 326–327", "CB 198, 200, 204, 243, 258", "RP 472, 475"],
    "49": ["L 658", "W 69"],
    "5570": ["L 2328", "V 150"],
    "4985": ["L 5357", "W2 384", "P 450–451"],
    "4334": ["L 4705", "CB 170, 201, 245"]
}
OBJECTS = {
    "57": ("personal_names", "Names are locally supported. No classifier selects headcount over allotment"),
    "49": ("divine_recipients", "Probable allotments to named divinities. No explicit commodity"),
    "5570": ("oil_ledger", "Capacity amounts with qualified commodity spelling and final summary"),
    "4985": ("mixed_offerings", "Vessel and human counters. Human function and precise metal debated"),
    "4334": ("personnel", "Explicit male classifier, no occupation or administrative direction presumed")
}
# These are occurrence-level assertions. A damaged continuation does not
# automatically inherit its nearest neighbour's reference.
NAMES = {"i-wa-ka", "me-nu-wa", "wi-da-jo", "o-ku-na-wo", "wo-di-jo"}
AN_NAMES = {"a-pi-a2-ro", "a-e-ri-qo", "ta-ra-to"}
DEITIES = {
    "49": {"a-ta-na-po-ti-ni-ja", "e-nu-wa-ri-jo", "pa-ja-wo-ne", "po-se-da", "e-ri-nu-we"},
    "4985": {"po-ti-ni-ja", "ma-na-sa", "po-si-da-e-ja", "ti-ri-se-ro-e", "do-po-ta",
             "qo-wi-ja", "ko-ma-we-te-", "pe-re-*82", "i-pe-me-de-ja", "di-u-ja",
             "e-ma-a2", "di-we", "e-ra", "di-ri-mi-jo"}
}


def word(source, line, w):
    if source == "57":
        if w in NAMES:
            return "personal_name", "lexical"
        if w == "a-ni-o-ko":
            return "occupation", "conditional"
        if w in ("a-ke-u", "pe-ri-ta", "di-we-so"):
            return "personal_name", "context"
    if source == "49" and w in DEITIES[source]:
        return "divine_recipient", "lexical"
    if source == "5570":
        if w == "to-so":
            return "summary", "lexical"
        return "recipient_label", "context"
    if source == "4985":
        if w in DEITIES[source] and not line.startswith("r.extra"):
            return "divine_recipient", "conditional" if line == "v.3b" else "context"
        if w == "pu-ro":
            return "place", "lexical"
        if w in ("do-ra-qe", "pe-re", "a-ke", "po-re-na-qe", "i-je-to-qe"):
            return "ritual_clause", "context"
    if source == "4334":
        return ("personal_name", "lexical") if w in AN_NAMES else ("person_label", "context")
    return "unknown", "unknown"


def quantity(source, line, previous):
    """Referent, grade and function. Use a visible sign or a separately sourced contextual cue."""
    if source in ("57", "49"):
        return "unknown", "unknown", "entry"
    assert previous["t"] in ("item", "unit")
    if source == "5570":
        assert previous["v"] in ("S", "V", "OLE+WE")
        grade = "context" if previous["t"] == "unit" else "explicit"
        return "nonperson", grade, "summary" if line=="r.15" else "entry"
    if previous["v"] in ("VIR", "MUL"):
        return "person", "explicit", "entry"
    assert source == "4985" and previous["v"].endswith("VAS")
    return "nonperson", "explicit", "entry"


def annotate(ids, rows, vocab, source_sha256, attribution):
    documents, numbers, words = {}, [], []
    for uid in sorted(ids):
        ident = ids[uid]
        source = ident["damos_id"]
        role, limits = OBJECTS[source]
        documents[uid] = dict(**ident, role=role, sources=SOURCE_IDS[source], limits=limits)
        for l in rows[uid]:
            line = l["line"]
            ordinal = 0
            typed = l["tokens"]
            for index,t in enumerate(typed):
                active = "erased" not in t["flags"]
                if t["t"] == "word":
                    role, grade = word(source, line, t["v"])
                    words.append(dict(document=uid, line=line, typed_index=index,
                                      role=role, grade=grade, active=active, flags=t["flags"]))
                if t["t"] != "number":
                    continue
                previous = typed[index-1] if index else None
                # Preserve a bracket intervening between a sign and supplied number.
                if previous and previous["t"] == "gap" and index >= 2:
                    previous = typed[index-2]
                category, grade, function = quantity(source, line, previous)
                classifier = (previous if previous and previous["t"] in ("item","unit") else None)
                indicator = classifier["v"] if classifier else None
                marker_flags = classifier["flags"] if classifier else []
                strict = active and not (t["flags"] or marker_flags) and grade in ("explicit","context")
                numbers.append(dict(document=uid, line=line, ordinal=ordinal, typed_index=index,
                                    amount=t["v"], flags=t["flags"], active=active, strict=strict,
                                    referent=category, grade=grade, function=function,
                                    indicator=indicator, indicator_flags=marker_flags))
                ordinal += 1
    return dict(schema=1, attribution=attribution, source_sha256=source_sha256,
                vocabulary=vocab, documents=documents, numbers=numbers, words=words)
