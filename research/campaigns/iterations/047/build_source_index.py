#!/usr/bin/env python3
"""Build portable source-access records, with inspection and independence limits."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
sources = []


def add(n, authors, title, year, url, locator, access, record, files=(), **extra):
    sources.append(dict(id=f"C047-S{n:02}", iteration=47, authors=authors,
        title=title, year=year, source_url=url, locator=locator,
        retrieval_date="2026-11-13", access_and_scope=access,
        authored_record=record, retained_files=list(files),
        source_independence="Access/reinspection record, not an independent ancient witness. Editions, photographs, facsimiles and normalized transcriptions of one object remain dependent.",
        **extra))


add(1, ["Yves Duhoux"], "Linear A, in A History of Ancient Greek", 2007,
    "https://www.researchgate.net/publication/327728135_Linear_A_dans_A-F_CHRISTIDIS_ed_A_History_of_Ancient_Greek_From_the_Beginnings_to_Late_Antiquity_Cambridge_Cambridge_University_Press_2007_pp_229-234_364",
    "pp.229–234; bibliography p.364 reported, not present in extracted upload",
    "Author-uploaded chapter narrative and selected texts read in full web extraction; no separate bibliography inspection. Numerical inventory and absence of a recognized zero sign do not establish an omission convention.",
    "comparanda/COMPARANDA_AND_METHOD.md")
add(2, ["Anna Corazza", "Silvia Ferrara", "Barbara Montecchi", "Fabio Tamburini", "Miguel Valério"],
    "The mathematical values of fraction signs in the Linear A script", 2021,
    "https://cris.unibo.it/retrieve/e1dcb336-9b0e-7715-e053-1705fe0a6cc9/Montecchi_JAS_125_2021.pdf",
    "Journal of Archaeological Science 125, 105214; DOI10.1016/j.jas.2020.105214",
    "Full paper read. Attestation-count zeros distinguished from written values; mathematical/typological assumptions kept explicit. Prior C045 fraction conclusions preserved.",
    "analysis/corazza_audit_note.md")
add(3, ["Jörg Weilhartner"], "Missing Numerals: A Neglected Phenomenon in the Linear B Documents", 2022,
    "https://www.academia.edu/85422677/Missing_Numerals_A_Neglected_Phenomenon_in_the_Linear_B_Documents",
    "TA-U-RO-QO-RO, pp.243–258; PY Ma123 pp.249–250",
    "Full author-uploaded extracted text, appendix, notes and bibliography read. Separate PDF unavailable. Edition-mediated cases, not artifact autopsies. Retrospective ablation of Ma123; earlier scholarly interpretation credited.",
    "comparanda/COMPARANDA_AND_METHOD.md", ["comparanda/sources/weilhartner_figure_2.jpg"])
add(4, ["Louis Godart", "Jean-Pierre Olivier"],
    "Recueil des inscriptions en linéaire A, volume 2 (GORILA II)", 1979,
    "https://lineara.xyz/papers/GORILA-Vol2.pdf", "GO1 p.2; HT roundels pp.72–78; PH41 p.95; ZA2 p.98",
    "Full scan obtained for navigation; listed photographs, facsimiles and editions inspected. Selected plates retained; no autopsy or claim to inspect all objects in the volume.",
    "roundels/ROUNDEL_DOSSIER.md", [f"roundels/GORILA_II-{n:03}.png" for n in [64,132,133,134,135,136,137,138,155,158]])
add(5, ["Massimo Perna"], "The Roundels of Haghia Triada", 1994,
    "https://www.academia.edu/2115721/The_Roundels_of_Haghia_Triada_Kadmos_33_1994",
    "Kadmos33, pp.93–141; quantitative table pp.102–104, matched catalogues and plates",
    "Full author-uploaded text read. Published autopsy descriptions provide rim and preservation information; selected GORILA images independently inspected. Replacement/addition alternatives, matched groups, patches and disputed numeral readings tracked separately.",
    "roundels/ROUNDEL_DOSSIER.md")
add(6, ["Erik Hallager", "Louis Godart", "Jean-Pierre Olivier"],
    "La rondelle en linéaire A d'Haghia Triada Wc3024 (HM1110)", 1989,
    "https://www.persee.fr/doc/bch_0007-4217_1989_num_113_2_4733",
    "BCH113.2, pp.431–437; DOI10.3406/bch.1989.4733; face photograph/drawing p.432, patch p.433, discussion pp.436–437",
    "All seven page texts and images accessed through Persée after direct PDF failure. Selected face and patch illustrations inspected and retained. Seven-to-six stamp reconstruction is published; relative order of written6 and patch remains unknown.",
    "roundels/ROUNDEL_DOSSIER.md", ["roundels/sources/HTWc3024_pageurls.json", "roundels/sources/HTWc3024_pages_manifest.json",
        "roundels/sources/bch_0007-4217_1989_num_113_2_T1_0432_0000_1.png",
        "roundels/sources/bch_0007-4217_1989_num_113_2_T1_0432_0000_3.png",
        "roundels/sources/bch_0007-4217_1989_num_113_2_T1_0433_0000_4.png"])
add(7, ["John G. Younger"], "The Myrtos–Pyrgos and Gournia Roundels Inscribed in Linear A: Suffixes, Prefixes, and a Journey to Syme", 2015,
    "https://kuscholarworks.ku.edu/bitstreams/6cf62483-41ba-4ce8-8f57-d2c682aab777/download",
    "In C.F.Macdonald, E.Hatzaki and S.Andreou (eds), The Great Islands: Studies of Crete and Cyprus Presented to Gerald Cadogan, pp.67–70",
    "Institutional full text read via cached web extraction; direct re-fetch intermittently403. GO1 and PYR4 observations separated from speculative direction, morphology and journey. A working-note date1997 was corrected to2015 during release bibliography checking.",
    "roundels/ROUNDEL_DOSSIER.md", bibliographic_correction="2015, not1997; primary text references post1997 work and later primary bibliography confirms2015.")
add(8, ["Maria Anastasiadou"], "Names on Roundels? The ‘Special’ Case of Neopalatial Roundels with Incised Numerals on the Faces", 2026,
    "https://nepub.lib.uoa.gr/index.php/aura/article/view/2642/",
    "In Salgarella and Petrakis (eds), The Wor(l)ds of Linear A, pp.35–42; figs.1.2–1.4",
    "Full chapter and figures read from publisher PDF and author upload. Publisher lists online release9January2026; volume title-page date2025 retained as bibliographic variation. Face-numeral/A-initial claim expanded with GO3; ZA2 terminal reading and contradictory two/four stamp statements remain explicit.",
    "roundels/ROUNDEL_DOSSIER.md", ["comparanda/sources/Anastasiadou_page_36.png", "comparanda/sources/Anastasiadou_page_37.png", "comparanda/sources/Anastasiadou_page_38.png"],
    full_text_url="https://nepub.lib.uoa.gr/index.php/aura/article/download/2642/pdf_73/5535")
add(9, ["L.Vance Watrous and colleagues", "John G. Younger (inscriptions section)"], "Excavations at Gournia, 2010–2012", 2015,
    "https://ascsa.edu.gr/publications/hesperia/article/84/3/397-465",
    "Hesperia84.3, pp.397–465; GO Wc3 pp.446–448 and fig.33, PDF p.52",
    "Author-uploaded full PDF obtained. GO3 photograph, drawing and description inspected. Separate face numerical groups retained; no scalar22 or A-initial word supplied. A footnote's region description of HT3019 does not override the original rim catalogue.",
    "roundels/ROUNDEL_DOSSIER.md", ["roundels/GO3_primary-52.png"],
    author_upload="https://www.researchgate.net/publication/281443284_Excavations_at_Gournia_2010-2012")
add(10, ["Massimo Perna"], "The Roundel in Linear A from Zakro Wc2 (HM84)", 1994,
    "https://www.academia.edu/2077118/The_Roundel_in_Linear_A_from_Zakro_Wc_2_HM_84_",
    "Kadmos33, pp.29–37; ZA2 pp.31–33; PH41 correction pp.36–37",
    "Full author-uploaded text read, including published autopsy-based numeral2 reading. Challenger independently rechecked PH41 two-impression correction. Segmentation into words/commodity and ration model remain hypotheses.",
    "ADJUDICATION.md")

source_metadata = json.loads((ROOT / "source/SOURCE_INDEX.json").read_text())
for n, original in [(11,source_metadata[0]), (12,source_metadata[1])]:
    add(n, original["authors"], original["title"], original["year"], original["url"],
        "; ".join(original["relevant_printed_pages"]), original["inspection_status"],
        "source/SOURCE_INSPECTION.md", ["source/"+original["local_file"], "source/"+original["title_page_local_image"]],
        edition=original["edition"], inherited_source_sha256=original["sha256"], objects_inspected=original["objects_inspected"])
add(13, ["John G. Younger"], "Archived Linear A web editions: Hagia Triada and Other Texts", 2024,
    source_metadata[2]["url"], "Wayback9January2024 captures; page updates July/August2023; 500 tables, 2955 five-cell rows",
    "Frozen HTML screened in full for the specified table structure; selected entries and commentary read. Modern missing fields, alternative reconstructions and multiple representations remain separate from ancient opportunities. PH31 modifier suggestion is Younger's following Fontán-Tejeiro2010 corrections.",
    "source/SOURCE_INSPECTION.md", ["source/younger_ht.html", "source/younger_misc.html"],
    additional_source_url=source_metadata[3]["url"])
add(14, ["Judith Weingarten"], "When One Equals One: The Minoan Roundel", 2017,
    "https://www.academia.edu/115162799/Non_scribal_Communication_Media_in_the_Bronze_Age_Aegean_and_Surrounding_Areas",
    "In Jasink, Weingarten and Ferrara (eds), Non-scribal Communication Media, relevant pp.99–108, especially p.101 n.6",
    "Chapter read in downloaded full volume. Explicit alternative fractional rules and proposed incoming-production interpretation examined. These are published hypotheses, not independent proof of direction.",
    "roundels/ROUNDEL_DOSSIER.md", full_text_url="https://tile.loc.gov/storage-services/master/gdc/gdcebookspublic/20/20/71/78/07/2020717807/2020717807.pdf")
add(15, ["Erik Hallager"], "Roundels among Sealings in Minoan Administration: A Comprehensive Analysis of Function", 1990,
    "https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%205%20%281990%29.%20Aegean%20Seals%2C%20Sealings%20and%20Administration/Hallager.pdf",
    "Aegaeum5; especially p.127 on KH Wc2113",
    "Full text accessible through web extraction, including p.127; direct download failed and no valid local full PDF was claimed. Rim addition sequence remains publication-mediated because the inspected GORILA plate shows only the face.",
    "source/SOURCE_INSPECTION.md")
add(16, ["John Bennet"], "Reading Between the Lines: The Worlds of Linear B, in Codebreakers and Groundbreakers", 2017,
    "https://fitz-cms-images.s3.eu-west-2.amazonaws.com/codebreakers.pdf",
    "Fitzwilliam Museum publication, p.37 fig.6; PDF page52",
    "Full PDF obtained for source inspection; Ma123 photograph visually checked at publication resolution. Selected page/figure images retained; full publication linked rather than redistributed.",
    "comparanda/COMPARANDA_AND_METHOD.md", ["comparanda/sources/codebreakers_page_51.png", "comparanda/sources/codebreakers_p37_image_0.png", "comparanda/sources/codebreakers_p37_image_1.png"])
add(17, ["Erik Hallager"], "1995 catalogue discussion of the roundel corpus and exclusion of HT Wc3021", 1995,
    "https://books.ub.uni-heidelberg.de/propylaeum/catalog/view/373/530/81115",
    "Search-indexed primary text; HT Wc3021 classification",
    "Full tool open was blocked. Indexed text used only as a limited classification lead; GORILA/catalogue evidence and exclusion remain explicit. No new quantity or sequence inferred from inaccessible text.",
    "roundels/ROUNDEL_DOSSIER.md", bibliographic_status="Descriptive access-record title; not a newly verified complete bibliographic transcription.")
add(18, ["SigLA database editors"], "SigLA: HT118 sign-level and layout record", None,
    "https://sigla.phis.me/", "HT118 record and associated images",
    "Record markup and image inspected as supplementary layout access. GORILA original edition controls preservation and reading. No new independent object or event supplied.",
    "source/SOURCE_INSPECTION.md", ["source/HT118_sigla.html", "source/HT118_sigla.png", "source/HT118_facsimile.jpg", "source/HT118_photo.jpg"])
add(19, ["Emmett L.Bennett", "José L.Melena", "Dimitri Nakassis", "Jean-Pierre Olivier", "Thomas G.Palaima"],
    "The Palace of Nestor IV: The Inscribed Documents", 2025,
    "https://www.lockwoodpressonline.com/index.php/ebooks/catalog/book/94", "DOI10.5913/2025825",
    "Two primary-edition PDFs located; web size rejection and direct Cloudflare403 prevented inspection. No new verified reading derived from this access record.",
    "comparanda/COMPARANDA_AND_METHOD.md")
add(20, ["Anna P.Judson"], "The Tablet-Makers of Pylos: An Experimental Investigation into the Production of Linear B Tablets", 2023,
    "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/51DD3CD1D244D71072115EE4DD0D2FC6/S0068245423000059a.pdf/the-tablet-makers-of-pylos-an-experimental-investigation-into-the-production-of-linear-b-tablets.pdf",
    "Annual of the British School at Athens118, pp.147–170; p.148 n.7; DOI10.1017/S0068245423000059",
    "Relevant introduction and source discussion read; no omission interpretation derived from its verso photograph. Supplementary method reference.",
    "comparanda/COMPARANDA_AND_METHOD.md")

for row in sources:
    if not (ROOT / row["authored_record"]).is_file():
        raise FileNotFoundError(row["authored_record"])
    row["retained_file_hashes"] = []
    for relative in row["retained_files"]:
        p = ROOT / relative
        if not p.is_file():
            raise FileNotFoundError(relative)
        row["retained_file_hashes"].append(dict(path=relative, bytes=p.stat().st_size,
            sha256=hashlib.sha256(p.read_bytes()).hexdigest()))

payload = dict(schema_version="1.0", campaign=47,
    scope="Source access and inspection, including limited or failed access. Twenty entries are not twenty independent ancient witnesses.",
    sources=sources)
(ROOT / "SOURCE_INDEX.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
(ROOT / "SOURCE_CAPTURE_REFERENCES.json").write_text(json.dumps(dict(
    scope="Selected source captures and inherited inputs are bundled. Newly obtained complete publications are linked. No failed response is represented as a valid PDF.",
    sources=[dict(id=s["id"],source_url=s["source_url"],access=s["access_and_scope"],files=s["retained_file_hashes"]) for s in sources],
    omitted_working_download_inventory="SOURCE_CAPTURE_OMISSIONS.json"),ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"source_access_records":len(sources),"retained_file_references":sum(len(s["retained_files"]) for s in sources)}))
