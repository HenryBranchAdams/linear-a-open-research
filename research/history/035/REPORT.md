# Linear A — Iteration 35

## A material constraint on inscription timing, with participant roles still unresolved

**Completed research date: 17 October 2026.** This iteration follows the proposal to connect a stable written designation to an independently constrained event or participant relationship. Four parallel workstreams investigated material traces, linked sealings, transported objects and source/implementation review.

**The strongest result is a restricted physical exclusion for THE Zb13, an inscribed and stamped jar rim from Akrotiri.** The original publication places an inscription phase before the vessel's firing. A history in which the whole surviving inscription was first created after receiving an already fired vessel conflicts with that evidence. This does not exclude a recipient designation, a commission for a recipient, later acceptance or delivery, or later additions to individual components. No construction has yet independently established a linguistic action and its participant roles. [REV35-S04, p219; independent timing review]

The principal advances are a physical-order constraint, a critical correction layer for the jar's normalized reading, exact sealing-object crosswalks, direct original support for PHWa32's AB53 source branch, and clearer limits on archaeological and analytical provenance. These are new results for this project from previously published objects. They are not claims of bibliographic priority or newly discovered inscriptions.

## 1. THE Zb13: what the vessel's manufacture can establish

### Exact object and evidence

**THE Zb13 = Akrotiri A8534 = Karnava's catalogue I2.** It is a pithos rim with incised signs and repeated seal impressions. It is distinct from THE Zb6 and from hanging nodules N69 and N70. The complete first edition—Karnava and Nikolakopoulou, *SMEA*47 (2005), pp213–225—was recovered from the public journal archive; the later Akrotiri monograph and Notti's reassessment were also inspected. [REV35-S01; REV35-S03; REV35-S04]

The first edition reports paint within incisions, impressions preceding paint, and plastic deformation that disrupted some signs and exposed clay beneath the paint. These observations supply the following restricted order. They remain the original investigators' material observations; examination of the publication is not a fresh autopsy of the object. [REV35-S04, p219]

```mermaid
flowchart TD
    I["Inscription phase"] --> P["Paint application"]
    S["Seal impressions"] --> P
    P --> D["Wet-clay deformation"]
    D --> F["Firing"]
```

The graph deliberately has no required order between all individual incisions and all impressions. The first edition qualifies its proposed full sequence and allows staged execution; the later monograph considers possible interleaving. A phase-level account does not independently date every shallow numerical stroke. [REV35-S04, p221; REV35-S01, p176]

### The specific rival that fails

The tested rival says that the **whole surviving inscription was first created after the vessel's original firing**, for example as a fresh entry on receipt of that finished vessel. It requires firing before the inscription phase. The material account requires the reverse. That is the contradiction; a proposed translation supplies none of its premises.

| Interpretation | Consequence of this evidence |
|---|---|
| Whole inscription first created on receipt of an already fired vessel | Contradicted by the source-supported prefiring phase |
| Maker or workshop record | Compatible; not identified as the correct role |
| Intended recipient or commissioned destination designated before firing | Compatible |
| Recipient involved before firing | Compatible |
| Planned contents, capacity, category or account designation | Compatible |
| Later delivery, acceptance or use without first creating the whole text then | Compatible |
| One writer, several writers, or a writer distinct from the sealer | Not decided by the observed order |

This is useful because it removes a precisely specified production history. It is insufficient to translate an action or assign participants: several different role interpretations predict the same prefiring writing. Compatibility in the table is a source-reviewed possibility, not a probability calculated by the program.

### What the computation actually does

`code/production_order.py` reads four source-coded precedence edges and checks whether a proposed additional order creates a conflict. It reproduces the prefiring path and the contradictory postfiring rival. Removing the seal-to-paint edge leaves that contradiction intact; removing any of the three edges on the inscription-to-firing path removes the contradiction from this minimal encoding. These are dependency diagnostics, not reasons to discard the observations.

The computation does not count possible ancient histories, infer roles, fit numbers or test a language. The candidate and rival were selected during source exploration, so this is retrospective consistency, not a held-out prediction. The original-source challenge and the independent implementation review are recorded separately. Action, participant-role and quantity fields remain null. [Data and results: `data/production_order.json`; `results/production_order_results.json`]

## 2. The jar's normalized inscription is not a secure participant designation

The frozen index gives `QI-VIN+TE | 120 | KA-A-SI-TE | 120`. The raw entry is preserved exactly. The critical sources expose uncertainties suppressed by this compact form, so it cannot become an assured name, a pair of equal accounts or a stock calculation.

