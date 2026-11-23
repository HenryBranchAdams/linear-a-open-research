# C045 cross-track adversarial review

Reviewer: `/root/vessel_semantics`. Date: 2026-11-11.

## Disposition

**Accept the bounded Petras conclusion and the restricted fraction countermodels.** I found no source reversal or arithmetic failure that defeats either result. Two precision changes would make the fraction report harder to overread, and the Petras summary should consistently use the firing boundary rather than a presumed end of the whole production process.

This is a fresh challenge of the existing packets. I read the reports before inspecting their source images, so this is not a blind adjudication. I did not acquire new sources, discover a new inscription, or create independent ancient evidence. Root's prior image inspection and this review are checks on the same objects and editions.

## Findings requiring attention in synthesis

### 1. Fraction feasibility is conditional on the reconstructed model, not every constraint on historical Linear A

The main report already states the fixed values, 36-value H domain, 21 original compounds, added HK compound, and non-reproduction of ranking. Those qualifications are appropriate. The two assignments are enough to disprove a universal impossibility claim **within that reconstruction**; an exhaustive search over all assignments is not necessary to exhibit countermodels.

One opening sentence nevertheless refers to the “complete feasible search space.” Read in isolation, it can imply that C045 enumerated the original paper's complete solution space or established global archaeological feasibility. The later limitations correct that impression, but the lead can be sharper.

Suggested replacement:

> These countermodels distinguish feasibility under the reconstructed printed constraints from membership in the paper's preferred ranked subset. They do not establish historical plausibility or reproduce the authors' full solver run.

The same restriction must survive in the user-facing synthesis. “Two possible values remain for H” would overstate the result. “Two witnesses survive while eleven values, the chosen domain, and the specified constraints are held fixed” is accurate. Other values, domain choices, readings, or independently justified constraints can change that space.

The report's treatment of the separate HT123a bound is sound: if its uncertain reading/scope premises were accepted, the extra bound could remove these witnesses; it does not follow that either witness is unconditionally refuted, or that H=1/3 is thereby established.

### 2. The source contains a small internal L-series ratio inconsistency; the audit chooses the coherent relation

I inspected the actual Version-of-Record p5 pixels, rendered from the already-acquired PDF. It prints the divisive sequence x, x/2, x/3, x/4, x/6, but the next sentence says **L3 = L2*1.5**. That latter equality is inconsistent with the sequence. The coherent relation is L3 = L2/1.5, equivalently L2 = 1.5*L3.

The audit code correctly follows Constraint6 and the displayed divisive sequence. Its fixed L2=1/20 and L3=1/30 satisfy that coherent relation. The paper's proposed assignments also support this interpretation. Thus this is a source-internal apparent typographical error, not a defect in C045's arithmetic.

For exact source control, add a short note that the reconstruction follows the explicit divisive series/Constraint6 rather than that inconsistent sentence. Do not claim to have replicated the unknown original MiniZinc implementation, and do not silently call every sentence in the printed source jointly satisfiable.

Review rendering: `Corazza2021_p5_review.png` in this review directory. It is a private source capture, not a new evidentiary object.

### 3. Petras: after firing is not necessarily after the entire production process

Hallager p271 reports b certainly before firing and a apparently after firing. The notes retain the important difference in confidence, and their rejection of an all-pre-firing marking model is appropriately conditional.

Do not let “manufacturing boundary” become “after production was finished.” Firing is one physical stage. A later inspection, maker's mark, batch assignment, or other production-related mark can still be placed after firing. The notes already preserve production-related semantics; the table's hypothetical phrase “written after production” could be replaced with “written after firing” for consistency.

This is a scope improvement, not a rejected main finding. The notes correctly distinguish when a mark was applied from what it denotes, and correctly allow one person to write at two stages. No observed maker, recipient, owner, or second person has been recovered.

## Petras source-image checks

I inspected `Hallager2012_pdf272.png` (printed270, Fig4) and `Hallager2012_pdf273.png` (printed271). Their caption and heading explicitly tie the object to P89/533, SM12069, PE Zb7a/b. There is no object-identity conflict in the report.

The original entry supports the following restrained treatment:

| Issue challenged | Review result |
|---|---|
| Timing exaggerated into certainty | No: a retains the author's qualification; b has stronger reported status |
| Secure JA-WA-PI1 attributed to Hallager | No: his edition instead proposes the human-family suffix and leaves the terminal sign unresolved |
| Human-family sign promoted to secure person category | No: the notes retain alternatives and do not infer a participant role |
| Terminal mark globally proven not to be a numeral | Not claimed by the source branch; preserve this distinction in any short summary |
| Two writing stages prove two persons | Explicitly denied in the notes, correctly |
| Photograph independently verifies microscopic timing | Not established by my inspection; timing remains Hallager's reported physical assessment |

The terminal mark's rejection as a **secure admitted numeral1 in the Hallager branch** is justified. It should not be abbreviated to an unconditional proof that the mark cannot have numerical value under any future edition. The visual evidence is damaged, and the author's discussion is expressly uncertain.

I did not inspect the separately cited PE Zg6, PE Zb8, North Magazines context, or Gournia source images in this review. Their statements were read as report content; this review is not an additional independent image endorsement of those packets.

## Fraction source and arithmetic checks

In addition to the requested report and JSON, I read the audit script and the already-acquired 2021 source text around Constraints1–6, domain definition, Simulation2, and the H/A ranking. I also inspected the existing GORILA I p65 rendering. The edition shows the line3 sequence used by the report. I did not independently resolve every sign from the low-contrast tablet photograph.

The model separation is correct:

- The published expanded candidate list contains1/7 and1/9. Their motivation mentions D, but the printed set does not expressly limit them to D. Unknown solver code remains a limitation.
- Economic noncollision is applied between single signs and between singles and attested compounds; equal values of two compounds are not silently banned.
- Excluding doubtful HHH, anomalous LL2 and early YYY is source-scoped, not a C045 removal invented to preserve the witnesses.
- The paper's high-ranking H list is narrower than the printed initial domain. Treating that ranking list as a logical exhaustive constraint would change the tested model.

I independently recomputed all22 stored compound sums for each witness with exact rational arithmetic; checked each sum was below1 and distinct from every single-sign value; checked distinct singles, the H bounds, and the divisive L ratios. Both witness assignments passed those checks. This verifies the displayed witnesses, not the archaeological completeness of the encoded constraints.

| Conditional witness | J+H | H+K | Result |
|---|---|---|---|
| H=1/7 | 9/14 | 17/70 | Passes the reviewed restricted constraints |
| H=1/9 | 11/18 | 19/90 | Passes the reviewed restricted constraints |

H=1/16 and K=1/10 fail H>K if the two signs have the same numerical scope and this occurrence obeys decreasing order. That is a valid conditional incompatibility. The report appropriately retains misidentification, scope difference, and exceptional ordering as escape conditions, rather than rejecting the entire 2021 framework.

## Safe synthesis language

Petras establishes a **reported, qualified physical sequence** and a source-reading conflict that must be represented before analysis. It does not settle denotation or actors.

The fraction audit establishes a **conditional failure of one proposed pair** and explicit countermodels to a stronger impossibility claim in a reconstructed domain. It does not decipher H or prove its globally possible values have been exhausted.

These are useful restrictions and repairs to the evidence chain. Neither alone reaches the project's action-and-participant criterion.
