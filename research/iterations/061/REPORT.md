# C061 · Four registrations and a disputed closing

31 December 2026 UTC · [Design](BRIEF.md) · [Prior calls](SCOPE.md) · [Sources](evidence/README.md) · [Review](REVIEW.md) · [Resume](RESUME.md)

**Read the final KI-RO on HT 123a as the third field of the closing block, provisionally. Whether it adds exactly the four registrations is still open.** The layout predicts the label before unmasking. The same cue sequence without written antecedents on HT 123b is a warning against an unconditional arithmetic rule. The stronger result is a new prediction for what could be written **on line 4**, independent of the final six.

## What the holder was doing

The holder was compiling or checking figures under four labels. Each has a quantity against the olive sign, a second sign *308, and KI-RO. The closing area repeats the order. KU-RO marks the first two sums. The exact status, direction and word meanings remain questions. OLIV is the conventional product identification. The labels could denote persons, places or administrative headings.

| Locus | Written groups with critical alternatives | Literal functional reading |
|---|---|---|
| a.1–2 | KI-TA-I · OLIV 31 *308 8 E KI-RO 1 X | KI-TA-I, enter 31, 8 E and a KI-RO entry of 1 X |
| a.3–4 | PU-*131a OLIV 31 J? *308 8 E? J? KI-RO [X? / 1? A? / 2? X? …] | PU-*131a, same three fields. Last amount uncertain |
| a.4–5 | SA-RU OLIV 16 *308 4 A?[ or X?[ KI-RO JE | SA-RU, 16, four plus a broken tail, KI-RO JE |
| a.6–7 | DA-TU OLIV 15 *308 4 E KI-RO JE | DA-TU, 15, 4 E and KI-RO JE |
| a.7–9 | KU-RO OLIV 93 J · *308 ·? KU-RO [2]5 H · KI-RO 6[ | Total olives 93 J, *308 total [2]5 H, closing KI-RO 6 followed by loss |

The dots between entire closing fields in this display separate entries editorially. The point following *308 is disputed. The [line ledger](physical/layout.tsv) and [measurements](physical/REVIEW.md) keep observed marks distinct. The [wrap study](physical/WRAP.md) found no clear case of H continuing by itself after earlier units among fifteen H loci on ten HT tablets. It cannot exclude that practice, or supply H after the reverse five.

## What changed

1. [Boundary and arithmetic tests](BOUNDARIES.md). Of 16 indexed KI-RO and 37 KU-RO occurrences including damaged material, six KI-RO are on this one joined tablet. The strict field rule forecasts one label and abstains on six comparisons. HT 116 supports a weaker uncued continuation. HT 88 and 117a predict six and ten, excluding adjacent groups. HT 94b gives a compatible damaged five. The all-one reading fails on HT 30 and 37. All are retrospective. No independent complete parallel for three such fields was found.
2. [Exact scope](membership/projections.json). If q ≤ 2 whole units precede a proper second remainder, C is proper and the four rows alone must yield at least six, exactly one of the signed assignments survives. Use q = 2 and add every row. Allow q = 3 and either of the last two rows may be omitted. With a common goods scope, the goods sums forbid either omission. No room has been inferred from the desired result.
3. [Fixed-rate prediction](RATES.md). Assume the four *308 entries sum to [2]5 H, J = ½, JE additive, one whole unit and a proper or zero tail on a.2, and a single positive pair of rates with one correction sign throughout. **The second KI-RO amount must lie strictly between one and two** if V = E + J. Let V range anywhere from E to E + J. The same count follows if any two of the three unknown remainders coincide. Neither a.9 nor HT 93a is used. With full E + J even the greatest possible four-row sum is strictly below 5.356. [C057](../057/REPORT.md) is still useful under different assumptions. With V = E and unrelated tails, both low and high counts reopen.
4. [Rivals](REVIEW.md). A uniform adjustment would therefore conflict with the direct-six case on those readings. A separate account, older balance, distinct sign values, rounding and a change of stage have different costs. The two [reverse compensation](challenge/OFFSET.md) branches predict opposite count ranges from the direct total under specific conditions. Test the actual whole count at a.4 first and the ending after six second. The facsimile permits a stacked stroke. No second unit or missing fraction has been established.
5. [Economic direction](REVIEW.md). Two complete, conserved account histories, one paying out and one taking in, reproduce all visible quantities. A matched custody event could distinguish them. [Seal and attachment checks](administration/SOURCES.md) weaken a previous PA-TA-NE link. No dated handover survives the search. A [storage constraint](administration/STORAGE.md) rejects simultaneous storage under a particular unit, without identifying direction.

**Decision.** Retain an ordered closing field, the tests of its possible arithmetic reach, and the functional readings in this report. Do not translate KI-RO as a lexical certainty. A secure low count would defeat an exhaustive six. A high count would put the fixed-rate account at risk even if the terminal amount had independent scope. The next test, [C062](../062/BRIEF.md), asks how reliably these methods recover people, locales, obligations and status in deciphered accounts.

Run `python3 -B research/iterations/061/check.py` at the root. It checks the manifest, extraction, signed assignments, boundary controls, calibration, displacement, custody, administrative comparisons and observation search. Exact real tests use both linear and nonlinear SMT-LIB. Solver cases reuse evidence. They are neither observations nor votes.
