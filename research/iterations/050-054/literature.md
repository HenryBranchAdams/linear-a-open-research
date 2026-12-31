# Testing B outside the ration accounts

**A third candidate, 3/16, follows from an exact proportional rule on two Haghia Triada tablets.** Unlike 1/5, this value selects 38 on KH 7a even when we let the two rates vary freely within the bounds below. The test depends on the damaged end of the Khania entry. Its strongest version also makes a numerical prediction for HT 16 that works only if one crosses a divider.

## The source comparison

I inspected the archived [GORILA I, pp. 32–33](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=68) and [pp. 36–37](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=72), including photos, drawings and editorial tables, then the [volume V corrections, p. 71](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=124). No physical inspection. In the sequence below vertical bars are visual separators, dots are inscribed dividers. I retain sign names rather than assuming translations. A702 is B, regardless of how an index renders its numerical value.

- HT 16 has KA-KU-PA · DI-NA-U F · **AB54 B | *188+KU EF** | SA-PO ZE K. The reading around SA-PO is uncertain. The terminal K is separate from that uncertainty.
- HT 20 has PA-RO-SU · KU-MA-JU E | QE-KU-RE · DI J | *21M F | SA-RE-JU F | **AB54 E | *188+KU J**. The corrected table separates the *21M F entry from DI J. Reading the original tabulation as one amount JFF would corrupt the test. In the original apparatus the two F-like signs may be over an erasure.

