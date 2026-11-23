# Iteration 30 — How selective is the repeated-label equality?

Executed 15 October 2026. This cycle uses iteration 28's repaired quantity-event representation, then tests the known HT103 discovery against alternative readings and two explicit randomization models.

## Question and method

Does broader numerical coverage produce another complete-editorial construction `X A … X B … T C` with `A = B + C`? How often can this search find an equality after rearranging the existing values?

The editorial multi-sign filter, search ordering and comparison are fixed in `code/arithmetic_nulls.py`. It searches every later quantified term after a repeated multi-sign label, without choosing only KI-RA or KI-RO. A quantity with an unknown component is excluded. Source damage remains flagged even when the editorial quantity is complete. Six records contain eligible repeated labels: HT10a, HT24a, HT25b, HT103, HT122a and HT123+124a. This syntactic filter includes KU-RO and KI-RO themselves and excludes groups beginning with an ordinal sign number; calling the pool “lexical” in the output is a code category, not evidence that every member is a name.

Independent review requested a sensitivity branch allowing initial ordinal signs and excluding KU-RO, KI-RO, KI-RA and PO-TO-KU-RO as the repeated X. Four records remain (HT10a, HT24a, HT103, HT122a) and the same single HT103 hit survives. The result is robust to this classification change; the original shuffles still describe the broader editorial class, not a person-only sample.

Two 20,000-run nulls retain each face's labels, number of entries and value multiset. One shuffles across all accepted numerical rows on that face; the other shuffles separately within lexical-labelled and other-labelled rows. They preserve clustering within records but do not reproduce unknown ancient account units or transactions. Neither is a historical generative model.

## Results

The only observed equality remains HT103's conditional `6½ = 1 + 5½`. It carries raw label and quantity damage flags. Replacing the first amount with the published alternative 8½ or proposed restoration 18½ removes the match; neither branch produces a replacement elsewhere.

| Diagnostic | All labels shuffled within face | Lexical/other labels shuffled separately |
|---|---:|---:|
| Runs | 20,000 | 20,000 |
| Mean qualifying equalities | 0.4341 | 0.62525 |
| Runs with at least one qualifying equality | 4,732 (23.66%) | 7,732 (38.66%) |
| Runs with a KI-RA/KI-RO-terminal equality | 741 (3.705%) | 3,392 (16.96%) |

The narrower terminal-term result changes markedly when the shuffle pool changes. It must not be presented as a significant translation test. Both the target term and the HT103 equation were known before this campaign, the corpus is inherited, and the exchangeability assumptions are incomplete. These are exploratory search-calibration frequencies, **not confirmatory p-values**.

## What the equation cannot identify

Even an independently verified `A = B + C` is compatible with B being fulfilled and C outstanding, or the reverse, unless the textual context distinguishes their roles. It also remains unchanged if a payment direction is reversed between a named entity and an institution. A numerical equation can constrain a partition; it cannot by itself identify who gives, who receives, or the event described.

The code records this observational equivalence as a model-design limit. It is not empirical evidence that the rival meanings are equally probable; it shows that arithmetic alone supplies no discriminator.

## Decision

The broader parser does not rescue the strong KI-RA remainder claim. Keep the equality as a source-conditional candidate and stop spending iterations on the same preferred balance without new reading or scope evidence. Prioritize independently linked entity cohorts, object/formula constraints and contrasts that would behave differently under the rival interpretations.

## Reproduction and sources

Run `python3 code/arithmetic_nulls.py`. Output: `results/iteration30.json`; deterministic seed 20261015, with the second null continuing the same seeded random stream. Inputs are the frozen corpus and iteration 28 extraction rules.

Reading alternatives come from the preserved iteration 21 primary-source audit: Godart & Olivier, GORILA I pp.170–171; GORILA V p.73; and Facchetti, “Minoico ki-ro,” SMEA 44/2 (2002), pp.178–179. This cycle does not claim a new epigraphic inspection of HT103. The original reports, selected source crops and provenance remain under `history/Linear_A_Iteration_21/`.
