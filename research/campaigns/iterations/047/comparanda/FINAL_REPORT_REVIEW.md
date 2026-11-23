# Final independent review of Campaign047 controlling report

**Reviewer:** comparanda/challenge investigator,13 November2026.  
**Draft reviewed:** `iterations/047/REPORT.md`.  
**Independence:** this review follows my observations-first challenge. I did not develop the Linear A candidates and did not edit the controlling report. Reviewing the synthesis now does not retrospectively make the earlier challenge blind or erase its independence from candidate development.

## Decision

**Approve the substantive synthesis and stopping boundary, subject to the three small grading/table corrections below.** The main text correctly declines an identified omission-based administrative status. It preserves conditional numerical results, separates face quantities from rim modifiers and reverse groups, credits prior scholarship, and states the independent bridge still missing. No additional arithmetic on these same observations would choose the surviving administrative models.

## Required precision fixes

1. **Achievement table, HT118:** replace “Level1 documentary asymmetry” with “Whole-group absence observed; Level1 expected-slot requirement unresolved; conditional residual equation.” A documentary asymmetry does not itself satisfy the user's Level1 definition, which includes an expected element. The later HT118 discussion already makes the correct distinction.
2. **Achievement table, HT3001/3002:** replace “Level2 marked/unmarked quantitative notation” with “Level2 analogue: patterned optional qualification; conditional Level3 under count/unit assumptions.” Change unqualified “same hand” in this row to “same assigned/probable hand.” This aligns the table with the careful opening qualification and avoids suggesting that an obligatory unwritten slot has been proved.
3. **Achievement table, HT89:** replace “Entries without classifiers must contribute under bounded summation” with “At least one such entry contributes if only units7 is retained; both contribute if87 is accepted, under bounded summation.” Section5 already states this exactly. The table should not imply that the units-only branch forces both entries individually into the total.

A useful minor improvement to the opening HT89 paragraph is to place “under the stated same-unit subset-sum model” beside its first conclusion. Its assumptions are fully specified later, but the opening result should be self-contained. “Even discarding the uncertain tens” is clearer than “More strongly” because the weaker reading supports a weaker inclusion conclusion with greater reading robustness.

## Findings checked

**HT89:** independently reproduced all32 subsets. Exact87 uniquely selects all five quantities. With only units7, totals27,37,47,87 respectively include5,24,24,both. All subsets excluding both24 and5 fail the units criterion. The report correctly treats this as a model rejection, not proof of deliberate classifier omission. The expected-slot objection survives: complex class signs and syllabic labels may be alternative ways to name counted groups. The report correctly leaves conversion, scope, external terms, arithmetic error and misreading as model limits rather than silently choosing restorations.

**Roundel quantity ordering:** the report's2+J versus3+J comparison is correct for a proper fractionJ and the assumed standard unit on the unmodified impressions. Replacement and addition reverse the ordering relative to3. Both mechanisms are published; the report credits that fact and does not claim to discover a new reading. Same text, seal and probable hand do not identify the resource/unit, an obligation or a stage. The correction onHT3024 establishes covering after an impression, not the order of written6 versus covering, an earlier written7, or a changed consignment.

**Expectedness and achievement levels:** the main text carefully distinguishes a preserved absence, an expected missing slot, an optional modifier and a construction in which nothing is due to be written. It explicitly says that no candidate completes the first three omission levels without qualifications. The table fixes above remove the remaining shorthand that could be read as a stronger achievement. No status identification or participant-role construction is being smuggled in through numerical balance.

**Comparator experiment:** the report accurately labels the Ma123 experiment retrospective semantic ablation, not a blind predictive test. The6,221,952 count is explicitly conditional on bounded integer quantities and the other stated accounting assumptions. Revealed Greek labels discriminate among the constructed semantic rivals; the report does not present arithmetic as independent decipherment or the experiment as proof that every missing debt entry is exhaustive.

## Correction to my own earlier review

The controlling report's **two impressions on PH Wc41** is correct on the revised source evidence. My initial challenge repeated the older1989 discussion's one-impression account. I independently reopened Perna1994, “The Roundel in Linear A from Zakro Wc2(HM84),” *Kadmos*33,29–37, and read pp.36–37, which expressly correct the original count to two. I amended `INDEPENDENT_CHALLENGE.md` with a visible dated correction and retained the older statement's provenance. The obsolete one-stamp argument is withdrawn. The distinction between written quantity and impression/ration units remains unresolved. Source: <https://www.academia.edu/2077118/The_Roundel_in_Linear_A_from_Zakro_Wc_2_HM_84_>.

## Stopping boundary

The boundary is defensible for this phase. The report documents materially different pursued routes, including original-source falsification of apparent numeral blanks, totals and scope, classifier variation, physical carriers, corrections and a deciphered comparator. It then names observations that would discriminate between surviving models: an independently associated explicit aggregate, a complete qualifier parallel, a demonstrated writing order with contextual meaning, and an independently scoped KI account. These are evidential requirements, not an arbitrary iteration limit or a demand for complete decipherment.

This approval does not assert that every possible future corpus search is exhausted. It approves the narrower claim that the reviewed leading routes now face concrete source/relationship barriers and that a coherent checkpoint is warranted. The continuation queue appropriately preserves opportunities without presuming they will yield a status interpretation.

## Portability verification

I copied the following three files into a fresh temporary `iterations/047/comparanda` directory and ran both scripts from a working directory outside that directory:

- `run_comparator_test.py`
- `comparator_inputs.json`
- `run_challenge_constraints.py`

Both scripts ran with Python3's standard library and reproduced their saved JSON results exactly as parsed data. Neither requires absolute workspace paths, network access, or adjacent source PDFs for calculation. The comparator resolves its input relative to its script; the challenge's stated observation/model fixtures are embedded in the script. Results are written under the relocated directory's `results/` subdirectory.

Evidence is retained in `results/portability_check.json`. This verifies computational portability, not epigraphic interpretation. Source citations and images remain necessary to audit the inputs, so their archive mapping should be retained in the campaign source index. Prose references to the original acquisition directory `source_team` should be mapped to the packaged `source` directory when assembling the archive; they are not runtime dependencies.