| Component | Source control retained in the critical overlay |
|---|---|
| Initial sign | First edition's AB21 identification is doubtful; relative addition time is uncertain |
| A588 ligature | Best-supported shared component; its modifier remains semantically unassigned |
| Horizontal strokes | The proposed 120 is uncertain and may be a later addition |
| Following outlined sign | Competing syllabogram and numeral interpretations affect the word/number boundary |
| Remaining group | Tentative identifications and erased/unreadable components prevent a secure complete four-sign designation |
| Trailing120 in the frozen index | No corresponding second numerical entry appears in the inspected first-edition transcription |

The first edition reports an alternative reading yielding220; Notti proposes a correction involving 100. These remain competing readings, not demonstrated changes in ancient stock. A correction on a document would still need an independently identified accounting event and unit before it could establish receipt, issue or loss. [REV35-S04, pp219–221; REV35-S03, pp3,5]

A588 is a better starting point for comparison than the normalized supposed name. It does not identify an actor or what that actor did. The unsuccessful contents analysis reported in the first edition also prevents presenting chemically confirmed wine as an external anchor. The reported lower bounds for impressions and strokes do not establish a one-impression-to-ten-units equation. [REV35-S04, pp214,216; REV35-S01, p176]

The source's identifiable inscription endpoints do not restore its damaged middle. The three/four-joined-sherd wording variation between the monograph discussion, its catalogue and the first edition is retained as a source distinction; it does not create multiple objects. Full component observations and source typography qualifications are in `agents/review/THE_Zb13_CRITICAL_OVERLAY.json`.

## 3. Linked sealings: exact objects improve, direction remains open

### Hagia Triada and Zakros

Montecchi discusses a device shared by CMSII.6 no68 and CMSII.7 no45, with RO on HT Wa1117, HT Wa1118 and ZA Wa36. Original GORILA pages and explicit Arachne catalogue fields now establish a more precise object crosswalk. The link used to select this packet is the published seal relation, not an assumed meaning of RO. [ROOT35-S01, pp4–5; P35-S09–S10; SR-S08–S09]

| Inscription | Older GORILA inventory | Modern inventory | Published CMS group |
|---|---|---|---|
| HT Wa1117 | HM T31.1 | HMs1660 | II.6 no68 |
| HT Wa1118 | HM T76.1 | HMs1668 | II.6 no68 |
| HT Wa1031 | Retained in the original plate/addendum | HMs1715 | II.6 no68, with third-impression qualification |
| ZA Wa36 | Not established here | HMs94 | II.7 no45 |

Several limits prevent a directed shipment inference. The clay resemblance is macroscopic. The original CMS catalogue's indexed findspot includes uncertainty and alternative Aj.Triada provenance, while the modern database gives an unqualified HouseA/RoomVII field. The full original CMS pages were not obtained; the source ledger labels the inspected material as indexed excerpts. A historical museum allocation error remains a live rival. [ROOT35-S01; ROOT35-S02; SR-S09]

The recovered original 1903 report explicitly counts three examples at column36 no13. That does not close the later census: a fourth later find or an identification difference is still possible. Its exact mapping to modern CMSII.6 no68 remains dependent on the later discussion, because the acquired Arachne bibliography does not independently supply it. [ROOT35-S03]

HMs1715 has a further preservation qualification: Montecchi calls it a fragment and describes a poorly preserved impression, whereas Arachne labels the carrier complete. The discrepancy remains unreconciled: distinguishing carrier from impression is necessary, but does not by itself explain wording that refers to both. Shared comparative photographs in carrier-linked image series likewise cannot automatically be assigned to one object. The associated material description of a seal stone is not a chemical analysis of sealing clay. [ARC34-S01, p296; SR-S08–S09]

The object crosswalk is therefore useful evidence about a published device-use group. It does not establish one person, a stable historical referent for RO, a sending institution or a receiving participant. The source's printed *03/RO mismatch is recorded without silently changing the sign-number system.

### A conditional sign contrast within the device group

The exact crosswalk prompted a bounded follow-up. Original GORILA V p141 explicitly assigns **AB01** to HT Wa1031; p144 places HT Wa1117 and 1118 in the isolated **AB02** range. The original object plates agree. This establishes a graphic-class contrast without depending on the frozen conventional DA/RO labels or assigning either sign a meaning. [SR-S10–S11]

