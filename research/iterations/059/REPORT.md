# C059 · A second face tests the Khania rate model

31 December 2026 · Retrospective · [Design](BRIEF.md) · [Calculations](check.py) · [Results](results.json)

**Retain 18, 28 and 38 on KH 7a.** Two different extensions of the same accounting idea point in opposite directions. A strict transfer to the reverse of KH 7 excludes 38 under a proposed value of B. A hypothetical low amount on KH 22 can exclude both 18 and 28. Neither transfer is independently established. In particular, KH 22 preserves no such amount.

## What survives

I checked the photographs, facsimiles and normalized copies in Godart and Olivier, [GORILA III, pp. 28–31](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=53), and the drawings by Ester Salgarella and Simon Castellan in [SigLA](https://sigla.phis.me/) (CC BY-NC-SA 4.0). The pairs below are hypotheses about adjacent fields. A symbol attached to \*303 labels the compound sign. It adds no numerical fraction here.

| Object and passage | Working sequence | Qualification |
|---|---|---|
| KH 7a.2–4 | A571 10 then A624 J, A571 4 then A624 B | A624 is \*303+D. Neither association fixes a direction of exchange. |
| KH 7a.4–5 | A571? n then A624 1 JE L₂[ | Fracture below a surviving ten, eight units. GORILA p. 29 permits 18, 28 or 38. The category and the end of the amount are uncertain. |
| KH 7b.3 | SI 14 then A627 2 | See p. 31 and [the sign index](https://www.lineara.eu/documents/KH-7b/). [A627](https://www.unicode.org/wg2/docs/n3755.pdf#page=14) is \*303+K. Pairing the quantities and using one scale across modifiers are additional premises. |
| [KH 11.2, pp. 38–39](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=63) | SU 3 then A626 K L₂ | A626 is \*303+E. Pooling this with the A571 entries requires justification. |
| [KH 22.1, pp. 54–55](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=79) | SU 7 then A626[ | Right edge lost. T denotes a hypothetical amount after A626. |

The [KH 7b drawing](https://sigla.phis.me/document/KH%207b/) shows that a single horizontal ten can sit beside the **top** of a two-tier units block. Its position on [KH 7a](https://sigla.phis.me/document/KH%207a/) therefore cannot establish a second stroke below it. I also screened the SigLA drawings of KH 4, 5, 6, 11, 23, 38, 84 and 86, the hand comparison set listed in [Van Soesbergen, p. 26](https://www.bruna.nl/images/active/InkijkPDF/cb/9789402158052.pdf#page=26). I found no clear multi-ten parallel with comparable units to calibrate the missing area. These tracings reflect the same objects. I could not resolve the damaged tens or prove that the amount ends at L₂.

[KH 22](https://sigla.phis.me/document/KH%2022/) and [KH 23](https://sigla.phis.me/document/KH%2023/) do not supply the proposed amount. Van Soesbergen's [possible join, pp. 43–44](https://www.bruna.nl/images/active/InkijkPDF/cb/9789402158052.pdf#page=43), concerns the left side. See also the [older source audit](../049/khcritic/LOCATORS.md). No new physical join or inspection of the clay is claimed.

## 1 · Try to transfer the model within KH 7

Assume every counted unit contributes one of two positive amounts u < v, with the same rates and measurement scale for the entries tested. Put J = ½, E = ¼ and 0 < L₂ < K < ⅛. The last amount on the front is 7/4 + L₂ + c with c ≥ 0. A closed reading sets c = 0. B stays between zero and ¼ unless specified. These are test conditions.

**The reverse immediately challenges a twofold cap.** Ten at ½ average 1/20. Fourteen at 2 average 1/7. Consequently v/u ≥ 20/7, even allowing arbitrary mixtures between the extremes. [A cap of two fails](queries/reverse_capped.smt2). A linked model using K and L₂ as the rates would fail even sooner because K < ⅛ < 1/7.

**A sharper consequence follows if B = ⅕.** Ten and four then have equal means. If p and q count high shares among them, p/10 = q/4, so p is 0, 5 or 10. The latter two force v < 1/10 or v = 1/20, both too small for the reverse. Thus p = q = 0 and u = 1/20. Thirty-eight units require at least 19/10. With c = 0, the amount is below 15/8. [The 38 branch fails](queries/reverse_fifth_38.smt2) without using KH 11 or KH 22.

[Both smaller counts fit together](queries/reverse_common_18_28.smt2). Take u = 1/20, v = 3/20, K = 1/10, L₂ = 1/20. The reverse uses thirteen high and one low share. On the front, either nine high among 18 or four high among 28 produce 9/5. Thirty-eight low shares work with [an additional 1/10](queries/reverse_fifth_open_38.smt2). This is a sensitivity case with an unobserved extension. [Allowing B to vary](queries/reverse_symbolic_B_38.smt2) also admits 38 with no extension.

This challenge was added after inspecting the reverse. It tests how far a common-rate argument can travel. SI and A571 differ, the goods signs differ and even the association of 14 with 2 is uncertain. The case for B = ⅕ itself partly draws on the two front entries, as [Corazza 2023, §4.8](https://amsdottorato.unibo.it/id/eprint/10975/1/Tesi.pdf#page=97) discusses. The model cannot adjudicate the numeral independently.

## 2 · Exactly what would a new KH 22 reading decide?

Leave the reverse out here. [C049](../049/khcheck/EXTEND.md) proposed testing T < ¼ when KH 7a ends at L₂, u = L₂, v = K and the same two rates apply to KH 11 and KH 22. The KH 11 equation then forces v = 2u. I reproduce that conditional result. It depends on closure.

**A small continuation defeats the quarter cutoff.** Take u = L₂ = 1/30, v = K = 1/15 and B = ⅕. Assign five high shares among ten, two among four, and 26 among 28. All SU shares on KH 11 and KH 22 are low. The last amount on KH 7a is 54/30 = 7/4 + 1/30 + 1/60. This [counterexample](queries/continued_28.smt2) gives T = 7/30 < ¼. The constructed extension is half of L₂. [Corazza et al., Tables 1 and 8](https://cris.unibo.it/retrieve/e1dcb336-9b0e-7715-e053-1705fe0a6cc9/Montecchi_JAS_125_2021.pdf#page=2) list an L₂ L₄ combination and propose a half relation. Their absolute fraction values differ from this construction. The example supplies no reading of an extra sign on KH 7a.

### A sharp replacement

Assume only that the ten use two rates u < v ≤ 2u, the last group receives at most v per unit and the seven receive at least u per unit. Retain J = ½ and a last amount strictly above 7/4. This leaves the tail open. There is no need to equate rates with written signs, use B or interpret KH 11.

If p of ten use v, then ½ = (10 − p)u + pv. Since v ≤ 2u, this gives u ≥ 1/(20 + 2p) and v ≤ 1/(10 + p). Now n v > 7/4 limits p. Hence T ≥ 7u gives sharp bounds.

| n | Largest possible p | Smallest T | Exclusion and attainment |
|---|---:|---:|---|
| 18 | 0 | 7/20 | [below](queries/below_18.smt2) · [at](queries/attain_18.smt2) |
| 28 | 5 | 7/30 | [below](queries/below_28.smt2) · [at](queries/attain_28.smt2) |
| 38 | 10 | 7/40 | [below](queries/below_38.smt2) · [at](queries/attain_38.smt2) |

**A compatible T below 7/30 selects 38 under this model. Below 7/40 the entire model fails.** Equality at 7/30 cannot separate [28 from 38](queries/common_28_38.smt2), even with the same rates, signs, B = ⅕ and no extension. The bounds are necessary. Exact mixtures can leave gaps between them.

Three challenges delimit this result.

- **Continuous shares.** Allow every amount between u and v. For n = 28, v > 1/16 and T > 7/32. This is sharp. For sufficiently small positive d take L₂ = d, u = (7/4 + d)/56, v = 2u, K = 3u − d. Use 1/20 for the ten and four, v for all 28 and u for both SU entries. See [the endpoint](queries/continuous_exclude.smt2) and [a nearby fit](queries/continuous_near.smt2).
- **Wider spread.** [A cap of 2.001](queries/small_ratio_change.smt2) already admits 28 just below 7/30. With no ratio cap, [one system](queries/triple_free.smt2) gives T = 7/40 for all three counts. Use u = 1/40, v = 13/120, K = 1/24, L₂ = 1/30 and B = 11/60. Use three high among ten, one among four and only low for SU. The last group needs 16, 13 or 10 high shares respectively. All three totals agree exactly.
- **Same label only.** Even if transfer to KH 7 fails, SU 3 and SU 7 both precede A626. With common shares in a twofold range, T ≥ 7u and K + L₂ ≤ 6u. An exact [copy of K L₂ after seven](queries/repeat_capped.smt2) would falsify that local model without assigning either sign a value. Equality first becomes possible at a [7/3 rate ratio](queries/repeat_boundary.smt2).

## Decision and reproduction

Retain all three readings. The strongest feasible source test is a secured right-side amount on KH 22. Compare it with KH 11 before extending a rate system across changed signs. A new image of the surviving KH 7a surface or pre-assembly edges could independently test the tail and numeral. Never restore the tested values from arithmetic.

Run `python3 -B research/iterations/059/check.py` from the repository root. It checks 31 SMT-LIB cases with [the C055 Z3 engine](../055/formal/engine.py), 19 satisfiable and 12 inconsistent, three inclusion-minimal grouped conflicts, 14 deletion witnesses and 11 independent exact constructions. Use `--out NEW_DIRECTORY` to regenerate separate outputs. The [results](results.json) store rational assignments. A deletion witness satisfies the reduced conflict minus one group. The independent constructions use p, q and r for high shares among ten, four and n. These are overlapping logical tests. No frequency interpretation applies.
