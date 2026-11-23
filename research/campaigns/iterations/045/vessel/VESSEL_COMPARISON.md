# C045 vessel investigation: narrower material diagnostics and an index correction

Date: 2026-11-11. Investigator: `/root/vessel_semantics`.
Starting state: C044, repository `62064db9a1e07916959930ac7a8bec97434e2cdb`.

## Result

**Retain a bounded visual preference for the bronze-cauldron prototype, but narrow the reasons for that preference.** An exactly identified ceramic bowl now supplies the shallow, rounded, three-legged form that the C044 local kiln fragment could not supply. Its handle arrangement and support outlines remain different from the target sign. A second, independently catalogued ceramic pot establishes that vertical handles and thin oval leg sections are also compatible with clay; its complete drawing remains unacquired. Neither comparator demonstrates the whole target combination, and neither links A410 to counted ceramic objects.

The useful change is a restriction on the argument: **shallow rounded body, tripodal support, vertical handles in the general sense, or thinness in one leg-section dimension cannot individually carry a metal-exclusive inference.** The remaining direct visual comparison concerns the specific configuration of above-rim loops with relatively straight supports. Its force also depends on whether the stylized sign constrains the material extension of the category. C044 already retained that qualification; this run provides better concrete ceramic evidence for retaining it.

A separate reproducible index audit resolves the apparent increase from one to three A410 attestations: the three-row newer index contains HT31 and two identical, explicitly unread placeholders for the **same** Knossos ring. This is not three independent edited witnesses. PU-KO still has only HT31 as an exact-word match in both exposed corpora. Its heading-versus-first-entry scope is not resolved by the distribution.

No action, direction of transfer, maker, owner, or recipient has been recovered.

## Prospective criteria and exposure

`CERAMIC_COMPARISON_BRIEF.md` was written before inspecting either new ceramic candidate's pixels. It fixes body, handle configuration, supports, preservation, and extra features. It was not edited after inspection. Selection was source-led: the investigator had read C044 and searched for explicitly catalogued features relevant to its strongest material comparison. This is neither a random archaeological sample nor unused linguistic validation. The candidates' identities/materials were known at selection, so the comparison is feature-first, **not genuinely blinded**.

The investigator subsequently inspected the real pixels of Knappett2025 Fig9a, Vandenabeele1974 Figs2/21, and GORILA I printed58–59. Root independently inspected the same ceramic figure and GORILA control and concurred on the visible feature contrast. Repeated reviews do not multiply the objects.

## Exact objects and feature matrix

| Feature | HT31.1 target | Malia Quartier Mu3068 | Knossos MMIIA532 | Pefka534 = PAI616 |
|---|---|---|---|---|
| Evidence inspected | Published photograph and drawing; GORILA whole tablet | Published object photograph | Excavation drawing reproduced in a later paper | Catalogue text only; Fig71 not acquired |
| Body | Shallow rounded basin | Shallow rounded basin | Shallow rounded open bowl | Globular, with inward rim |
| Handles | Two upright loops rising above rim | Three upright loops; count differs from sign | Horizontal handle on body side; no pictured pair of upright rim loops | Vertical handles joining rim and body; exact elevation and loop configuration unresolved |
| Supports | Three long approximately straight strokes | Three long slender legs | Three tapered/splayed supports; one complete outline and two lower portions dashed | Three legs described with thin oval sections; projection and relative length unresolved |
| Preservation caution | Drawing interprets incisions; stroke width is not leg cross-section | Photograph is not a fresh autopsy | Dashed portions are reconstruction, not extant observations | Almost complete according to catalogue; absence of inspected drawing prevents a full preservation check |
| Outcome | Comparison target | Closest inspected combined form | Positive partial ceramic match; not complete match | Positive component evidence; complete-form comparison unresolved |

