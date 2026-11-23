# Iteration 33 — independent decision rubric and adversarial design review

Prepared before inspecting iteration 33's acquired sources or numerical results. This is a review of the inherited research record and a prospective analysis rubric, not an independent discovery from the ancient evidence.

## 1. Decision rule for the actual mission

The mission is an expressed construction with an independently supported action and participant roles. Reading a repeated string, identifying a commodity, identifying a referent, and determining who acts upon whom are separate achievements. Progress at one level must not be used as evidence that the next level is complete.

| Gate | Evidence that can advance it | Evidence that does not by itself advance it | Passing outcome |
|---|---|---|---|
| Reading and scope | Photograph or critical edition establishes signs, reading direction, surface continuity, damage, dividers and which amounts belong to which entries. | A normalized database string, an expected formula, or a restored ending. | Every sign, boundary and quantity used by the inference has an explicit source status; consequential alternatives are evaluated. |
| Entity or material category | Independent archaeological use, securely identified material sign, external referent or independently established classification. | Word position, apparent name shape, or a proposed case ending. | The category is supported without the target translation. |
| Identity and event linkage | Physical join, independently documented common event, explicit external matching designation, or independently established administrative cross-reference. | Same-looking word, same hand, same room, common formula, equal quantity, or a shared seal considered alone. | The scope of the identity claim is specified: designation, account, institution, object, seal instrument, or historical individual. |
| Action | Independent time/order/material evidence distinguishes an occurrence such as receipt, delivery or making from the strongest rival; the proposed predicate or construction varies in a predicted way with that distinction. | Commodity association, parallel arithmetic, sanctuary deposition, or plausible English. | The event type and its expression in the text both have support. An inferred real-world event is not automatically an expressed verb. |
| Participant roles | An external relationship connects an identified participant to the independently identified action as source, recipient, maker, owner, beneficiary, etc. A reversed assignment fails an observable test. | Defining a word as a donor because the proposed grammar puts it in the donor slot. | At least the roles necessary for the proposed construction are oriented without the proposed morphology providing its own evidence. |
| General construction | An additional source-independent object, selected without the target result, satisfies a prespecified contrasting prediction. | Multiple source copies of one object, multiple segmentations, many edit-cost settings, or retrospective leave-one-out. | Replication or a genuinely unused prediction supports the same mapping. |

An entry may be marked **passed**, **conditional**, **unresolved**, or **failed for the specified model**. These are not numerical probabilities. Missing evidence is unresolved; evidence contradicting a restricted model is a model failure. A table containing six rows is not six independent tests.

The strongest semantic check is reversal: after holding readings and quantities fixed, exchange proposed source and recipient, or exchange incoming and outgoing. If all retained observations remain true, direction is not identified. Likewise, if a noun phrase, invocation or ownership label generates the same relevant observation as an action clause, the action is not identified.

### Mandatory sign-function separation

Record at least four distinct layers for the putative content signs:

1. **Shape/classification:** a traced mark is assigned to sign class 122 or 302, or remains unresolved.
2. **Function in this inscription:** the sign is used syllabically, logographically, as an adjunct, or with unresolved function. A recognized sign shape does not settle this layer.
3. **Material semantics:** the logographic use denotes olives, oil, another material, or remains uninterpreted. The conventional database aliases `OLIV` and `OLE` must not silently enter as independent semantic observations.
4. **Constructional use:** the sign identifies offered material, possessed material, an inventory item, an institutional designation, or something else. Material identification alone does not establish this layer.

The relevant epistemic branch is not simply `OLE` versus `*302` as alternate shapes. The same accepted 302 shape can have disputed function. Store `observed_sign_class`, `function_interpretation`, and `semantic_interpretation` separately. The source may prefer a logographic analysis without proving it, and the branches need not have equal weight.

