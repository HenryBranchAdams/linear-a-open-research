# A measured output changes rate on a second register

31 December 2026. [Forecast](TRANSFER.md) frozen at 2e3d8ff before
opening the 80 Dl entries in [the pinned source](PROTOCOL.md).
[Prior exposure](EXPOSURE.md) includes the predictions from published
scholarship. The custodian knew the signs. This tests a rule across
registers, with a change of rate specified in advance. It is separate from
the earlier blind experiment. Results are **one** strong arithmetic case,
six further wool comparisons allowing gaps, and a more widely repeated
modifier. A second edition does not supply a second ancient witness.

## The intact comparison

[KN Dl(1a) 946 + fr.](https://liber.cnr.it/tablet/view/3398), DĀMOS 874,
hand 118. In normalised order the upper line reads *po-ti-ni-ja-we-jo*
OVIS:f 70 LANA 7. The lower has *ke-u-sa / si-ja-du-we* followed by
*o ki* OVIS:m 70 and *o* LANA 7. In the photograph both wool amounts
occupy the right part of their lines. Only the second has the prefixed
o. LiBER gives no disputed numeral here. The identity of a mark as a
unit, commodity, name or qualifier uses the deciphered comparison.

**Functional gloss.** Potnia-associated, female sheep 70, wool 7.
Ke-u-sa / Si-ja-du-we, shortfall of lambs 70, shortfall of wool 7.

**Reading.** The recorder entered a flock of seventy ewes against Ke-u-sa
at Si-ja-du-we. Seven wool units were accounted for. Seven more and the
seventy expected lambs remained outstanding. The ordinary interpretation
assumes a quota and the traditional reading of o. No date of delivery,
reason for the deficit or personal transfer is reported. Treating
po-ti-ni-ja-we-jo as a relation to Potnia leaves the legal character of
that relation open.

The two registered wool shares predict 5 × (7 + 7) = 70, in agreement
with both animal counts. Keeping the four-rate from Dk gives 56.
Removing o wool gives only 35 at the five-rate. Neither discrepant
prediction is within half an M, i.e. 1/6 of a wool unit. Exchanging
the interpretation of the two sevens is numerically invisible.
[Halstead, Minos 25 pp. 346–347 nn. 7–11](https://gredos.usal.es/bitstream/handle/10366/73464/Lost_Sheep%3F_On_the_Linear_B_Evidence_for.pdf?isAllowed=y&sequence=1#page=4)
discusses the rates, collector and divine associations and the traditional
interpretation of these breeding records. His less restrictive screen
admits more apparent matches and his note 7 already lists this record.

## Eligibility and scope

[transfer.py](transfer.py) reads the complete [derived token ledger](dl.json).
An entry identifies the DĀMOS id, heading, hand, joins and each line of
the principal face. A token gives class, content or opaque code, then
flags. The same opaque function is used as in [mask.py](mask.py). The
supplement keeps resource signs and four potential modifiers readable.
Q is an unresolved mark, WE a distinct class, and a final isolated :m
fragment an uncertain item. The [results](findings.json) list observed
groups, exclusions and signed differences by number, in animals for
E = R and in wool for rates. The strict filter requires clean explicit
groups and excludes an interior represented gap or trace, an unassigned
number, orphan unit, or broken item, amount, modifier or subunit. Even
a left-edge break on the lower line triggers this filter if between
quantified groups. Only one change is allowed in the sensitivity below,
retaining otherwise clean groups across intervening breaks. No hidden
amount is supplied. A residual on a broken example is a discrepancy
against visible quantities.

Of 80 tablets 59 are in Dl(1), including 1a and 1b. Twenty others enter
the secondary comparison and Dl 47 remains outside the primary scoring.
No extra case passes the numerical filter outside Dl(1). Excluding all
numbers in the exposure note leaves the numerical results unchanged.
All eight numerical carriers below are assigned to hand 118. They test
the same administrative practice, not independent inventions or scribes.

## A status that crosses items

Of direct, unflagged, same-line word + item + integer triples in Dl(1),
o occurs on seven tablets before OVIS:f, on one before OVIS:m in the
DĀMOS branch of 948, and on ten before LANA. Requiring also a clear
explicit M tail where present removes 930 from the latter, leaving nine.
The earlier-amount requirement for a second amount on the same item gives
six OVIS:f and nine LANA carriers, eight LANA under the subunit screen.
The nested o ki OVIS:m has 21 carriers. A further example of o ki has
unsexed OVIS. Nested matches and the direct ki text are dependent.
There is no transfer of pa, pe, ki or any of the five other immediate
words to wool. The latter are e-pe-ke, po-ti-ni-ja-we-jo, po-ti-ni-ja-we,
sa-qa-re-jo and e-se-re-e-jo. Including the other 20 records adds one
o OVIS:f carrier and one o ki OVIS. The two-domain o prediction survives.
This favors a transferable qualifier over a lexical subtype confined to
one good. A general adjustment could have the same distribution.

## What the missing rows would change

E sums all OVIS:f, R sums ki OVIS:m, W sums LANA with M at 1/3.
All include o. The plus sign joins a plain amount to a marked amount.
An o alone means only the marked amount was recorded in that comparison.
A blank class provides no value. Every row except 946 fails the primary
no-gap rule. These are document scores, not scores per matched equation.

| KN Dl(1a) | E | R | W | E − R | E/5 − W |
|---|---:|---:|---:|---:|---:|
| [412](https://liber.cnr.it/tablet/view/3378) | 50 | o 50 | — | 0 | — |
| [933](https://liber.cnr.it/tablet/view/3390) | 40 + 20 | o 60 | 3 + 9 | 0 | 0 |
| [938](https://liber.cnr.it/tablet/view/3393) | 50 | 40 + 10 | 7 + 3 | 0 | 0 |
| [946](https://liber.cnr.it/tablet/view/3398) | 70 | o 70 | 7 + 7 | 0 | 0 |
| [947](https://liber.cnr.it/tablet/view/3399) | 80 | 10 + 70 | 11 + 5 | 0 | 0 |
| [949](https://liber.cnr.it/tablet/view/3401) | 40 + 20 | o 60 | 2 | 0 | 10 |
| [950](https://liber.cnr.it/tablet/view/3402) | 50 | o 50 | 5 + 5 | 0 | 0 |
| [952](https://liber.cnr.it/tablet/view/3403) | 40 | o 40 | 5 + 3 | 0 | 0 |

* E = R succeeds 8/8. Excluding o ewes gives 6/8. Excluding o lambs,
  with or without excluding o ewes, gives 0/2 where an unmarked ki
  amount is actually legible. Report the other six as abstentions.
* E = 5W succeeds 6/7 and E = 4W succeeds 0/7. Omitting o wool gives
  0/7 either way on the ewes. Omitting only o ewes gives 5/7. No score
  changes with a half-M allowance. On 949 the LiBER apparatus notes a
  possible trace of o [LANA at the right. The five-rate would require
  ten more wool units. This is an implication of the rule and supplies
  no warrant to restore them. The cut-off edge is visible in the photo.
* In 933, counting o 20 changes the ewe figure from 40 to 60 and counting
  o 9 changes the wool figure from 3 to 12. Both are required for the
  five-rate. In 938 and 947 including marked lambs closes a livestock
  gap of 10 and 70 respectively. On 938 LiBER .B also reports a possible
  erased o **between** LANA and 3. The recorded order uses the active
  o before the item. The print is too coarse to establish the alteration
  independently. Neither a new status nor a new amount follows from
  the erased sign.
* Because E = R, both R = 5W and E + R = 10W also score 6/7. For the
  exact hits alone W = pE + qR requires only p + q = 1/5. The
  [formal witnesses](wool/results.json) give pure ewes, pure lambs and
  equal contributions. Every nonnegative split on the segment works.
  Another tablet repeating that ratio cannot separate these explanations.

## The sign that makes 948 work

[Dl 948 + 977](https://liber.cnr.it/tablet/view/3400), DĀMOS 876, is
outside the primary arithmetic comparison. With 20 ewes, o 30 animals,
o ki 50 lambs and 2[ … ] o 8 wool, **the edition matters**. DĀMOS has
o OVIS:m 30, LiBER o OVIS:f 30. Under the registered sex-specific coding
only the female sign yields E = R = 50. This test does not require a
restoration in the wool gap. Under the additional five-rate with no
other wool, the two visible amounts would already account for ten units.
The photograph shows the break and small outlines of two left-hand
animal signs. Their similarity does not settle the sex marking from
this reproduction.

The alternative is substantive. Halstead p. 346 n. 9 takes the masculine
reading seriously and allows sex to be immaterial for missing sheep.
Include either sex in the o 30 position and both editions satisfy
the same count. [wool.py](wool.py) gives both sign assignments before
applying the rule, only the female one with strict sex, then both again
when the rival grouping is allowed. The comparison is retrospective.
Arithmetic cannot overturn the material reading. A clear example of o
with a discordant sex sign and a complete lamb-and-wool account could
separate the conventions.

## Additional failures and alternatives

* [934](https://liber.cnr.it/tablet/view/3391) has disputed 17 or 16,
  19 or 18, WE 6, ki 6 and o ki 24. No pair of the first two equals 30.
  Counting WE with the ki amounts selects 17 + 19 = 6 + 24 + 6,
  an alternative already in Halstead n. 8. WE as a new member is a
  further accounting assumption.
* [943](https://liber.cnr.it/tablet/view/3396) with 90 ewes and
  11 wool plus o 7 or 8 would select 7 under the five-rate. LiBER
  suggests a possible correction from 8 or accidental loss of a stroke.
  The end of the photographed line does not resolve intention.
* [463](https://liber.cnr.it/tablet/view/3381) has unsexed ki sheep
  5 + 45. If forced into R these never match 35 plus any of LiBER's
  45, 46, 55, 56, 65, 66. With the doubtful wool reading fixed at 16,
  only 45 gives the five-rate. Most numerals are indistinct, a reason
  to retain this as a failure of direct extension.

These interventions use the LiBER apparatus and are conditional probes.
The photographed items checked here are 933, 938, 943, 946, 947, 948 and
949. Credits and reproduction limits are the same as in
[the Dk audit](AUXILIARY.md). The next discriminant is a same-hand
account with unequal clear totals and a separate wool amount. Neither
this Greek vocabulary nor the factor five is a prior for a Linear A
reading.