[Perna (1994)](https://www.academia.edu/2115721/The_Roundels_of_Haghia_Triada_Kadmos_33_1994) attributes both tablets to hand 10. [Uchitel, table 4, p. 11](https://gredos.usal.es/bitstream/handle/10366/133945/Ships_and_shipment_in_Minoan_Linear_A.pdf?isAllowed=y&sequence=1#page=3) compares the exact pairs. [Nosch and Weilhartner, p. 127, fig. 6.12](https://www.academia.edu/145887512/) distinguish their AB54 shapes while keeping the identification. The same hand and sequence strengthen a common template, but supply only one scribal comparison. In both, AB54 is the last sign of its line and the amount wraps to the next line, followed by the second label and its amount on that same line. The line break does not divide the accounts there. Wc 3019 has AB54 on the face and E on an impression, with no *188+KU amount to test the ratio.

A [2012 discussion](https://minoablog.blogspot.com/2012/04/exploring-cretan-numeral-system.html) already proposed comparing the ratios and rounded toward one fifth. With J = 1/2, E = 1/4 and F = 1/8 the exact equation is

    (E + F)/B = J/E = 2, hence B = 3/16.

| B | Second amount divided by first on HT 16 | Observed EF minus twice B |
|---|---:|---:|
| 1/6 | 9/4 | +1/24 |
| 3/16 | 2 | 0 |
| 7/36 | 27/14 | −1/72 |
| 1/5 | 15/8 | −1/40 |

There is no statement of proportionality. A common additive increment instead requires B = F, implausible if signs are distinct. A fixed sequence of independently varying goods allows any B. Equal shares on KH 7a.3–4 imply 1/5 and thus cannot hold simultaneously with the exact HT ratio. [Corazza et al. (2021), tables 1, 3 and 8](https://www.sciencedirect.com/science/article/pii/S0305440320301357) distinguish attestation, earlier proposals and optimized values. Their sign order and proper-fraction logic allow 3/16 in JEB and EB. Their preferred 1/5 also reflects model choices about efficiency and plausible fractions.

## Three successive tests

1. **No HT personnel assumptions.** Set B to 3/16 from the ratio. On [KH 7a, III pp. 28–29](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=53), use only 10 at J and 4 at B. Each counted item takes either K or L₂ with 0 < L₂ < K < F. Of 55 possible pairs of high counts, 25 give positive ordered rates within the bound. At exactly 1 + J + E + L₂ on the last entry, 13 of those rate pairs work, all at 38. This result requires no assumption that plain *303 and *303+D have equal units. Fixing K at 1/16 leaves L₂ at 3/64, 1/24 or 1/32.
2. **Add the previously proposed SU interpretation.** On [KH 11.2, III pp. 38–39](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=63), three shares summing to K + L₂ must all be small, so K = 2L₂. This assumes that the SU 3 entry with *303+E has the same rate pair as the differently labeled entries with *303+D. Let p and q count high shares among ten and four. Then 8(4 + q) = 3(10 + p), forcing p = 6 and q = 2. The two rates are K = 1/16 and L₂ = 1/32. Even 28 high shares only reach 1¾, short of the positive tail. The exact ending would imply 38 with 19 high. KH 22 SU 7 would now require 7/32 if uniformly low, or 7/32 through 14/32 in increments of 1/32 otherwise. The amount has not survived.
3. **Return to HT without fitting its final K.** In the final four amounts on each face, subtract the two bold entries from the set. The remaining two amounts sum to the AB54 quantity on both faces, F + K = B on HT 16 and F + F = E on HT 20. This was spotted retrospectively. The four amounts cross a divider on HT 16 and one putative component comes after the pair. A stricter requirement for uninterrupted label–quantity pairs and both components preceding AB54 works only on HT 20. The 049 index contains only these two intact tablet faces with at least four amounts expressed entirely in J, E, F, B and K, using the filter in ht16.py. No validation face remains. The associated permutation counts condition on already fitted values and handpicked windows. They are not significance tests.

## Why 18 and 28 fail even without a cap on the high rate

This direct proof drops SU, the high-rate cap and the identification of K with the high rate. It still needs the last fraction to be exactly the low share. Take low share ℓ > 0 and high share ℓ + x with x > 0. Write p, q, r for the numbers of high shares in the groups of 10, 4 and n. Under B = 3/16,

    10ℓ + px = 1/2
     4ℓ + qx = 3/16
    (n − 1)ℓ + rx = 7/4.

Twice the first equation minus five times the second gives sx = 1/16 where s = 2p − 5q. Thus s is a positive integer and has the same parity as q. Since ℓ = (3s − q)/(64s), positivity also requires q < 3s. Substitution gives

    4r = (115 − 3n)s + (n − 1)q.

- At 18 the right side is 61s + 17q. Its minimum is 78 at s = q = 1, exceeding 72.
- At 28 the right side is 31s + 27q. Only (s,q) = (1,1) or (2,0) keep it at most 112 with matching parity and positive ℓ. These require 14½ or 15½ high shares.
- At 38 take s = q = 2. Then p = 6 and r = 19. The shares are 1/32 and 1/16.

This argument concerns indivisible assignments to counted units. The text does not establish that interpretation.

## Where the proposal breaks

- If the end continues by L₆ = L₂/3, then K = 5/64, L₂ = 3/64 and respectively 1, 0 and 16 high shares fit ten, four and **28** exactly. The last quantity is 116/64. This defeats test 1 without SU. No L₆ is being restored on the clay. The separate ]B L₆ on line 6 cannot be silently attached.
- In the free-rate test, 46 of 273 reduced positive rational choices below 1/4 with denominator at most 60 excluding F and 1/5 give 38 alone. That ratio describes an artificial grid. It does not measure ancient likelihood. F is excluded as a duplicate single sign, 1/5 because it makes the two-equation system singular for some counts. The script separately checks 1/5 under SU. It permits all three readings across solutions. Under SU, 1/6 gives 28 or 38.
- The proposal would give B the same value as FK ([PH 1b.2, I p. 287](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=323), at a break), and BB the same as EF ([ZA 8.6, III p. 165](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=190), compared with HT 16.3). This is a cost if one expects economical notation, not a disproof. In particular, different conventions may operate at different sites.
- The specific 1/32 and 1/16 shares fail if extended unchanged to the HT 27a *303 account. Even 335 small shares exceed 9 + J + E + B = 9 15/16. The alternative 355 fares worse. A positive finding for the AB54 ratio would challenge the earlier universal share model.
- The recorded adjacency is stronger than the hypothesized arithmetic. Nothing here decides the goods, direction, or participants. A new intact AB54 amount followed by *188+KU should have the second amount double the first under this ratio rule. If a third case has two preceding amounts, their sum is a separate and more fragile prediction.

## Reproduction

Run `python ht16.py` with `ht16_inputs.json` in the same directory. To rebuild that small subset, pass the path to the unzipped `iterations/049` directory as argument. The input retains sign strings only. The original archived scans are under `iterations/047/source/sources` and `iterations/045/corpus/sources`. The scans for PH 1b, ZA 8, KH 7a and KH 11 were checked at the tabulation level. The analysis builds on the SU derivation in `049/khcheck/EXTEND.md`.
