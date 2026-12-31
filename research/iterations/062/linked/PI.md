# Can another tablet supply PI in ZA 15a.5?

31 December 2026 UTC. **Retain SI-[?]-KI** in the strict layer. The compelling order-based supplement PI is not a reading from the preserved strokes. Consequently the second matched quantitative row on which the [strongest Zakros conclusions](ZAKROS.md) depend remains conditional.

Iᵇ-NU-MA-RE precedes SI-PI-KI on ZA 4a and ZA 5b. That sequence predicts PI on [ZA 15a #23](https://sigla.phis.me/document/ZA%2015a/). [GORILA III pp. 182–183](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=207) shows a deep loss in the photograph and extensive stippling on the drawing. The outline of the intervening damage should not count as strokes. A small angle at the top and a short stroke at lower left are the most useful survivals. The normalized PI is dotted. The public index gives a question mark and abstains on the word. The 1,721-record overlay prints SI-PI-KI on all three objects. No other intact SI-?-KI type occurs there. The hypothesis was already exposed before [freezing the visual test](PI_PLAN.md).

## Test against a different reference set

All sure syllabograms in the [indexed SigLA words](../../../base/corpus/sigla_sequences_2026-09-07.json) on other Zakros tablets were matched to the live sign view, with subscripted RA₂, TA₂ and PU₂ retained. [Every source](pi_index.json) was available. The main reference set drops both donors and all of ZA 15. Hold each control's entire tablet out for its check. Classes available only on the test tablet count as misses. Compare to each class's nearest occurrence and its closest two averaged, the latter requiring at least two available. [Full results and alternatives](pi_results.json).

| Normalization and rule | All correct | PI correct | False PI | Target | PI rank |
|---|---:|---:|---:|---|---:|
| Square, nearest | 102/268 | 4/6 | 7 | JA | 15 |
| Square, two | 101/268 | 3/6 | 7 | KA | 9 |
| Preserve shape, nearest | 90/268 | 0/6 | 9 | KO | 15 |
| Preserve shape, two | 95/268 | 2/6 | 7 | TU | 6 |

Including all 321 controls, with all nine PI, the four rules call JA, KA, KO and JA. The two square rules miss both SI-PI-KI exemplars when each control is held out and disagree markedly across checks. Their low recoverability prevents exclusion of PI. So does the difference between missing material and negative space. No reason to replace PI by one of the top calls follows from this comparison.

## Severe loss check

After inspecting the target, [mask_loss.py](mask_loss.py) separately removed its 32 small connected islands of 120 or fewer pixels and kept the two much larger components of 563 and 1,447 pixels. Coordinate normalization still includes the original full damaged region. The surviving observations alone measure distance to nearest ink on a candidate. A gap in the target cannot penalize a candidate for having an extra stroke there.

Simulate that severe loss on the 268 controls by keeping only two small windows at the apex and lower left. This post-hoc diagnostic is generous in leaving stippled material on the controls, and crude for shapes with different proportions. Seventeen are blank in the windows. The two rules achieve 12/268 and 20/268, recovering one and zero of six PI with four and six false PI calls. Both put TA first and PI second for the real target. The remaining strokes allow a TA-like reading but the control performance cannot support it. The decisive observation would be a readable crossbar, central stem and base defining the PI form, or a repeated continuation in an independent series. An image cannot restore a missing chip.

## Reproduction and credit

[pi.py](pi.py) checks the selection and scores [the symmetric distances](pi_distances.json) to one millionth of one grid cell. Optional source replay uses [pi_masks.py](pi_masks.py) then [mask_loss.py](mask_loss.py) in a private folder with Pillow, NumPy and SciPy. Filenames use the one-based number. In the example ZA 15a #23, [the source](https://sigla.phis.me/document/ZA%2015a/ZA%2015a_22.png) uses the zero-based suffix 22. SigLA by Ester Salgarella and Simon Castellan. Derived selections, shape summaries and scores retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), with changes including selection, geometric normalization, distances and control tests. No source image is redistributed.