If a new source reclassifies KO Za 1's putative final RE as sign 122, distinguish the proposed palaeographic reclassification from any claimed material parallel with SY Za 2. A full-paper argument that has not been accessed remains an abstract-level proposal. A repeated sign class on two objects is not yet a repeated logographic use, still less a donor/recipient contrast. Retain every intervening group such as I-DA-A when comparing the new sequences.

## 2. Critique of iteration 32's no-two-flank inference

### What survives review

The report explicitly states that its negative two-flank result is bounded, its edit costs are not linguistic likelihoods, its eight branches are not independent witnesses, and its narrow substitution failure does not refute the broader oil-word proposal. Those limits should be preserved. The source-visible relation between U and the conventional oil sign remains useful even when no individual word is identified. [Inherited evidence: `checkpoint32/Linear_A_Iteration_32/REPORT.md`, sections 2–5; `registry/claims.json`, LA-032-002.]

### Where future language could become too strong

1. **One diagnostic is not a universal requirement.** Identical observed words on both sides would strengthen a substitution comparison. Their absence does not prove that all other lexical evidence fails. The claim supported here is that this test supplies no such certificate, and that the displayed local observations admit more than one lexical analysis.
2. **Unknown boundary and authenticated text-end differ.** The old code deliberately represents a missing right lexical flank as null and prevents null matches. That is correct for unknown/damaged ends. A source-established end of one physical writing unit could become a separately typed observation in a new test. It would support comparing a whole terminal phrase, not a new word on the right. A spatially separate A-JA cannot alone certify such an end.
3. **Terminal targets are structurally disadvantaged in the old diagnostic.** A complete terminal SI-RU-TE or I-PI-NA-MA SI-RU-TE span cannot have a right lexical flank. Therefore zero two-flank certificates for those targets is partly a consequence of the chosen test definition, not independent negative evidence about their lexical candidacy.
4. **The strict failure is a conjunction failure.** The comparison rejects “I is substituted, S stays, and the relevant continuation is complete and otherwise unchanged.” It does not identify which conjunct is wrong. If completeness or linkage remains unresolved, call it a mismatch of supplied sequences under the stipulation, not a source-proved omission.
5. **Equal edit cost does not mean equal philological plausibility.** I and S can have different positional, morphological, material or distributional evidence. The minimal aligner omits that evidence. Its tie demonstrates an algorithmic ambiguity under its chosen loss function, not a posterior odds ratio.
6. **Formulation of rivals matters.** “No recoverable equation” is a residual family of accounts, not a comparably parameterized grammar. It can prevent unique inference without being treated as an equally good full explanation. The concrete strongest alternatives are I=oil with an optional following term, a phrase equivalent to the oil designation, and a materially different short formula.

**Recommended wording:** “The retained local observations do not select an individual syllabic word as the oil equivalent. The exact two-flank scan adds no further discriminator. Original layout may improve the comparison's scope; it cannot independently supply a translation or a donor/recipient assignment.”

## 3. New test A — source-bounded terminal or layout correspondence

This is different from rerunning the same lexical flank or alignment calculation. Its new input must be an independently sourced physical observation: a text boundary, an edge, a continuation, an attachment, an insertion, or a source-confirmed sign classification. If the original plates add none, record only source confirmation and stop this test.

### Data to capture before modeling

For SY Za 2 and KO Za 1, assign each observed group to a physical unit with reading direction, orientation, start/end status, damage/loss status, visible separator status, and evidence source. Represent `confirmed_end`, `continues`, and `unknown` separately. Preserve ambiguous paths as alternatives; do not choose the one that maximizes a linguistic match. The primary researcher should record observations without labels such as “verb,” “object,” or “donor.”

Distinguish an object photograph, a spatial facsimile, and an editorial straightening. If a source says its straightened drawing intentionally removes a physical overlap, that drawing can document an editorial sequence but cannot independently establish original spacing or non-overlap. An overlap establishes a spatial relationship; its chronology requires visible stroke-order evidence and cannot be inferred from adjacency alone.

