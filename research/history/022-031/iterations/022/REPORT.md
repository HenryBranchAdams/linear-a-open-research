# Iteration 22 — KI-RO scope checked against the edition

Executed 15 October 2026. Predecessor: iteration 21, especially its KI-RA/KI-RO source audit and next-step brief.

## Question

Does KI-RO have one numerical scope across its twelve indexed records, and do its apparent list totals independently establish a deficit construction?

## Test actually executed

All twelve records were matched to the normalized text and apparatus in GORILA I, and the relevant entries in GORILA V corrigenda, pp. 70–74, were inspected. Photographs and facsimiles were additionally viewed for HT 30, 88, 94b and 117a. This is inspection of published scans, not examination of the tablets or a specialist claim to re-read every sign from photographs. Per-record verification and uninspected photograph status are explicit in `source_ledger.json`. The downloaded scans and checksums are in `sources/`.

The code tests candidate scope sums, all fifteen nonempty subsets of HT 1's four later quantities, and the proposed cross-face HT 94 balance. It does not translate labels, assign uncertain fractions, or repair quantities to obtain a balance. The frozen discovery snapshot is used only to enumerate occurrences. Twelve records include two faces of HT 123+124; they are not twelve independent archaeological objects.

## Results

**Two complete local list closures are retained. A third must be marked damaged.**

| Record | Local unit entries | Closing reading in edition | Source boundary | Arithmetic consequence |
|---|---:|---|---|---|
| HT 88 | 6 | KU-RO 6 | Vacant line before KI-RO | Local sum 6; preceding 7 included gives 13; whole record's item sum is 39 |
| HT 94b | 5 | KU-RO **5[** | Vacant line, then *86 heading | Five surviving units match the surviving five; completeness of total is conditional |
| HT 117a | 10 | KU-RO 10 | Ruled line, then SA-TA heading | Local sum 10; all face-a entries 15; both faces 17 |

GORILA I pp. 138–139, 152–153, 196–199; scans 174–175, 188–189, 232–235. Relevant GORILA V corrections affect copied signs/punctuation, not a repair to these quantities. Primary image URLs follow the source register below.

The physical boundaries matter. HT 88 also contains an earlier RE-ZA 6, which numerically equals the closing six. Thus the equality alone cannot choose the appropriate six-unit scope. Its position after a vacant line and the intervening six enumerated entries supply independent structural evidence for the local subtotal. Similarly, HT 117a's line rules out treating its printed ten as the sum of all fifteen entries on that face. It does not prove that the semantic scope of KI-RO cannot extend over later subgroups.

**The proposed HT 94 whole-minus-absence equation fails in the printed numerical branch.** The visible first-section amounts on side a are 62, 20, 7, 18 and 4, summing to 111; KU-RO is 110. Subtracting the five indexed units on side b gives 106, not 110. Adding them gives 116. The printed discrepancy is one, not five. No damaged sign is emended to select a preferred interpretation. This excludes that particular whole-section balance, not every possible personnel or absence account. The two faces have an independent object link; that link alone does not make all their headings coextensive. GORILA I p. 151, scan 187; GORILA V p. 73 preserves additional damage warnings in the later commodity section.

**HT 1's KI-RO 197 is not the sum of any subset of the four later printed amounts.** Their sum is 336. None of the fifteen nonempty subsets equals 197. This rejects a flat additive backward/forward-total model on these quantities. It does not choose between local quantified entry, category-wide scope, or the inherited scholarly proposal of a defective personal name. GORILA I p. 3, scan 39; GORILA V p. 70 concerns a verso graffito and supplies no numerical repair.

## Complete occurrence ledger

| Record | Source-checked position and remaining limitation |
|---|---|
| HT 1 | Quantified KI-RO near beginning; common numerical scope unresolved |
| HT 15 | *188 divider KI-RO 400 after 684 and 570; 684−570=114, not400; different commodity signs prevent automatic subtraction |
| HT 30 | Second commodity block; first *303 amount is **]14 J**, later *23M is **1[**; continue in iteration23 |
| HT 34 | Local amount30[[7]] with apparatus alternative37; both branches retained |
| HT 37 | Later KI-RO section; earlier repeated KA-KI has no complete amount; later alterations remain source constraints |
| HT 55a | **]KI-RO**, incomplete list with four surviving numeral-one positions, including damaged quantities; no total |
| HT 88 | Local six-member list; independent vacant-line boundary |
| HT 93b | **]165 plus fraction precedes KI-RO**; neither the leading amount nor an inferred following amount is complete |
| HT 94b | Five-member list; closing **5[**, followed by a new section |
| HT 117a | Ten-member first block closes10; further groups of5 and2 occur across the object |
| HT 123+124a | Four local KI-RO amounts and one terminal amount; X is not numeral3; terminal **6[** and damaged second entry remain |
| HT 123+124b | KU-RO20 then KI-RO **5[**; heterogeneous preceding signs and quantities are not silently pooled |

## Verdict and decision

KI-RO occurs in distinguishable positions. The evidence supports locally grouped accounts in some records; it does not support a universal, literal arithmetic operator or a single whole-record scope. An accounting class whose items can be totaled remains compatible with missing, owed, reserved, allocated, or other categories. No action or participant direction is independently identified.

The new corrections supersede unqualified references to HT94b's total5, HT30's initial14½ and second *23M1, HT93b165, and HT123b5. They do not erase the surviving figures or assert a particular lost continuation.

Proceed to HT30 because it provides repeated commodity signs across differently headed blocks. The next test must ask whether the relative amounts fit a shared numerical rule and whether a third amount can be connected independently to the same account.

## Reproduction and primary sources

Run `python code/account_scope.py` from the package root or using its absolute path. Output: `results/account_scope_22.json`, followed by the dependent iteration23 results. Standard library only; frozen input hash is recorded in each output.

For GORILA I, use the following publisher pattern with the scan number from the ledger: `https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=175&site_id=1`.

Normalized-text scans: HT1=39; HT15=67; HT30=93; HT34=101; HT37=107; HT55a=143; HT88=175; HT93b=185; HT94b=189; HT117a=233; HT123a=247; HT123b=249. Printed page is scan minus36. GORILA V corrigenda scans122–126 correspond to pp70–74; set issue_number=5. `source_ledger.json` gives an exact URL per record. SigLA pages were used to check document identities and publisher links, not as independent numerical confirmation.
