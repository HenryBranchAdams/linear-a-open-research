# HT 103 primary-source audit — iteration 21

Date: 2026-10-13. Task: check the proposed `DA-KU-SE-NE 6½ … DA-KU-SE-NE 1 … KI-RA 5½` construction against published images and apparatus.

## Result

**The final `DA-KU-SE-NE 1` and `KI-RA 5 J` are supported by the primary edition. The exact first amount 6½ is not securely verified.** GORILA I prints a damaged `]6 J`, and GORILA V explicitly permits **`]8`** in the apparatus to HT 103.3. An independently published analysis by Facchetti (2002, pp. 178–179) uses the restored amount **[1]8 J**, treats KI-RA as one of the recipient labels in an additive list, and discusses the repeated DA-KU-SE-NE as a possible accounting correction. That is a concrete published rival to iteration 20's remainder interpretation.

This audit does not choose 6 over 8, restore a missing ten, translate KI-RA, or identify DA-KU-SE-NE with a named person. It establishes what the editions actually permit.

## Sources actually inspected

1. Louis Godart and Jean-Pierre Olivier, *Recueil des inscriptions en linéaire A*, vol. I, 1976, printed **pp. 170–171**, publisher's digitization. Printed p. 170 includes the photograph and facsimile of HT 103; p. 171 gives normalized and tabular transcription and apparatus. The publisher's scan index has 36 preceding pages, so these are **sp=206 and sp=207**. URLs: [p. 170](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=206&site_id=1&max_image_size=1), [p. 171](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=207&site_id=1&max_image_size=1).
2. Godart and Olivier, *GORILA*, vol. V, 1985, printed **p. 73**, corrigenda, publisher's digitization (**sp=125**). [Publisher page](https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=5&sp=125&site_id=1&max_image_size=1).
3. Giulio M. Facchetti, “Minoico ki-ro,” *Studi Micenei ed Egeo-Anatolici* **44/2 (2002), pp. 173–197**, especially pp. 178–179. [Publisher PDF; successful requested URL](http://smea.isma.cnr.it/wp-content/uploads/2016/02/Facchetti_Minoico-ki-ro.pdf). The HTTP URL was successfully fetched after an HTTPS attempt returned 502; see `../sources/Facchetti_source_provenance.json`. The PDF was downloaded and its text inspected; extraction alone was not used to count the corrigendum's numeral strokes.
4. Alexander Uchitel, “Ships and shipment in Minoan Linear A,” *Minos* **39 (2016), pp. 9–16**, Table 7, p. 14. [University repository PDF](https://gredos.usal.es/bitstream/handle/10366/133945/Ships_and_shipment_in_Minoan_Linear_A.pdf?sequence=1). Downloaded and inspected as a later scholarly transcription, **not** as a photograph or independent autopsy.

The digitized primary pages and inspection crops are retained under `../sources/`. JSON provenance records contain their exact download URLs. The images are 150-dpi publisher scans; enlarging the crops supplies no new physical detail. I have not inspected the object, RTI imagery, or a modern high-resolution photograph.

## Primary-edition checks

| Feature | What was observed | Consequence |
|---|---|---|
| First amount | GORILA I tabular transcription gives `]6 J` across physical lines 2–3; the photograph/facsimile show damaged material to its left. | A surviving conventional 6 cannot silently be treated as the complete original amount. Leading damage is retained. |
| Alternative digit count | GORILA V p. 73, HT 103.3 apparatus, depicts **eight unit strokes** (four over four), with the qualification *possible*. | Even the surviving digit count has a published alternative. If the amount is 8½ rather than 6½, `A = 1 + 5½` fails by 2. |
| First label and PA₃ | GORILA I associates PA₃ with the first DA-KU-SE-NE entry in its formal tabulation. Its note says an interpunction between the two is possible. | Separating PA₃ as a heading is permissible but conditional. A sequence resemblance is secure; a separately bounded repeated account label needs this segmentation. |
| Repeated later sequence | The `DA-KU-SE-NE 1` entry runs over physical lines 4–5 in GORILA I. | The numeral 1 is directly supported by the edition. |
| Final term | GORILA I has `KI-RA 5 J` on physical line 5. | Neither KI-RO nor a value other than 5 + J should be substituted into the direct transcription. |
| Intermediate entries | `*188 13` and `DA-KU-NA 1` intervene. | The proposed first/later difference relation skips other quantities and therefore requires an account-scope argument. |
| GORILA V line-2 correction | The normalized correction includes PA₃ followed by DA-KU-SE-NE and a final bracket-like element. | Its precise sign/damage typography should be checked independently before claiming that the first word is fully closed. The numeral correction alone already prevents promotion of the exact equality. |

GORILA line numbering is physical, unlike the seven tabular “lines” on lineara.eu. The first amount belongs to 2–3; the repeated later label belongs to 4–5; KI-RA is at 5. These conventions must not be mistaken for conflicting tablet layouts.

## The published additive rival

Facchetti separates BA/PA₃ as a heading because of the space and damage before DA-KU-SE-NE. He adopts `[1]8 J` for the first amount and interprets the entries as quantities assigned to named recipients, including KI-RA. His proposed total is **18½ + 13 + 1 + 1 + 5½ = 39**, one unit short of the heading's 40; he acknowledges that discrepancy and offers a residual or calculation error. He also suggests that writing DA-KU-SE-NE a second time could correct an earlier entry. None of these semantic or restoration choices is accepted here. They matter because they show that the layout and repeated word do not uniquely compel a remainder construction.

Uchitel's Table 7 uses `[ ]6 J` and the two DA-KU-SE-NE occurrences but transcribes the last term as **ki-ro**. The primary edition and current digital record have **ki-ra**. His table is therefore not an independent verification of KI-RA's spelling, and his proposed Hurrian merchant etymology cannot establish identity or role.

## Decision for the research ledger

- Retain `6½ = 1 + 5½` as a **conditional arithmetic observation** under the original conventional reading, absence of additional leading numerals, the PA₃ separation, and a common quantity scope.
- Add the explicitly published `]8 J` alternative and Facchetti's restored `[1]8 J` model to the competing readings. Do not report 8½ or 18½ as established.
- Downgrade “KI-RA is the difference/remainder associated with DA-KU-SE-NE” to a **hypothesis under test**. The primary-source audit does not validate it strongly enough for a lexical definition.
- Keep the secure record at the surviving/reconstructed sign level; do not select the reading because it yields the desired equation.

No action or participant role has been independently established by this tablet audit.
