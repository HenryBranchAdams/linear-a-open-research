#!/usr/bin/env python3
"""Search the acquired full Petras volume; report locators, not copyrighted text.

Usage: python audit_volume.py [path/to/Petras2012.pdf]
Requires PyMuPDF. An absent OCR match is not a claim of object absence.
"""

import hashlib
import json
from pathlib import Path
import re
import sys
import fitz

base = Path(__file__).resolve().parent
pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "sources/Petras2012.pdf"
patterns = {
    "P89_533": r"P\s*89\s*[/!Il.]\s*533",
    "12069": r"12\s*0\s*69",
    "11906": r"11\s*9\s*06",
    "P00_139": r"P\s*[0O]{2}\s*[/!Il.]\s*139",
    "north_magazines": r"north(?:ern)?\s+maga\s*zines?",
}
doc = fitz.open(pdf)
hits = []
for index, page in enumerate(doc):
    text = page.get_text()
    for name, pattern in patterns.items():
        matches = list(re.finditer(pattern, text, re.I))
        if matches:
            hits.append({"term": name, "pdf_page_1_based": index + 1,
                         "match_count": len(matches)})
result = {
    "source_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
    "pdf_pages_searched": len(doc),
    "search_layer": "embedded PDF text/OCR; no claim of OCR completeness",
    "patterns": patterns,
    "hits": hits,
    "target_identifier_results": {
        name: [h["pdf_page_1_based"] for h in hits if h["term"] == name]
        for name in patterns if name != "north_magazines"
    },
    "context_passages_read": [
        {"author": "Tsipopoulou", "printed_pages": [53, 54, 55]},
        {"author": "Christakis", "printed_pages": [212, 213, 217, 218]},
        {"author": "Warren", "printed_pages": [357, 358]},
    ],
    "result": "No target-specific content/sample, capacity or participant join recovered in the inspected passages. Qualified group oil-storage and collective capacity claims retained.",
    "limits": [
        "Search absences concern the text layer only.",
        "The whole volume was searched, not read exhaustively line by line.",
        "No target-specific chemical report or object capacity is inferred from a group description.",
        "Source references cited by these chapters are not all independently acquired.",
    ],
}
output = base / "VOLUME_JOIN_AUDIT.json"
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output": str(output), "pages": len(doc),
                  "target_identifier_results": result["target_identifier_results"]}, indent=2))
