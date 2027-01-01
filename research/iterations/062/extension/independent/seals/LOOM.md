# The E mark fits one textile entry, leaving two impressions unexplained

[Design, fda6668](LOOM_CALL.md) · [indexed rows](loom/rows.csv) · [exhaustive fixed-value test](loom/subsets.csv) · [exact checks](loom.py). 1 January 2027. The proposed match and its strongest objection are published. HT 20 was known at registration. HT 16 and 38 were scored after the call in this exercise, with prior corpus exposure possible. This is a retrospective adjudication of an existing comparison.

## What survives on the objects

* [HT Wc 3019, HM 73](https://lineara.xyz/papers/GORILA-Vol2.pdf#page=138) carries a horizontal bar with uprights and internal strokes on the face and a bent stroke E on the side. The flattened reader's WA E is **not** a line of two syllables. [Catalogue](die112/catalogue.csv) gives CMS II,6 no. 33, three impressions. For the location of E over one impression and the proposed hand see Montecchi, [*Contare a Haghia Triada*, pp. 201–202](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=212), [232](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=243) and [302](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=313). The published side detail alone cannot independently establish the complete count. The C049 hand field for the roundel is empty.
* [HT 16.2–3](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=69) has **loom B / *188+KU EF**. [HT 20.4–5](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=73) has **loom E / *188+KU J**. On each tablet the measure of the loom begins the next written line. Printed tabulation and sequence support the same two successive item fields. Both belong to indexed hand 10. [Corrigenda](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=124) do not replace B or E here. Montecchi treats the two as possible pages of one register. Interpret the sign provisionally as cloth or a textile category. The loom-like variant, transcribed *54 here, does not warrant that meaning for every AB054.
* [HT 38.3](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=109), hand 8, presents two rectangular modified signs **TELA+KU 2 / TELA+*312 1** in one line before an empty fourth. The second modifier may be ZO. Its identity need not be resolved to see that these are distinct categories. Damage above the entries does not identify them as components of the same receipt.

## Forecast and nearest histories

As a field-level translation the holder of HT 20 wrote “Enter E of the loom item, then J of the *188+KU item.” On HT 16 the analogous instruction would give B and EF. The entry order transfers. No term explicitly identifies the holder of the seal, delivery, destination, or even which of these marks describes goods in motion.

**The second plain entry fails both predictions** by graphic identity. Two whole units plus E, if one impression is replaced by its marked value, never occur. A second bare E predicted by a repeated process also fails on HT 16, which has B. Treating B and E as potentially synonymous numeric values reopens that second prediction arithmetically. The graphic mismatch remains.

With 0 < B,E < 1, neither plain row nor both together reach 2 + E, 3, or 3 + E in a common unit. After assigning HT 20 to the E impression one needs **two whole units elsewhere** for a quantity-preserving certificate. Without treating the marks as proper fractions this numerical exclusion lapses. The ordinary conventional example B = ⅓ and E = ¼, used only to tabulate all 16 subsets, yields exactly one fit per target. The mask order is HT 16, HT 20, HT 38 first and second.

|Target|Mask|Cost|
|---|---|---|
|E|0100|HT 20 already selected, two other stamps unexplained as units|
|2 + E|0110|Bridge two hands and treat KU as interchangeable with plain|
|3|0011|Pool unlike modifiers and drop the marked E from the amount|
|3 + E|0111|Both bridges and a different account of what E modifies|

The arithmetic fits introduce real differences of subject or document. None is independent evidence of a bridge. Montecchi's split over two or three tablets preserves the missing quantity at the cost of an unattested record or link. A process history can treat the count as three checks of one transaction instead. Either store receipt or store issue of E with two further records outstanding has the same signs. [Room 59](VILLA.md) contains a roundel in a storage assemblage, but the identification of **this** roundel with it partly uses the textual resemblance under test.

## What would change the reading?

A securely joined or separately linked second record of two unmodified units in the same measure, with an independent link to die 33, would support the split. A matched series with unchanged posting but different impression counts and independently identified steps would support the process. Identifying a holder with a signatory function would still require evidence of custody and the direction of the event. The bare E cannot by itself discriminate a quantity from a qualifier.

Run from this directory with Python 3.12 and the C055 Z3 environment using `python3 -B loom.py`. The 146 checks include 70 reduced conflicts and 142 deletion witnesses. Each fixed-value subset also receives an independent exact-rational sum. Queries concern arithmetic possibilities, not frequencies of ancient practices.
