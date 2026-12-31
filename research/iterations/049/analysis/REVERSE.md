# One point, two incompatible accounts

Campaign 049, P17–P24. This note governs the interpretation of **HT 123b** wherever an earlier screen uses the tabulated 10. It also qualifies the older C048 comparison with We 1021. No assumption about the language or direction of a transfer enters the computations.

## Is the point after *188-DU a number?

[GORILA I, pp. 212–213](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=248) tabulates ten. [GORILA V, p. 74](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=127) inserts marks in the tabular column for b.3 and b.4. [Schrijver 2014, §2.3.3](https://www.academia.edu/38399897/Fractions_and_food_rations_in_Linear_A) reads this as replacing ten with punctuation. He also compares the marks in the image and credits earlier corrections. [Montecchi 2019, pp. 146 and 240](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=251) still counts ten and discusses a comparable point on a separate nodulus. I visually checked both editions of the tablet and the photograph. The [SigLA catalogue](https://sigla.phis.me/document/HT%20123b/) lists DU then TU as positions 14–15. Its sign view omits normal integer tokens elsewhere as well. It cannot decide the issue. Its sign 20 is labeled L, illustrating a further caveat about the L₂ alias used here. HTML digest d5c7b2229b0597aa4bb97616716125567a045cb429ac662c5c4d6a2334e351fd.

The following is a **within-image check** of the published visual comparison. Use the original 1,232 × 1,618 grayscale pixels embedded in the archive scan, page 248, without scaling. Read marks.py and extract.py for coordinates and the precise decision rule. Local samples are in patches.json. Radius 6 or 8 pixels, 3×3 or 5×5 averaging to mitigate the printed screen, then either three fractions of local contrast or three fixed differences from the background. Measure the connected dark area at the nearest local core. Classify only if all four marks register, both tens are larger than the divider and the target is closer in area to that divider than to either ten, or closer to both tens than the divider. The elongated b.2 is reported separately. marks.json rows give radius, blur radius, threshold, b.3, b.4, upper and lower b.6, b.2 and outcome.

| Example using radius 6, 3×3 average, half local contrast | b.3 disputed | b.4 divider | b.6 upper ten | b.6 lower ten | b.2 |
|---|---:|---:|---:|---:|---:|
| Photograph, pixels | 25 | 13 | 59 | 54 | 14 |
| Drawing, pixels | 20 | 15 | 40 | 43 | 20 |

Of 24 photo settings, 16 favor the divider, 8 abstain and none favor ten. In the drawing, all 24 favor the divider. The drawing expresses editorial judgment. The samples share the same marks and settings were selected after seeing the image. They are not votes, independent evidence or a p-value. The target is intermediate. Print screening, erosion, oblique light, a nearby break and different firing or writing pressures can change apparent area. I give the divider the lead for further tests. The image alone leaves the physical verdict open. A separate calibrated three-dimensional observation could overturn this.

**Propagation.** The older proposed match of *188-DU 10 with a dot on HT We 1021 cannot calibrate either object. On the divider branch they do not even supply the same known quantity. The partially matching nodulus is from the Villa while this tablet is from Casa del Lebete room 9. The remaining ligatures are different. We 3020 repeats the group without that putative value. See C048 notes/ROUND_TESTS.md and Montecchi pp. 240–241. Keep a reading of the group distinct from the identity of any person or commodity.

## Conditional literal account

Here and below A denotes the **fraction sign A**, not the syllabogram AB 08. L₂ is a conventional label, not a measured value. The letter J is used for a fractional mark. A dot after DU and a damaged section after KA-NA supply the two main forks. The whole face is a palimpsest. The apparatus flags further overwriting in the closing area.

| Line | Minimal reading on the divider branch | Rival |
|---|---|---|
| 1 | *188 · *308 11, ZA? 1 JE | Second group also indexed *312 |
| 2 | TI-DA-TA · PI-SA 4 | Boundary or separate item uncertain |
| 2–3 | *188 1 | Possibly an adjustment |
| 3–4 | *188-DU · TU-PA-DI-DA JL₂ | Replace the point by ten |
| 4–5 | KA-NA[ … ]SI-DU A | Unknown lost content and grouping |
| 5 | DU-MA-I-NA EF | Scope open |
| 6–7 | KU-RO 20, KI-RO 5[ | 5 may continue |

**No recovered numerals are inserted in this table.** Take J = ½, E = ¼, F = ⅛ and additive tails. With one amount per surviving numeric group, no negative entries, and no 10 at b.3, the known entries sum to

    17 + 2J + 2E + F + A + L₂ = 18⅝ + A + L₂.

If the closing 20 sums all these entries in the same unit and one missing quantity, the missing contribution is **11/8 − A − L₂**. With 0 < A < ½ and 0 < L₂ < ⅛ this is strictly between ¾ and 1⅜. Schrijver supplies 1 E, takes A = 1/12, L₂ = 1/24 and proposes 5[H] so that 20 + 5 + H recovers the other face's 25 + H. With those values the missing quantity is exactly 1¼. **Nothing establishes that the hole held a number or that both faces cover one operation.** For instance 5[ could be bare. There is no independent verb linking the two faces.

## A rival that counts ten

Now require complete use of the eight terms including the 10, each in exactly one of two accounts, either positive or negative. For this test take the final 5 as bare. This generous model has no independent means of telling which marks are subtractions. Let G = (1 + JE) − JL₂ + A − EF = ⅞ + A − L₂. Exactly two of 65,536 possible signed partitions can ever fit within the two real open intervals above.

| KU-RO account | KI-RO account | Requirement |
|---|---|---|
| 11 − 1 + 10 | 4 + G | G = 1 |
| 11 − G + 10 | 4 + 1 | G = 1 |

Both require **A − L₂ = ⅛**. The independent audit in p20audit/ confirms the solution over real intervals. The two solutions exchange a single unit and a signed bundle worth one. They are one constraint. The older proposed 11 − 1 + 10 appears in Younger's archived HT entry, lines 3927–3950. The exact negative signs in G are unlicensed by any demonstrated written operator. These are countermodels, not translations.

This makes a genuinely discriminating formal prediction. With positive L₂, the **1 E restoration requires A smaller than F**, while the **exhaustive signed account requires A larger than F**. The difference disappears if the two accounts can skip just the 1 JE entry. Then 11 − 1 + 10 and 4 + JL₂ + A + EF fit 20 and 5 when A + L₂ = ⅛. With all entries, allowing 5 + ½ also gives an alternative under that same relation. For 5 + 1/7, 5 + 1/9 and 5 + 1/3 there are respectively 4, 2 and 2 full assignments, all requiring at least three negative entries. The observed 5[ alone cannot identify one. See continuous.py, robust.py and p20audit/ for exact boundaries, finite-domain sensitivities, omissions and implementation-independent proof.

## Remove the proposed restoration and carry the evidence across faces

The two sign-size predictions are useful only under the stated scopes. In the ordering constraints reconstructed in C045, J exceeds A and E exceeds F, but there is no independent A versus F order. I checked the relevant GORILA V fraction entries, the inherited C045 combinations and the available archived corpus. Nothing in these sources warrants inserting such a relation from the desired result. Positions such as the A and EF on b.4–5 belong to separate entries.

I searched the C045 expanded 36-value domain with J, E and F supplied separately. All positive pairs for A and L₂ within the specified strict bounds, different from each other and those three fractions, give 957 choices. The possible fills are one or two additive signs, including a unit plus one fraction. I also allowed two fractions whose sum exceeds one to favor rival readings. There are **33 pairs** that allow any such fill, including **six ordered pairs** for the fill 1 E. C045's fixed A = 1/24 and L₂ = 1/20 instead require **77/60**, with no such fill even on the enlarged list. These are retrospective screens. They do not exhaust all possible fractions, sign functions or interpretations of the gap.

Now use the olive-anchored scope on a, 25 + H in the *308 column. Require E, E+J, A, E as its four fractional terms, with no further amount. The relation is **H = ¼ + A**. Take 0 < H < J, following a decreasing reading of J H on HT 93a. The only printed candidate in that interval above ¼ is ⅓. Consequently A = 1/12. Repeating the entire one- or two-sign fill search under that restriction, without prescribing the missing signs or L₂, gives one result.

| A | H | L₂ | Missing contribution on b |
|---|---|---|---|
| 1/12 | 1/3 | 1/24 | 1 E, or 1¼ |

This reproduces Schrijver's numbers by a constrained search. The gap cannot confirm the assumptions that supplied its content. I also tested the reconstructed combination, order and collision checks from C045, letting D and H vary and allowing a new common L base equal to twice L₂. The 1/12 and 1/24 branch survives with 20 D values. The original fixed L base does not allow it. Substituting twice A for the third tail leaves one preliminary fill and none under those added constraints. Dropping J and allowing the third tail to vary freely leaves 14 configurations under the added checks. See restoration.py, domain.py and open_gap.py. The unsigned search treats each possible fraction in the gap as a single sign even when its existence is uncertain. The secondary check requires an assigned sign. The reconstructed checks make no historical claim for the alternate L base.

**Try to break the unique values.** Leave the gap as 1 E but let A range over 1/9 through 1/80, set H = ¼ + A and L₂ = ⅛ − A, and keep D = 1/6. Twenty-five of 72 choices pass the same order and collision tests if arbitrary rational values for H and the L variants are allowed. For example A = 1/14, H = 9/28 and L₂ = 3/56. This gives precisely the same totals. The finite list, not the clay, supplies the uniqueness of the values. What survives the positive model with the 1 E fill is **¼ < H < ⅜** and **A < F**. A direct six on the other face still fails on the shared-tail interpretation.

## Exposed exploratory leads and failed transfers

**HT 8.** The three b entries involving *188, including a ligature, give 1 + 2 + J = 3 + J, matching PA 3 J on a if the last J counts once. If both count, 1 + 2 + 2J equals the suggested older 4 at J = ½. This apparent match is unsafe. Three of twenty three-entry subsets of the six labeled b amounts also give 3½ under the reference values. Permuting the mark labels across rows gives the same denominator. Another four-entry subset works too. Removing the *188 subtotal as a double count changes the balanced 15 to 11½. HT 8 is the only HT tablet group with both the specified isolated PA and selected *188 aliases. HT 103 has PA₃, a different sign. The reverse of HT 123 offers only the looser resemblance 11 = 1 + 10, where the last term is exactly what is disputed. No PA semantics survive. See ledgers.py.

**HT 123, both faces.** faces.py permits the plaster progression to break between its two pairs, tests zero through two effective terminal Js at HT 8, E with or without an added J on the goods entry, A or X in the broken goods tail, and X equal to A, double A or free. It compares a bare six to a lower bound and two candidate KI-RO endings on b. This intentionally gives the ten-reading rival broad scope. When one terminal J counts and X is twice A there is no bare-six solution that also closes both signed reverse accounts at 20 and 5 or 5 + H. Releasing the sign ratio allows solutions. These tests impose no independently attested negative operator. They do not identify the actual account.

## Evidence priorities

A separate photograph with measured pit geometry after *188-DU would directly test the point. A legible same-unit comparison of A and F elsewhere would test the strict alternatives. A recovery of the b.4 surface would be more powerful than another fitted fraction. No rounding or presumed prior ratio should be used to restore the lost b.7 end. Both the physical and mathematical tests reuse published texts.
