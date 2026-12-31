# Can rounding account for HT 123a.9?

**At least six units is the better supported reading.** The GORILA I photograph and facsimile (p. 210) place two rows of three strokes after the final KI-RO at the broken right edge. Compare the clear 3-over-2 cluster at the start of the same line. The third lower stroke at the right is shorter and meets damage. The normalized copy and both summaries on p. 211 give 6[. The apparatus allows six with a following fraction or a possible seventh unit. GORILA V p. 74 supplies no correction at a.9. Montecchi (2019, fig. 17 and pp. 146–148) prints 5[ in her running transcription, 6[ in the immediately following table and explicitly identifies six units before damage in her discussion. Her other 5[ on p. 146 concerns **face b**. This conflict should be recorded. The publications concern one tablet, and the lost ending cannot be read from arithmetic.

## Conditional test

Use Montecchi’s table with its uncertain readings at a.3–5 and no unlisted additions. Take her illustrative J = ½, E = ¼, X = 1/12, H = ⅓. She regards H as problematic. The four KI-RO entries are 1+X, 2+X, J+E and J+E. They sum to **4⅔**. OLIV and *308 sum to 93½ and 25⅓.

| Procedure on KI-RO | Down | Nearest | Up |
|---|---:|---:|---:|
| Round the sum to whole units | 4 | 5 | 5 |
| Round each entry to whole units, then add | 3 | 5 | 7 |
| Round each entry to half units, then add | 4 | 4 or 5 | 6 |

Two equal fractional endings occur twice each. Every whole-unit rule adding the same integer increment for each occurrence of an identical fractional ending yields an **odd** result, 3 + 2r(X) + 2r(J+E). This excludes an exact six without fixing any fractional values. It does not exclude seven at the break. An independent check comes from HT 104, where 45 J + 20 J + 29 gives KU-RO 95. The same rule, preserving whole amounts, would give the even 94 + 2r(J). A tie rule depending on the integer part can escape this second test. HT 104 and HT 123 are assigned to different hands, so only a universal procedure is tested.

In the illustrative calibration, rounding each entry once to an adjacent multiple of 1/n changes the sum by **strictly less than 4/n**. For n ≥ 3 this cannot close the 1⅓ gap to six. Hence the table exhausts ordinary per-entry floor, nearest and ceiling rules that can reach six. None yields six plus a proper fraction. A common grid retaining both other totals requires n divisible by six.

**Surviving alternatives.** Ceiling each entry to half units gives 1½ + 2½ + 1 + 1 = 6, but the same procedure on *308 gives 26½. Grouping KI-RO entries with equal fractional endings before ceiling each subtotal gives 4 + 2 = 6 and also yields 95 on HT 104. This procedure would produce OLIV 94 and *308 27. Eight of the fifteen partitions of four labeled KI-RO rows give six under whole-unit ceiling. A KI-RO-specific convention or hidden subtotals can therefore fit a bare six. There is no independent indication of this rounding sequence. Rounding the separate expression OLIV/3 minus *308 gives six from 5⅚ but bypasses the four written KI-RO amounts.

**Independent ratio check.** Uchitel (2016, p. 14) proposes adding KI-RO to OLIV to obtain a fixed 4:1 relation to *308. DA-TU alone would require 15 + J + E = 4(4 + E), hence J = 1 + 3E, impossible for a proper J and positive E. This test avoids the uncertain X readings.

## Sources and reproduction

- Godart and Olivier, [GORILA I](https://lineara.xyz/papers/GORILA-Vol1.pdf#page=246), pp. 210–213, and p. 171 for HT 104. [GORILA V](https://lineara.xyz/papers/GORILA-Vol5.pdf#page=127), pp. 74, 316 and 324. The latter two index A and X, relevant to the unsettled a.5 reading.
- Barbara Montecchi, [Contare a Haghia Triada](http://eprints.bice.rm.cnr.it/23866/1/IG107_9788880803492_testo.pdf#page=157), 2019, pp. 68, 146–148, 202. The autopsy report and photograph supply the comparison. No new physical inspection was made.
- Alexander Uchitel, [Ships and shipment in Minoan Linear A](https://gredos.usal.es/bitstream/handle/10366/133945/Ships_and_shipment_in_Minoan_Linear_A.pdf?isAllowed=y&sequence=1#page=6), Minos 39 (2016), p. 14, table 8. Only the DA-TU row is used to test his ratio.

Run `python -I -B rounding.py` and compare its JSON with [results.json](results.json). The script checks arithmetic on transcribed inputs. The tests were developed with the target visible.