If the current HMs1715 ↔ HT Wa1031 ↔ CMSII.6 no68 assignment is retained, the device group contains both AB01 and AB02. It is then a counterexample to a rule that each seal device always accompanies one fixed incised sign. This conclusion is **conditional on the third object's device membership**. Remove that poorly preserved impression and the clear pair is AB02/AB02; this particular counterexample disappears. [SR-S08; SR-S12]

This gives a precise dependency: retaining the three-object device group requires retaining its two sign classes. It does not prove how many people used the seal, whether the signs mark people or functions, or which transaction occurred. The authored comparison and exclusion sensitivity are in `data/conditional_device_sign.json`; the source argument is in the HTWa1031 addendum.

### PH Wa52 and the proposed Phaistos packet

The publisher-linked text extraction of Levi's original p105, type189/Inv689, enumerates **four sealings**. Hallager describes the inscribed nodule and the same seal on two small-box sealings without presenting a complete three-object census. These statements remain an unreconciled enumeration; this pass has not discovered a fourth object. Original Levi page images were not inspected. [SR-S01–S02]

Arachne links CMSII.5 no300 to unsuffixed HMs689 but does not expose the two individual box-sealing IDs or their reverses. Its generic negative inscription field does not override the published inscribed object. Thus the packet still cannot connect a written label to an independently reconstructed dispatch or receipt event. [SR-S04]

The related HMs789/CMSII.5 no205 records do not isolate the suffixed object in Flouda's 2024 discussion. The full article remains uninspected: the available author abstract and publisher metadata do not expose its complete argument, figures or object inventory. An administrator interpretation is not promoted from that abstract. [SR-S05–S06]

## 4. PH Wa32: a sharper reading conflict and a weaker findspot inference

The original GORILA V sign index now directly supports **58–67–53–59**, conventionally SU-KI-RI-TA: PHWa32 appears under AB53 on printedp220, and the AB59 index repeats the sequence on p238. This is more specific than a later phonetic spelling. These two entries repeat one corpus tradition; they are not two independent votes. Militello's later paleographic discussion also lists PHWa32 among AB53 attestations, without giving a target-specific explanation for the competing database reading. [P35-S01–S02]

The inherited SigLA record explicitly assigns AB60, conventionally RA. The retained disagreement is therefore **GORILA AB53 versus SigLA AB60**. The raw discovery snapshot itself retains SU-KI-RI-TA; no raw input was changed. No claim of an exact undisputed four-sign match, place identity or FROM/TO relation follows.

Girella's original context discussion, p78 n122, says the object's position was compromised by a **secondary LM I fill**. The source calls the object PH Wb32; that alias remains recorded. This makes Room10 an insecure anchor for its original use event. It does not redetermine the object's date or prove that it came from another place. [P35-S03]

Notti's complete 2025 abstract and the current project views supply no completed object-specific specialist material result or diagnostic attachment sequence in the inspected material. The three acquired photographs from that project page are only 98 pixels wide. Papyrus-like contact, attachment to a written support and the support's transaction role remain different questions. The original Fiandra 1994 and Militello 1994 chapters, and the newly pinpointed Militello 2002p67, remain access gates. These are bounded acquisition outcomes, not claims of global unavailability. [P35-S04–S08; P35-S11]

## 5. Akrotiri provenance: the missing join is object-specific

The transported-clay route was traced to exact hanging nodules rather than allowing a general import claim to attach to any inscription from Akrotiri.

| Object | Identifiers | What blocks a readable designation/provenance join |
|---|---|---|
| N69 | A8942; CMS V Suppl.3 no401 | Lower half missing; the monograph says its incision status cannot be known; no legible designation or exact analytical sample ID recovered |
| N70 | A11695 | Seal-impressed part lost; no legible designation or exact analytical sample ID recovered |

The monograph distinguishes macroscopic paste groups from scientific provenance and notes that detailed results of the later sampling programme remained unpublished in that account. The authors'2008 institutional report gives aggregate results but no per-object crosswalk in the inspected page. [REV35-S01, pp107–110,195–196,326–327; REV35-S02]

The earlier Müller 2005p789 citation was not independently recovered. It must not be silently equated with the later 2005–06 programme. Absence of that later sample table does not refute an earlier chemical attribution. The narrower result is that this pass has not joined a named readable inscription to an exact analytical sample and an independently located marking or dispatch event.

Even a future secure clay-source identification would locate the raw material before it located the writing event or a named sender. The possible movement of raw material, prepared clay, an unfinished tag and a sealed item would still require discrimination. No origin or destination role is assigned from the current packet.

## 6. Review, continuity and decision