### Concrete prediction table

| Restricted model | Observable expectation | What would count against it | What a match would establish |
|---|---|---|---|
| I alone is replaced and all following material is retained | The unit containing U OLE also contains an independently read S in the same relevant continuation. | A securely complete unit ends after OLE with S absent and with no independently established alternate continuation. | A substantially stronger single-word substitution comparison; oil meaning and roles still require semantic controls. |
| The terminal I S span is represented by the oil sign | Independently comparable units have U [I S] END and U [OLE] END, with END source-confirmed. | Source-confirmed S after OLE, or a continuation that makes the supposed terminal spans noncomparable. | A possible phrase-level correspondence. It does not select I versus S or demonstrate phrase meaning. |
| The oil sign is a separate appended material label | Its orientation, intervening boundary or separately established writing sequence distinguishes it from the continuous syllabic text. | A secure uninterrupted text path is necessary but not sufficient to oppose the model; semantic labels can occur inline. | Only the physical form of attachment unless comparable practice is independently established. |
| Apparent shortening is forced by writing space | The missing continuation cannot fit on the available relevant surface under independently measured local sign spacing. | An intact usable area demonstrably accommodates the omitted group. | Exclusion of this narrow mechanical explanation; optional abbreviation and different formula remain viable. |

The first two expectations need not be fully exclusive under an unconstrained language model. The point is to predeclare the narrow models that the new physical evidence can actually reject. If the new source only repeats U OLE / A-JA without a new boundary observation, the result is **better source access, no new lexical discriminator**. Do not convert uncertainty about an edge into a high-confidence END token.

## 4. New test B — independently oriented linked-account change

The HT86/95 comparison has already exhausted the informational content of its constant 20:10 ratio for label identification. Do not rerun the 120 permutations as new research. New findspot, hand or storage information may strengthen an administrative association, but same room or same hand does not supply a direction or a common event. [Inherited evidence: `context/CURRENT_STATE.md`; `context/DO_NOT_REUSE.md`, LA-025-001 / LA-H004.]

### Required new observation

Seek an independently documented connection between an event record and a physical stock or control record with a known temporal order and comparable units. Before reading the target labels semantically, define `B` as independently established physical stock before the event, `A` as after it, and `T` as the sum of the independently scoped event quantities. If these variables cannot be supplied without guessed translation, the test is gated out.

### Falsifiable models

Under a declared closed single-event model, with the same commodity and independently comparable units:

- Incoming stock predicts `A − B = +T`.
- Outgoing stock predicts `A − B = −T`.
- A list that creates neither physical receipt nor dispatch predicts `A − B = 0`, although reservation/available-stock accounting requires a distinct control model.

At least one nonzero, independently oriented difference is needed to break reversal symmetry. Account-to-account quantity difference without temporal orientation does not do so. Known temporal order alone is insufficient if the documents need not measure the same physical stock.

The strongest rivals are an open interval containing additional transactions; incompatible units or commodities; accounts of commitments rather than stock; different scope/population; change of rate; and a later copy of an earlier event. Every exclusion must be source-backed. A numerically matching pair with these variables unknown remains compatible arithmetic.

### Useful weaker outcomes

Even when the semantic gate fails, new primary metadata can falsify a narrowly claimed same-room, same-hand, same-period or same-unit linkage. Such a source-backed exclusion is new to the project if not already registered. It is not an incoming/outgoing result. Missing metadata should be reported as missing, not as mismatching.

## 5. Final independent review checklist

For the final handoff I will inspect: (a) exact source versus inference wording; (b) preservation of raw data; (c) whether a new observable actually entered the analysis; (d) whether code enforces the declared distinctions, especially unknown versus confirmed boundaries; (e) reversal and strongest-rival survival; (f) novelty relative to the supplied register; and (g) whether the report's action/role conclusion matches the evidence level. Reproduction or software validation can support (d); it cannot certify (a) or complete the mission by itself.
