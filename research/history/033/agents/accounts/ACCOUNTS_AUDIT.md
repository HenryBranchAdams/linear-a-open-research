# HT 86 / HT 95: archaeological and scribal linkage audit

Iteration 33 · 16 October 2026 · parallel accounts workstream

## Result

**The two objects share a source-defined archaeological deposit, but no independently established same event or directed transaction was recovered.** Their common findspot is Casa del Lebete, Room 7. This supplies an external boundary for the parent iteration's within-deposit comparison. It does not make the repeated labels recipients, providers, or present personnel. The source investigation also blocks a stronger shortcut: HT 86 has an original published Hand 6 attribution; HT 95's corresponding field is blank. A separate scholarly comparison tentatively distinguishes their hands.

This is newly recovered project metadata and a source-provenance improvement. It is not a novel archaeological discovery, a new 20:10 calculation, or a decipherment.

## Comparison frame recorded before the new source retrieval

`PREDECLARED_DISCRIMINATORS.md` specifies observations that could distinguish incoming contributions, outgoing issues, assessments, attendance, and reserve accounts. They require a physical or independently interpreted link: for example an identified consignment and destination, an independently established quota unit, or a dated sequence of known stock operations. A storeroom, uniform quantities, or personal-name-like strings alone do not pass that gate.

This is an internal predeclared frame for an already selected historical target, not formal external preregistration or a prospective held-out experiment.

No test of the inherited constant vectors was rerun. The root agent owns the separate comparison conditional on the newly recovered deposit inventory.

## 1. Archaeological deposit

Montecchi's 2019 monograph extract, English abstract p.418, places HT 85–113, HT 113ter and HT 154A in Room 7 as certain, with additional hypothetical assignments. It separately lists Room 9 and four ambiguous fragments. Its discussion considers a common upstairs shelf origin plausible; recovery locations may differ from original storage/use locations. The complete room inventory and author-assigned certainty levels are in `findspot_metadata.json`. Chapter II and the excavation-notebook appendix were not obtained in full. [S1]

**Source-version control:** the earlier classification paper places HT 122 in Room 7 (2010, p.22), while the 2019 inventory places HT 114–123, including HT 122, in Room 9 as certain. This iteration uses the 2019 inventory consistently. The older and newer assignments are not combined. [S1, S4]

The newly useful distinction is therefore **same recovery group versus same event**. A destruction deposit can contain records of multiple dates, purposes, and administrative stages. The shared context can constrain which other tablets make appropriate comparison records. It cannot establish that one tablet's amount was paid against the other.

The source's `HT154` and `HT154A` are distinct entries, not opposite faces: the original concordance gives HM 1370 and HM 1322 respectively. These labels must remain separate during corpus matching. [S3]

## 2. Hand attribution

GORILA V p.83 identifies L. Godart as responsible for its scribal attributions. The table on p.85 assigns HT 86 to **6 HT** and leaves HT 95 blank. On p.86, HT 120 and HT 123 are also assigned to 6 HT. For all 31 source-certain Room 7 entries, `scribe_metadata.json` preserves the printed attribution or blank: 18 are assigned and 13 are unassigned in this table. This count describes table coverage, not the ancient number of writers. [S3]

Montecchi's earlier classification study, p.22 item 4, groups HT 86/95 by Room 7 and account format while tentatively judging them to be by different hands. Its p.15 states that the attributions follow Godart and rejects Militello's 1989 revisions. The author's current description says the classification was subsequently revised in the 2019 book. Accordingly the tentative difference and its version are retained rather than upgraded to certain different-person identity. [S4]

A blank cannot be treated as a common anonymous hand. Nor can HT 95 inherit Hand 6 because its words overlap with HT 86. A target comparison conditional on both tablets sharing a known hand cannot presently be constructed from this evidence. HT 120/123 are independently selected palaeographic comparanda, but same-hand attribution still supplies neither chronology nor transaction direction.

## 3. Physical form, period, and reuse

The original plates identify HT 86 as HM 1328, measuring 5.80 × 8.50 × 1.00 cm, and HT 95 as HM 1320, measuring 4.50 × 6.90 × 0.90 cm. HT 95's plate note reports a hole in the lower edge 1.10 cm from the left edge, and a possible upper-edge hole 2.10 cm from the left edge. No function is assigned here. A cropped note is retained alongside the unchanged original page. [S2]

The normalized editions were re-viewed as reproduction: HT 86a has two blocks separated by a line and different grain compounds; HT 86b is identified as a palimpsest; HT 95a has erasures, and HT 95b line 2 remains a difficult sign with alternatives. These observations preserve the inherited uncertainty over a common commodity/unit and account scope. Neither erasure supplies a readable earlier complete account that orders HT 86 against HT 95. [S2]

