"""C062 Pylos reference annotations. No inferred missing quantities or endpoints.

Source abbreviations and uncertainties are expanded in SOURCES.md. DĀMOS gives
the token readings. Greek interpretation is separate from transcribed status.
"""
MAIN = ["K 36–37", "P 292–295", "M 456–458"]
OTHER = ["T 236–237", "F 233–234"]
TA_HEADER = {
    "o-wi-de": "observation", "pu2-ke-qi-ri": "observer", "o-te": "when",
    "wa-na-ka": "king", "te-ke": "appointment", "au-ke-wa": "appointee",
    "da-mo-ko-ro": "office",
}


def label(n, series, line, w):
    """role, scope, semantic grade, evidence, limits. Damage is orthogonal."""
    if series == "Ta":
        if n == 711 and line == ".1":
            grade = "context" if w in ("te-ke", "da-mo-ko-ro", "au-ke-wa") else "lexical"
            return TA_HEADER[w], "inspection", grade, OTHER, "Exact office and occasion debated"
        return ("inventory_wording", "inventory", "context", OTHER,
                "No individual descriptive or fiscal gloss assigned")
    if (line == ".1" and n != 126 and w != "o") or (n == 244 and w == "a-te-re-wi-ja"):
        return ("district", "assessment", "context", MAIN,
                "Geographical account. No explicit collector or guaranteed gross figure")
    if w == "a-pu-do-si":
        return ("payment", "payment", "lexical", ["D 93", "P 293–295", "M 456"],
                "Registered contribution. No receipt location, route or first-hand exchange")
    if w == "o":
        if n in (120, 225):
            return ("shortfall", "uncertain", "uncertain", ["D 88 n55", "B 11–13", "P 294"],
                    "Expansion or attachment unclear. In 225 a possible deferred obligation")
        return ("shortfall", "balance", "context", ["D 94 n111", "P 294–295", "M 456"],
                "Abbreviation. Do not infer the date of settlement")
    if w == "o-pe-ro":
        ambiguous = n == 216 and line == ".3"
        return ("arrears", "balance" if ambiguous else "prior_balance", "lexical",
                ["D 94 n111", "P 294–295", "M 457", "B 11–12"],
                "Deficit. Outstanding or paid against an older debt. Temporal reach on 216 unclear")
    if w in ("pe-ru-si-nu-wa", "pe-ru-si-nu-wo", "pe-ru-si-nu"):
        return ("previous_year", "prior_balance", "lexical", ["D 94 n111", "P 295", "M 457"],
                "Dates the obligation. No guarantee of continuing arrears")
    if w == "o-da-a2":
        return ("connector", "clause", "context", ["P 293–295", "M 457–458"],
                "Marks a transition here. Exact discourse sense left open")
    if w == "o-u-di-do-si":
        return ("nonpayment", "nonpayment", "lexical", ["D 82, 88–89", "P 294", "R 10", "M 457–458"],
                "Do not give. Exemption or deferral is contextual. Permanent remission unproved")
    if w in ("ka-ke-we", "ku-re-we", "ma-ra-ne-ni-jo", "pe-ra3-qo"):
        scope = "giving" if n == 365 else "nonpayment"
        grade = dict(zip(("ka-ke-we", "ku-re-we", "ma-ra-ne-ni-jo", "pe-ra3-qo"),
                         ("lexical", "context", "context", "uncertain")))[w]
        notes = {"ka-ke-we": "Smiths. Agent of giving or negated giving",
                 "ku-re-we": "Group. Particular craft uncertain",
                 "ma-ra-ne-ni-jo": "Ethnic collective. Occupation unknown",
                 "pe-ra3-qo": "Possible collective with elliptical predicate"}
        return "party", scope, grade, ["D 89 nn61–66", "P 294–295", "M 457–458", "R 10"], notes[w]
    if w == "a2-te-ro":
        return ("other", "other_year", "lexical", ["D 88 n55", "P 295"],
                "Other. Next period in the ordinary account interpretation")
    if w == "we-to":
        return ("year", "other_year", "lexical", ["D 88 n55", "P 295"],
                "Time noun. Read with preceding modifier")
    if w == "di-do-si":
        return ("giving", "other_year", "lexical", ["D 82, 88–89", "P 295"],
                "They give. Future scheduling is contextual. No completed delivery")
    if w in ("si-re-wa", "re-u-ko-to-ro"):
        return ("locality", "uncertain", "context", ["B 11–13"],
                "Locality. Identity, extent and precise syntactic relationship debated")
    if w == "za-we-te":
        return ("this_year", "uncertain", "lexical", ["D 88 n55", "B 11–13"],
                "Attached to preceding place or intervening in a different clause")
    if w == "do-si-mi-ja":
        return ("dues", "prior_balance", "context", ["M discussion of Ma 126", "B 11–12"],
                "Contribution-related. Land tenure and cause left open")
    if w == "i-na-ma-ta":
        return ("unknown", "uncertain", "unknown", ["B 11"],
                "Unscored added wording")
    if w == "a-ne-ta-de":
        return ("destination", "payment", "uncertain", ["D 88"],
                "Possible allative. Cannot locate the item or identify its final recipient")
    raise AssertionError(w)