The independent review checked the decisive physical/source claims, reconstructed the logical order without relying on the implementation, and challenged the component-level scope. The wording was narrowed to a prefiring inscription phase and the exclusion of a wholly postfiring first creation. The algorithm review tests software consistency; its QA case counts are not counts of ancient events or semantic evidence. The complete review records accompany the checkpoint.

The 1,721-record raw index remains byte-identical, with SHA-256 `9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b`. The exact Iteration 34 archive is preserved, including its historical chain. All 73 inherited claims, 22 experiments and 55 source/access entries remain unchanged as registry prefixes. New entries carry page-level evidence, rivals, access scope and reopening conditions. New full third-party publications and images are outside the portable archive; authored observations, public locators and digests are retained.

**Decision:** promote the restricted physical timing result and the source/object constraints. Retain null action and participant-role fields. The next semantic advance needs a stable component or designation with an independently discriminating relation, not merely another role-compatible paraphrase.

### Concrete continuation targets

1. **THE Zb13 and the cited KN Zb34 A588 parallel:** establish the exact component reading and its production/use context. Proceed to a role test only if an independently known manufacturing, commission, allocation or handling relation differs between rival roles. A repeated ligature alone will not do this.
2. **CMSII.6 no68 / II.7 no45:** original full captions, museum concordances, and object-specific provenance could resolve device membership and findspot. An independently located sealing event would then be needed to orient movement. Do not repeat the three-count argument as proof.
3. **PH Wa52/HMs689 and HMs789θ:** exact individual carrier IDs, reverses and the full Flouda article are the missing source inputs. A reconstructed closure/opening sequence would need an independent link to the inscription's referent.
4. **PH Wa32:** Fiandra 1994 pp15–26, especially17–20/fig3a–b; Militello 1994 pp27–30; Militello 2002p67; or a completed specialist publication exposing new contact/attachment evidence. A place-like reading alone cannot select FROM or TO.

Each route has a concrete reopening condition. Further work on the same evidence is deferred until it can discriminate a surviving rival.

## Selected primary sources

The complete source registry and branch ledgers give additional locators, access levels and hashes.

- **REV35-S04:** Karnava and Nikolakopoulou 2005, *A pithos fragment with a Linear A inscription from Akrotiri, Thera*, *SMEA*47,213–225. [Public publisher PDF](https://smea.ispc.cnr.it/wp-content/uploads/2016/02/Karnava-Nikolakopoulou_A-pithos-fragment-with-a-Linear-A-inscription-from-Akrotiri-Thera.pdf).
- **REV35-S01:** Karnava 2018, *Seals, sealings and seal impressions from Akrotiri in Thera*, CMS Beiheft10. [Institutional record](https://e-book.fwf.ac.at/detail/o:1267). The 2019 repository metadata is not treated as a new edition.
- **REV35-S03:** Notti, *Writing in Late Bronze Age Thera*, proceedings of the 2016 congress; publication year unverified. [Full proceedings paper](https://12iccs.proceedings.gr/uploads/077_A_Notti-Erika_%CF%84.pdf).
- **P35-S01:** Godart and Olivier, *GORILA V*,1985, printed220,238. [Original sign-index page](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=5&sp=272&max_image_size=1).
- **P35-S10:** *GORILA II*, printed15. [Original object plate](https://cefael.efa.gr/detail.php?site_id=1&actionID=page&serie_id=EtCret&volume_number=21&issue_number=2&sp=77&max_image_size=1).
- **ROOT35-S01:** Montecchi, *Mobility to, from and within Neopalatial Crete*. [Institutional proceedings PDF](https://flore.unifi.it/bitstream/2158/1265278/1/Montecchi_12ICCS.pdf).
- **ROOT35-S03:** Halbherr 1903, *Resti dell'età micenea …*, col36, no13. [Institutional digitization](https://tpsalomonreinach.mom.fr/s/TAPReinach/item/23159).
- **SR-S02:** Levi 1957–1958, *L'archivio di cretule a Festòs*, p105. [Publisher-linked volume text](https://www.academia.edu/35642052/Annuario_della_Scuola_Archeologica_di_Atene_e_delle_Missioni_Italiane_in_Oriente_vol_35_36_1957_1958_1958_). Enumeration checked in text extraction; page images uninspected.
- **SR-S08–S09:** [Arachne HMs1660](https://arachne.dainst.org/entity/1163630), [HMs1668](https://arachne.dainst.org/entity/1163638), [HMs1715](https://arachne.dainst.org/entity/1163667), [HMs94](https://arachne.dainst.org/entity/1164026). Catalogue fields remain subject to the source qualifications above.