SigLA identifies both objects as tablets of LM IB, with measurements matching the edition. This is a period-level association. The retrieved document pages do not display a finer room or scribal attribution field. SigLA and GORILA are not counted as independent ancient attestations. [S5]

The physical hole on HT 95 is a potentially useful future material question, but it is not evidence that this object was a shipment tag, that it was threaded to HT 86, or that its listed quantities moved in a particular direction. The bounded search did not locate an original study establishing such a function specifically for HT 95.

## 4. Administrative-context claims remain hypotheses

Militello's 2011 repository abstract reconstructs two boxes/chests in one Casa del Lebete office and discusses movements to and from the Bastione granary. It does not give a signed direction for HT 86/95. The repository marks the article PDF as restricted to archive managers, so this audit uses the public abstract and makes no claim to have checked its full argument. [S6]

Incoming deliveries and outgoing issues both fit a granary administration. Assessments or allocations can also be written in such an office. The physical setting therefore does not select one of the predeclared rivals. The proposed original upstairs context and competing depositional reconstructions further prevent treating the recovery room as the location of each recorded operation.

## Disposition against the research gate

| Gate | Result |
|---|---|
| Independently selected document group | **Improved:** author-defined Room 7 recovery group available with explicit uncertainty classes. |
| Same historical event | **Not established:** no dated join, docket, seal, sequence, or other event-level bridge recovered. |
| Same hand | **Not established for this pair:** HT 86 assigned; HT 95 blank; scholarly tentative distinction preserved. |
| Common commodity and unit | **Still conditional:** distinct compound signs and HT 95b's difficult sign prevent an unqualified match. |
| Identified role or action | **Not established:** no acquired observation distinguishes giving, receiving, assessing, attending, or storing. |
| Replication of a translated construction | **Not reached.** |

The positive contribution is a defensible comparator population and an audited limit on hand evidence. Any within-Room 7 exceptionalness result concerns lexical co-membership within an archaeological group. It does not orient a transaction or prove that the strings name individual people.

## Files and reproducibility

`findspot_metadata.json` contains all certain, hypothetical, and Room 7/9 ambiguous assignments from the accessed 2019 source. `scribe_metadata.json` contains the original table's Room 7 coverage and Hand 6 peers. `observations.json` separates source observations, interpretations, and missing gates. `source_ledger.json` records exact pages, URLs, access type, and source dependencies. Raw HTML, publisher images, corrected page labels, and download hashes remain in `raw/`; inherited source files remain under `inherited/`.

Run `python3 audit_metadata.py` to reproduce the metadata coverage and raw-file integrity report. This verifies transcription-set coverage and acquired file integrity; it cannot validate the source authors' archaeological or palaeographic conclusions.

## Sources

- **S1 — Montecchi 2019:** *Contare a Haghia Triada*, English abstract, printed pp.417–418. [Author's 16-page extract](https://www.academia.edu/40193811/Contare_a_Haghia_Triada_Le_tavolette_in_lineare_A_i_documenti_sigillati_e_il_sistema_economico_amministrativo_nel_TM_IB). Only the accessed extract is evidence here.
- **S2 — Godart and Olivier 1976:** *GORILA I*, printed pp.134–135 and 154–155. Publisher images: [HT 86 photo page](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=170&volume_number=21), [HT 95 photo page](https://cefael.efa.gr/detail.php?actionID=page&issue_number=1&serie_id=EtCret&site_id=1&sp=190&volume_number=21). Exact image URLs and hashes in acquisition logs.
- **S3 — Godart and Olivier 1985:** *GORILA V*, printed pp.82–83, 85–86, general concordance and column definitions. [HT 86/95 attribution page](https://cefael.efa.gr/detail.php?actionID=page&issue_number=5&serie_id=EtCret&site_id=1&sp=137&volume_number=21). Attribution author stated as L. Godart. Publisher scan numbers differ from printed pagination.
- **S4 — Montecchi 2010:** “A Classification Proposal of Linear A Tablets from Haghia Triada in Classes and Series,” *Kadmos* 49, pp.11–38, especially pp.15, 17, 22. [Author copy](https://www.academia.edu/566827/A_Classification_Proposal_of_Linear_A_Tablets_from_Haghia_Triada_in_Classes_and_Series). DOI [10.1515/kadmos.2010.002](https://doi.org/10.1515/kadmos.2010.002); online publication 28 April 2011, 2010 imprint retained.
- **S5 — Salgarella and Castellan, SigLA:** [HT 86a](https://sigla.phis.me/document/HT%2086a/), [HT 95a](https://sigla.phis.me/document/HT%2095a/), corresponding verso pages and database help. Live metadata captured 16 October 2026.
- **S6 — Militello 2011:** “Ayia Triada tablets, findspots and scribes. A reappraisal,” *Pasiphae* V, pp.59–70. [Institutional repository abstract](https://www.iris.unict.it/handle/20.500.11769/31902). Full article not accessed.