def comparisons(uid, n, doc, vocab):
    """Point to attested item comparisons. Preserve discordance and unknowns.

    Tabulations compare like-labelled quantities across explicit headings, with
    doubtful attributions retained as alternatives. No relation is generated by
    a numerical coincidence. A null term has no quantity licensed in this link.
    """
    if n not in (123, 222, 346, 393):
        return []
    lines = {l["line"]: l["tokens"] for l in doc["lines"]}
    result = []

    def link(item, i, p, s=None, e=None, other=None, qualification=""):
        t = lines[".1"][i]
        assert t["t"] == "number"
        start = i - 1
        while lines[".1"][start]["t"] == "gap":
            start -= 1
        unit = None
        if lines[".1"][start]["t"] == "unit":
            unit = lines[".1"][start]["v"]
            start -= 1
        code = lines[".1"][start]["v"]
        assert vocab[code] == item
        selectors = [(".1", i), (".2", p), (".2", s), (".3", e), (".2", other)]
        refs = []
        conditional = bool(qualification)
        for line, j in selectors:
            if j is None:
                refs.append(None)
                continue
            number = lines[line][j]
            assert number["t"] == "number" and "erased" not in number["flags"]
            conditional |= bool(number["flags"])
            refs.append([line, j])
        sources = {123: ["P 293–294"], 222: ["M 456", "K fig. 6"],
                   346: ["P 293, 295"], 393: ["D 88", "P 294", "M 458", "L 5109"]}[n]
        result.append(dict(document=uid, item=code, unit=unit, assessment=refs[0],
                           payment=refs[1], shortfall=refs[2], nonpayment=refs[3],
                           other=refs[4], conditional=conditional, qualification=qualification,
                           sources=sources))
    if n == 123:
        link("*146", 2, 2, 4, 6)
    if n == 222:
        link("*146", 2, 2, 4)
        link("RI", 5, 7, 10)
        link("KE", 8, 13)
        link("*152", 10, 15, 17)
        link("O", 13, 20)
        link("ME", 15, 22, qualification="Right break after figure")
    if n == 346:
        link("*146", 2, 2, 5)
        link("RI", 5, 8, 10, qualification="Unit understood for shortfall")
        link("KE", 8, 13, qualification="Payment measure underdotted")
        link("*152", 11, 15, qualification="Restored assessment")
        link("O", 14, 18, qualification="Restored assessment")
        link("ME", 17, 20, qualification="Both figures qualified. No emendation")
    if n == 393:
        # Damaged payment label applies throughout this candidate comparison.
        link("*146", 3, 3, e=7, other=6, qualification="Separate possible destination. May exclude it")
        link("RI", 6, 9, e=10, qualification="Payment label and assessment qualified")
        link("KE", 9, 12, 15, 13, qualification="Payment label and shortfall qualified")
        link("*152", 11, 17, e=15, qualification="Payment label qualified. No inferred balance")
        link("O", 14, 20, e=18, qualification="Payment label qualified. DĀMOS digit zero vs LiBER O")
        link("ME", 16, 22, e=20, qualification="Payment label qualified")
    return result


def key(records, documents, vocab, attribution, source):
    book = {}
    events = []
    links = []
    for uid, doc in sorted(documents.items()):
        row, n, series, split = records[uid]
        fiscal = series == "Ma"
        direction = "inward" if fiscal else "none"
        book[uid] = dict(damos_id=row["id"], heading_short=row["heading_short"],
                         url=row["permalink"], joins=row["joins"], series=series,
                         number=n, split=split, register="assessment" if fiscal else "inventory",
                         direction=direction, physical_direction="unknown",
                         sources=MAIN if fiscal else OTHER)
        for line in doc["lines"]:
            for i, token in enumerate(line["tokens"]):
                if token["t"] != "word":
                    continue
                code = token["v"]
                role, scope, grade, sources, note = label(n, series, line["line"], vocab[code])
                flags = token["flags"]
                active = "erased" not in flags
                strict = active and not flags and grade in ("lexical", "context")
                events.append(dict(document=uid, line=line["line"], index=i, code=code,
                                   flags=flags, role=role, scope=scope, grade=grade,
                                   active=active, strict=strict, sources=sources, note=note))
        if fiscal:
            links.extend(comparisons(uid, n, doc, vocab))
    return dict(schema=1, attribution=attribution, source_sha256=source,
                direction_note="Institutional context only. No direct physical direction assigned.",
                documents=book, vocabulary=dict(sorted(vocab.items())), occurrences=events,
                numerical_links=links)
