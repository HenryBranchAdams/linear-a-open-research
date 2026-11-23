# Iteration 33 — independent scientific and computational review

**Disposition: the narrow source and computational conclusions pass review. No result-changing defect was identified. The action-and-participant-role mission remains unresolved.**

This review is independent of the two source-acquisition agents and the root implementation. It inspected the same retained ancient witnesses and editions; it does not add an ancient attestation or an object autopsy. The complete production Markov-chain run was not duplicated. The scope below distinguishes direct source inspection, independent reconstruction, code review and unchecked uncertainty.

## 1. Source findings independently checked

I visually inspected GORILA IV pp.18–20; GORILA V pp.64–65, 83 and 85; and Muhly–Olivier 2008 pp.203–205. I also read the retained source-audit narrative, structured observations and account metadata. These images support the following conclusions.

### Original layout blocks the proposed shortcut to a terminal phrase comparison

Under the retained conventional word segmentation, KO Za 1's I-DA-A spans faces b and c, and I-PI-NA-MA spans faces c and d. The latter begins with I after a divider on c and continues with PI-NA-MA on d before the next divider. Thus a rule making every physical face-end a word or phrase boundary fails on the comparison object itself. The source-map reconstruction contains 27 signs in seven conventional words. [GORILA IV pp.18–20; `data/source_observations.json`; `results/boundary_audit.json`.]

This does not prove that SY Za 2's own writing-region end is linguistically irrelevant. Its geometry differs: its inscription occupies regions of the upper rim, while KO's occupies external faces. SY has surviving A-JA in region d, so the end of b is not independently established as the end of the complete inscription or of a sentence. A source-specific linguistic boundary could still be demonstrated by new evidence. The current terminal-phrase test is correctly gated out. [GORILA V pp.64–65; Muhly–Olivier pp.203–205.]

### Divider correction and overlap are supported at the edition level

The revised SY Za 2 transcription uses its divider notation after the putative sign 122, as it does after the opener. The retained numerical `1` is not justified by that edition. Preserving the index while entering a named critical overlay is appropriate. This does not determine the historical/software cause of the index conversion. [Muhly–Olivier p.204; GORILA V pp.64–65.]

The physical attachment of the final two signs of region b is documented in GORILA's note. Muhly–Olivier says the overlap remains unexplained and explicitly states in note 19 that it was removed from the straightened drawing. A neat separation in that editorial drawing cannot be counted as an independently observed word divider. The overlap does not establish a ligature, stroke order, a later addition or a particular grammatical attachment. [GORILA V p.65; Muhly–Olivier p.205 and n.19.]

### Sign shape and function remain distinct