**Primary image locators.** Vandenabeele1974, *BCH*98.1, pp18/21, Figs2/21 (710px public page previews, hashes exactly matching the C044 manifest). Knossos532: Macdonald and Knappett2007, *Knossos: Protopalatial Deposits in Early Magazine A and the South-west Houses*, Fig3.32 no532, reproduced in Knappett2025 Fig9a, DOI10.1177/13591835251390166. The published caption dates it MMIIA. Figure9b is a different Palaikastro jar and is not the shallow-bowl comparator. Pefka534: Betancourt and Brogan, pottery chapter in Apostolakou, Brogan and Betancourt eds, *Alatzomouri Pefka* (copyright2020; distributor publication2021), p73, Fig71.

### What the new comparison changes

The ceramic shallow bowl is much more informative than a generic tripod reference or an incomplete cylindrical waster. It establishes a concrete alternative for the target's body shape and three-support construction. Its support length is not negligible relative to its bowl; this is a reason to avoid reducing the contrast to “ceramic pots have short legs.” The difference retained here is configuration, particularly horizontal attachment versus upright rim loops, and splayed/tapered versus approximately straight support depiction.

The Pefka description is a second control against overgeneralization. The pottery is explicitly a coarse red fabric and the catalogue reports vertical handles and thin oval leg sections. That does not make it an above-rim-loop cauldron. “Thin oval” concerns a cross-section, while the target presents a highly simplified projection. The two observations should not be silently equated. The text also says globular body, which limits the body-level match, but a final whole-form verdict requires the missing drawing.

It would be invalid to manufacture a composite ceramic rival by taking the body from Knossos532 and the handles/sections from Pefka534. The hypotheses concern a combined form on an object. Conversely, it would be invalid to call Pefka534 a failed candidate simply because its figure could not be acquired.

### Does this reverse C044?

No complete ceramic match has been demonstrated, so the nearest **inspected** combined-form comparison remains the bronze. That is enough to retain C044's conditional visual preference; it is not enough to strengthen a material-exclusive semantic reading. The round basin and tripod construction contribute less to material discrimination now that a direct ceramic counterexample is on record. The handle/support combination carries the residual preference, with no calibrated likelihood or exhaustive ceramic census.

The two-versus-three handle discrepancy in the bronze comparator remains a real difference. The new bowl does not explain it, and the discrepancy does not itself establish cross-material sign use. The conventional material-neutral category rival therefore survives. A pictorial prototype and the actual material range of objects that a sign could count are distinct claims.

For the administrative hypothesis, an exclusively ceramic kiln consignment remains incompatible only **if** the sign is independently established as restricted to bronze and the tablet is linked to that consignment. This run supplies neither premise. It does not select inventory, production, order, receipt, allocation, or issue.

## A410 corpus crosswalk and the Knossos ring

Reproducible command:

```sh
python3 a410_crosswalk_audit.py \
  --frozen /workspace/scratch/d054f73438ae/linear-a-open-research/research/campaigns/corpus/discovery_snapshot.json \
  --newer navarre-corpus/linear_a/data/corpus.json \
  --output A410_CROSSWALK_RESULT.json
```

The newer derivative is `Navarre-AI/linear-a` commit `e4cb48bce98ba9f0979511774b5fa4338e64be35`. It is a discovery guide, not a primary edition. Input SHA256 values and selected records are in the result file.

| Query | Observed output | What the count means |
|---|---|---|
| Frozen exact token `*410-VS` | HT31 | Correct scope for the literal token; not a complete pictorial-sign census |
| Frozen raw U+106AA | HT31; KNZg57a | Ring raw layer differs from its generic `VAS` transliteration |
| Newer raw U+106AA | HT31; KNZg57a; KNZg57b | Three rows, two parent carriers; ring rows identical and flagged unread/unpublished |
| Exact PU-KO word | HT31 in both | No additional distributional contrast is exposed by these data |

