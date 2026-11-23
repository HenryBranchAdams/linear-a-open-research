#!/usr/bin/env python3
"""Screen frozen Younger HTML for apparent empty numeral fields.

Discovery only: rows are editorial representations, not ancient slots. Exact
ancient omissions require the source ledger. Nested HTML tables are not counted
twice; alternate/reconstruction tables remain in the editorial coverage count,
which is not an ancient opportunity denominator. No missing value is converted
to zero or one.
"""
from pathlib import Path
from lxml import html
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
INPUTS = {
    "ht": ("younger_ht.html", "https://web.archive.org/web/20240109172638/http://people.ku.edu/~jyounger/LinearA/HTtexts.html"),
    "misc": ("younger_misc.html", "https://web.archive.org/web/20240109172456/http://people.ku.edu/~jyounger/LinearA/misctexts.html"),
}

def clean(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()

def main():
    aggregate = {"method": __doc__, "screens": {}}
    for key, (filename, url) in INPUTS.items():
        raw = (ROOT / filename).read_bytes()
        tree = html.fromstring(raw)
        tables = tree.xpath("//table")
        all_rows, candidates, counts = [], [], {}
        for ti, table in enumerate(tables):
            prior = table.xpath("preceding::b")
            title = next((clean(x.text_content()) for x in reversed(prior)
                          if re.match(r"^(?:HT|ARKH|KH|KN|MA|PE|PH|PK|ZA|TY|PY|KO|SY|IO|TL|SAM|MI|PS|GO|MO|THE|ZAK)\b", clean(x.text_content()))), None)
            own_rows = [r for r in table.xpath(".//tr")
                        if r.xpath("ancestor::table")[-1] is table]
            for ri, row in enumerate(own_rows):
                cells = [clean(x.text_content()) for x in row.xpath("./td|./th")]
                if len(cells) != 5:
                    continue
                record = {"table_index_0": ti, "row_index_0": ri,
                          "nearest_document_title": title, "cells": cells,
                          "source_url": url, "source_file": filename,
                          "locator_description": f"HTML table {ti+1} (one-based); own row {ri+1}, skipping nested-table rows"}
                if cells[0].lower() == "side.line" or cells[1].lower() == "statement":
                    record["screen_class"] = "editorial_column_header"
                elif not cells[1] and not cells[2]:
                    record["screen_class"] = "no_designation_or_commodity"
                elif cells[3] or cells[4]:
                    record["screen_class"] = "quantity_field_nonempty_including_damage_or_other_text"
                elif re.search(r"\[|\]|vacat|vacant|mutil|desunt|vest\.|deest", " ".join(cells), re.I):
                    record["screen_class"] = "damage_erasure_vacancy_or_editorial_text"
                else:
                    record["screen_class"] = "apparent_blank_quantity_requires_source_audit"
                    candidates.append(record)
                counts[record["screen_class"]] = counts.get(record["screen_class"], 0) + 1
                all_rows.append(record)
        result = {"input": filename, "source_url": url,
                  "sha256": hashlib.sha256(raw).hexdigest(),
                  "raw_html_tables": len(tables),
                  "own_five_cell_rows": len(all_rows), "counts": counts,
                  "apparent_candidates": candidates, "all_screened_rows": all_rows,
                  "denominator_warning": "Editorial table rows, not physical objects or eligible ancient opportunities. Counts include source alternate tables. Use curated ledger for eligibility."}
        (ROOT / f"younger_{key}_reproducible_screen.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        aggregate["screens"][key] = {k: result[k] for k in ("input", "source_url", "sha256", "raw_html_tables", "own_five_cell_rows", "counts", "denominator_warning")}
    (ROOT / "younger_screen_coverage.json").write_text(json.dumps(aggregate, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(aggregate, indent=2))

if __name__ == "__main__":
    main()
