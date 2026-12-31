# Restart · after Campaign 049 · 12 December 2026

> Historical instructions for the original checkpoint. For this public checkout, follow the [current reproduction guide](../README.md).

Use the full portable Linear_A_Research_Current.zip through 049. The compact campaign packet contains outputs and most analysis inputs, with older source snapshots in the full checkpoint. Run these from the unpacked full root. Run regenerating analyses on a disposable copy.

```bash
python3 -B verify.py
python3 -B iterations/049/reader/read.py HT94a
python3 -B iterations/049/reader/order.py KH11
python3 -B iterations/049/newtest/joint.py | cmp - iterations/049/newtest/joint.json
python3 -B iterations/049/analysis/stress.py | cmp - iterations/049/analysis/stress.json
python3 -B iterations/049/reader/read.py KH7a
python3 -B iterations/049/reader/read.py KH11
python3 -B iterations/049/analysis/transfer_kh.py | cmp - iterations/049/analysis/transfer_kh.json
python3 -B iterations/049/reader/read.py HT123+124a
python3 -B iterations/049/reader/read.py HT116b
python3 -B iterations/049/analysis/check.py
python3 -B iterations/049/pairs/audit.py . > /tmp/c049-pairs.json
cmp /tmp/c049-pairs.json iterations/049/pairs/results.json
```

Read REPORT.md, analysis/ELEVEN.md, newtest/JOINT.md, newtest/HT94.md, analysis/ORDER.md, newtest/bcontrol/CHECK.md, analysis/KHANIA.md, khcheck/EXTEND.md, khcritic/LOCATORS.md, analysis/CONTROLS.md, further/REPORT.md, ht8audit/NOTES.md, analysis/REVERSE.md, p20audit/NOTES.md, analysis/CHAIN.md, analysis/FOLLOWUP.md, analysis/FORMS.md, pi/LEDGER.md, reader/README.md and the root NEXT.md. Inspect the branch reports for precise source URLs. No need to reconstruct the history from chat. Prior claims, registry prefixes, raw index, dated source access and verifier are preserved. No external action or subsequent run is active.

**First test for C050.** Resolve the common-unit assumption before using a recovered count as validation. First examine records pairing bare *303 and *303+D on one continuous surface, with independent proof that the same quantity or vessel is being counted. KH 6 and KH 9 are damaged, both exposed. Look for a corrected or additional edition outside the C047 index. Compare a fixed multiplier or different unit with a product modifier, a separate category and transfer in either direction. No ratio may be assumed from shape alone. A second test is to secure an independent observation of the terminal D on HT 94a.5 (HM 1316) and the uncertain J. GORILA I 150–151, V 73 and 317, Montecchi 2019 p.176 and fig.21 on printed p.428 are exposed. Check an unannotated source. D = ⅙ with a bare ending predicts two mixed sums of ⅔ under equal weighting. DD continuing the last D defeats that equality. Do not treat the 11 as a secure category heading or the quoted wine supplements as observations.

If those sources cannot be advanced, use the list-order test to select another intact non-HT archive with AB30 and AB131. Register adjacency, direction and predicted presence separately. The strict index has only KH 11 outside HT. Keep the Pylos reversal and the sorted-list rival. Do not select a pair with knowledge of its order.

**Direct count check.** Compare a new image or cast of Khania M. 7 with the known fracture map at .5 and the right end of .1. Seek the source photograph of figure 30 by Mavrommatis, or pre-join material from the 1973 Katre Street excavation. Both low-resolution museum guide versions and GORILA III have already been checked. Mask the candidate rates and have separate readers count only surviving strokes. Test for a second vertical on .1, extra tens below the surviving ten and the limits of .5 before inferring a continuation. Distinguish lost clay from an intact unwritten surface. External contact still requires separate authorization.

If no further image is accessible, check post-GORILA Khania fragments specifically for a physical right join to M. 22, or another complete SU n *303+E amount. A left join to KH 23 would not help the amount. At E = ¼, J = ½ and with common K and L₂ shares imposed on SU 3 and the three KH 7a groups, an amount below ¼ for SU 7 would pick 38 from the three candidates. Flat 1/20 per SU predicts 7/20, while copying K L₂ on the reference scale gives 3/20. Mixing goods can decouple the two quantities. Freeze the measurement prior to opening new evidence. A second count with the same sign order on its own cannot identify the participants.

The photographic dot classifier suggested at the previous freeze has now failed transfer. Use a new scale or independent surface evidence for HT 123b, not additional thresholds on the same scan.

An independent sign-order comparison A vs F would separate two narrow models on HT 123b. Preserve the simpler one-omission escape. The plaster test on HT 8 instead needs an independent reason for the middle multiplication across the two sign forms or a second numerical example with the same symbols. No fresh confirmatory case is reserved. Read pi/PRE15.md through PRE46.md before treating an item as new.

1. **HT 123+124a, HM 1367+1371.** Separate the state of the clay at a.4, a.5 and a.9 from the values assigned to marks. The GORILA and SigLA images have been checked. Seek a different source, ideally an independently illuminated image or early cast that preserves a continuation beyond the last six or separates A from X. Do not count online mirrors as new observations. Use GORILA I 210–213, V 74, 316, 321, 324, Montecchi 2019 pp. 146–148. Direct-sum, whole credit by row and whole credit after pooling predict 4⅔, 6, 5 under the illustrative calibration. A fractional continuation after six kills both integer readings. If the edge is physically missing, shift to a second account with a carry. Recheck the older C045 H candidates against any new reading.
2. **Physical batch.** The GORILA II reverse drawings have been checked. Get a second view and independently transcribe the backs of HMs 452/5 and 452/30, HT Wa 1517 and 1226, without the seal-side information. Verify AB81 vs AB41 and the accession labels, disputed in the 2021 study. Then mask the backs for a separate examination of temporary defects. Opposite signs in a verified interval defeat deterministic one-mark-per-stamping-interval. Similar orientation alone is insufficient. Use replicate/notes.md and seals/revisions.csv.
3. **Manufacture versus dispatch.** Pursue a specimen-specific ceramic fabric or provenance assignment for HM 3915 and physically comparable controls. Find independent sign evidence for the third mark of PH Wa 32. Do not treat a conjectural place name or contents of an adjacent jar as the evidence. See vessel/ and epigraphy/.
4. **Other genres.** Seek additional physically mapped U NA (RU) KA objects outside pi/key.json. Record exact placement, secure signs, restoration, available space and hand. Keep PK Za 12, IO Za 2 and KO Za 1 exposed. Retest both directions and nearest-length copying before adding grammatical meaning.

No candidate has passed the independent action-and-participant threshold. The old queue is available for genuinely new evidence. The next numerical campaign ID is 050. It has not been opened in the saved state.