The primary control is Kanta, Nakassis, Palaima and Perna's Anetaki overview, pp38–41. It describes a tripod on the ring's FaceA without an attached syllabogram, whereas some other vessels carry ligatures. The overview distinguishes the ring KNZg57 from handle KNZg58, and notes absence of numerals on the ring. It does not provide an independently established material referent or a complete sign-by-sign edition sufficient to turn both derivative placeholder rows into attestations. Its ritual interpretation is the authors' interpretation, not an independently translated transaction. The source was already in the project's C042 record; its reinspection is a **control**, not a newly discovered ancient witness.

This resolves the misleading index lead but does not settle PU-KO. A tripod depiction without an attached syllabogram does not identify the meaning or scope of a separate word on HT31. Both the heading and first-vessel-qualifier readings remain open. Inferring “bronze” from the picture and then using that gloss to confirm the picture's material would be circular.

## Access work and evidence boundaries

The direct image route for Knappett2025 initially failed at the publisher. The ordinary public PMC page loaded in the browser, exposed Figure9, and its visible image URL yielded a valid57,746-byte JPEG. Actual pixels were inspected in the browser and again locally. Browser downloadMedia timed out; that attempt is not counted as a file acquisition. A nominal PMC PDF request returned HTML, which was renamed with `_FAILED.html` and is not represented as a PDF.

Pefka534 remains at source-text status after materially different lawful routes: indexed institutional full-book PDF (web17.4MB size limit; direct download403; browser client block), author-hosted UT Austin excerpt (acquired, but lacks Fig71), author Academia profile (metadata without the required figure), and publisher-linked Google Books preview (unusual-traffic verification loop). No CAPTCHA was solved, no paywall bypassed, no author contacted, no purchase made. These route failures do not bear on the archaeology.

Duhoux2003, *Un nom du “bronze” en linéaire A ?*, *Briciaka/Cretan Studies*9,17–26, §4.1.2 remains unacquired. The exact ResearchGate record's current public retrieval fails. This is an outstanding source, not repeated evidence for or against the material hypothesis.

## Continuation gates

The next vessel-specific decision should be triggered by one of three concrete additions:

1. Pefka Fig71 with sufficient preservation information, or another exact ceramic specimen preserving the whole feature combination. This can change the comparative prototype preference.
2. An edited A410 occurrence with independently established material of its actual referents. This tests the semantic category's material range more directly than shape comparison.
3. An exact tablet–object–event relationship. This is required to advance an administrative action and its participants.

An additional generic tripod, another inaccessible mirror, or another raw index count without a primary crosswalk is not such an addition.

## Source and file pointers

- Original target and bronze comparison: https://www.persee.fr/doc/bch_0007-4217_1974_num_98_1_2094 ; local `Vandenabeele1974_p18.jpg`, `Vandenabeele1974_p21.jpg`.
- GORILA I: https://lineara.xyz/papers/GORILA-Vol1.pdf ; source held by corpus agent; local selected renderings `GORILA_I_HT31-094.jpg` / `-095.jpg` are printed58/59.
- Inspected ceramic comparator and caption: https://pmc.ncbi.nlm.nih.gov/articles/PMC12662597/ ; local `Knappett2025_Fig9_PMC.jpg`.
- Indexed Pefka catalogue: https://repository.cyi.ac.cy/bitstream/CyI/1134/1/AlatzomouriPefka_9781623034252.pdf ; p73/534 text only. Local `Pefka_Palaima2020.pdf` is a different-scope excerpt, not the full monograph.
- Primary ring overview: https://ejournals.lib.uoc.gr/Ariadne/article/download/1841/1751/3474 ; local `KantaEtAl2024_Anetaki.pdf`.
- Machine-readable acquisition state: `SOURCE_LEDGER.json`; index calculation: `A410_CROSSWALK_RESULT.json`.

Raw publication images and PDFs are private research source captures. This packet does not authorize republication of third-party illustrations in a public repository.
