"""Reference semantics for the masked Pylos Ab sample. No quantities inferred."""
ROLES={
    "MUL":("woman","person","conventional"),
    "VIR":("man","person","conventional"),
    "GRA":("grain","commodity","conventional"),
    "NI":("figs","commodity","conventional"),
    "ko-wa":("girls","dependants","lexical"),
    "ko-wo":("boys","dependants","lexical"),
    "DA":("DA","adjunct","uncertain"),
    "TA":("TA","adjunct","uncertain"),
    "T":("dry subunit","measure","conventional"),
    "pu-ro":("Pylos","place","lexical"),
    "ro-u-so":("ro-u-so","place","contextual"),
    "me-ta-pa":("me-ta-pa","place","contextual"),
}


def key(rows,docs,vocab,attribution,source):
    mapping={}
    for k,form in sorted(vocab.items()):
        if k[0] in "DHP":
            continue
        meaning,role,grade=ROLES.get(form,("unresolved","word or fragment","ungraded"))
        mapping[k]=dict(form=form,meaning=meaning,role=role,grade=grade)
    out={}
    for uid,(raw,n,series,split) in sorted(rows.items()):
        out[uid] = dict(id=raw["id"],heading=raw["heading_short"],joins=raw["joins"],
                        number=n,series=series,hand=raw["scribe"],place=raw["find_area"],split=split)
    assert set(docs)==set(out)
    return dict(schema=1,source_sha256=source,attribution=attribution,documents=out,vocabulary=mapping,
                source_note="DĀMOS v2. See SOURCES.md for interpretation and limits. "
                            "A marked share, a computed entitlement and an actual delivery are distinct. "
                            "The two adjuncts and spelling fragments carry no certain numerical role.")