Muhly–Olivier explicitly discusses a possible syllabic interpretation of the final sign and the alternate interpretation of the putative sign 122. The source itself does not justify silently turning shape 302 into an independently known oil noun. The Montecchi KO sign-122/rebus proposal remains an abstract-access-level rival; I did not independently inspect its full argument or endorse the reclassification. [Muhly–Olivier p.205; source agent's access ledger.]

### The missing hand attribution is preserved correctly

GORILA V p.83 identifies the fourth column as the scribe attribution. Page 85 shows 6 HT for HT86 and a blank field for HT95. A blank field cannot be grouped as an anonymous shared hand, interpreted as a different hand, or filled by borrowing HT86's attribution from lexical similarity. The code correctly does not implement a same-hand target null. [GORILA V pp.83, 85; `agents/accounts/scribe_metadata.json`.]

The Room 7/Room 9 memberships remain an author's source-based contextual reconstruction, obtained from the author-published 2019 abstract rather than a new excavation audit. I checked the exact source-ID expansions and their mapping to the frozen index computationally. I did not independently reconstruct every archival reason behind the author's certain/hypothetical classifications.

## 2. Computational verification

Run from the iteration root:

```sh
python3 agents/review/verify_results.py
```

The retained output, `agents/review/REVIEW_CHECKS.json`, records **193 passed checks**. The script uses packaged relative paths. It does not modify production inputs, results or registries.

The verification establishes the following:

- The frozen corpus digest matches the inherited digest. The archived iteration-25 helper file also matches the digest of the original zip entry independently recovered during review.
- The new quantified-label extractor selects exactly the same 384 rows across 205 HT tablet records as the archived commodity-aware helper rule. Labels, token positions, explicit commodities, recognized amount tokens and local flags agree for every row. This controls unintended method drift; it does not validate that rule as a complete linguistic parser.
- The four archaeological pools and three sensitivities each reconstruct correctly. Source IDs are unique, face records are not duplicated across objects, HT113ter is retained literally, unresolved HT154/HT154A crosswalks are excluded, and the explicit HT123+124 join is represented once.
- All 6,089 pair-table rows across the twelve branches have independently recalculated set sizes, common labels, overlap counts and Jaccard scores. This count includes repeated pairs across sensitivities; it is a verification count, not an independent-evidence count.
- All target ranks, ties, label frequencies and incidence totals match independent reconstruction.
- Every retained target/maximum-pair histogram has the declared sample mass and admissible support. Tail counts, plus-one fractions, attempted/accepted-swap accounting and maximum-versus-target tail dominance are internally consistent across 24 chains, each with 2,000 samples.
- Boundary crossings were independently derived by assigning each sign an owning physical face and conventional word, rather than using the production script's min/max crossing rule. The independent derivation reproduces both crossings and matches the actual corpus word segmentation, not only the source agent's declared crossing list.

Static review of the swap code found the standard collision exclusions and degree-preserving updates consistent with the declared diagnostic. The final row/column-margin assertion is present. I did not claim a proof of mixing, independent samples, uniformity after finite burn-in or calibrated significance. A full repeated run with the same code and seeds would mainly verify deterministic reproduction, which root may do separately if needed; it is not necessary to substantiate this review's narrower checks.

## 3. What the account result supports

HT86/95 remains a conspicuous exact shared-label cohort after restricting comparison to the source-defined recovery context and preserving object/label incidence margins. In the Room 7 certain baseline it shares five labels, is the unique largest-overlap pair among 24 informative objects, and has no equally high maximum-pair overlap in either retained 2,000-sample diagnostic chain. Excluding MI-NU-TE leaves four shared labels and the unique Room 7 maximum; the two diagnostic maximum tails contain two and one samples respectively. [Independent reconstruction; `results/cohort_context.json` and `cohort_summary.json`.]

In the broader two-room pools, the MI-NU-TE-excluded target **ties** HT85/HT122 at four shared labels. HT86/95 retains Jaccard 1.0, while the other pair's Jaccard is 1/7. Therefore do not call it the unique overlap maximum in every sensitivity. Its broader-pool diagnostic tails remain small, but those frequencies are conditional properties of this sampler and margin model. [Same results; independently recalculated pair tables.]

The novelty is the new archaeological conditioning and its source/mapping controls. The shared cohort, the Q-form distinction, the MI-NU-TE sensitivity and the constant 20:10 numerical relation are inherited. No quantity values enter the overlap score; numerical-token presence remains part of the inherited eligibility rule.

**Permissible interpretation:** the exact co-membership lead remains distinctive under the declared room-conditioned fixed-margin diagnostic.

**Not established:** the labels are historical people; the documents concern one event; the goods/units are equal; the records are before and after one transaction; A-DU is a verb; or any participant is independently a source or recipient.

The null controls room membership and the incidence margins it preserves. It does not exclude semantic category, commodity, document layout, administrative subtype, copying, dates or unrecorded archival subgroups as explanations. The two chains and twelve sensitivity branches are not independent replications of an ancient construction. Zero sampled events is not zero possibility, and no identity/decipherment probability should be attached to the tail counts.

## 4. Final scientific verdict

Iteration 33 makes a real source-control advance and a bounded new contextual comparison. Original plates resolve the unsupported numeral interpretation, document a physically important overlap, and supply a concrete failure of a proposed boundary shortcut. The account cohort survives a more relevant comparison pool, keeping it a useful research lead.

The evidence still leaves the strongest semantic rivals open: ritual invocation, designation, ownership/material labeling and offering interpretations; and repeated administrative membership under different scope, occasion, unit, category or transaction interpretations. None of the added observations breaks the relevant source/recipient or incoming/outgoing reversal symmetry. The correct final mission status remains **no independently established action-and-participant-role construction**.

The next advance must add an independent event/role anchor or another critically established linguistic contrast. Repeating the now-confirmed source descriptions, the old alignments or the new room-conditioned null under a fresh iteration number would not add that anchor.

## 5. Final report QA addendum — resolved before release

The drafted `REPORT.md` was reviewed after the initial scientific/code review above. No MCMC or source acquisition was repeated. I additionally inspected the retained page images for Muhly–Olivier pp.217, 221 and 222, including original-detail views.

**One material source-description correction is required before release.** Section 2.4, following a late source-audit addition, claims that pp.217 and 222 print `10-67-77-06-41`, in conflict with p.204. In both retained rendered pages I read **`10-06-77-06-41`**, matching p.204. The alleged internal publication inconsistency is therefore unsupported by my visual review. It should be removed or quarantined pending a decisive close-view check, and the corresponding source-observation addition corrected consistently. This does not change the sign stream, boundary result or cohort calculations. Root and the source investigator were notified for resolution.

The newly cited p.221 punctuation support is valid: both SY Za 2a circular marks are indeed placed in the divider row. This strengthens the numeral correction without relying on the alleged numerical-string discrepancy.

Two wording refinements are recommended. In section 4.2, “the broader baseline pools” should read **“the two-room baseline pools”** when naming HT85/HT122 as the four-label runner-up; the Room 7-plus-hypothetical pool still has no other pair above one shared label. In the introduction, prefer **“does not substantiate a same-hand link”** to “prevents a claimed same-hand link,” avoiding any suggestion that a blank field proves different hands.

The report otherwise handles novelty, the broader-pool four-label tie, chronology, hand missingness, primary-versus-abstract access, and absence of independently identified action/roles appropriately. The release-check statements are prospective until root's fresh-extraction validation completes; that packaging gate was not independently run in this addendum.

### Resolution and final recheck

The source investigator's enlarged local crops confirmed the review finding: pp.204, 217 and 222 all print `10-06-77-06-41`. The investigator acknowledged a visual-inspection error and withdrew the purported discrepancy. The root report, structured source observations, critical overlay and current-state record now agree; the incorrect reading remains only inside explicitly withdrawn QA history, not as a source variant or research finding. The report also applies both wording refinements above.

I checked the integrated correction and reran `agents/review/verify_results.py` against the final data and regenerated boundary result. **All 193 lightweight checks passed again**, including the source-observation digest and the independently reconstructed word crossings. The cohort result and boundary conclusions are unchanged. No MCMC or acquisition was rerun. **No material scientific or editorial issue remains within this review's scope.** Root's final archive-integrity and fresh-extraction release checks remain a separate packaging step.
