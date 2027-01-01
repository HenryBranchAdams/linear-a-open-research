# Is the KH 27 correction a conversion?

1 January 2027 UTC. [Selected design](VALUE_PLAN.md) fda6668.
[Re-examination](ERASURES.md). This is a retrospective challenge
to a specific economic history. **Reading this as simple relabelling
of an unchanged quantity requires unusually different units, or
abandoning another premise.** A scribe correcting the item and
amount or writing a new entry over an obsolete one need not make
the two quantities equal.

The [drawing and apparatus](https://lineara.xyz/papers/GORILA-Vol3.pdf#page=83)
of KH 27.2 favour three surviving units and allow further loss.
The table gives a qualified four. A574 replaces possible \*303
and J, both doubtful. The following experiment grants the full
proposal that J was the earlier amount, that the visible strokes
belong with A574 and that both accounts use a common measure.
Neither the relative age of the unit strokes nor the occurrence
of J as the whole earlier amount is proved. A rival reading,
[van Soesbergen p. 48 reporting Raison and Pope](https://www.bruna.nl/images/active/InkijkPDF/cb/9789402158052.pdf#page=48),
leaves the earlier mark after \*303 unspecified.

### A testable conditional exclusion

Use one unit of plain GRA as reference. Let a be the quantity
assigned to one A574 and p the quantity of one plain \*303 in
these units. The variables express a proposed common measure,
without assuming that different commodities are interchangeable.

* **K27_THREE** gives a lower bound N ≥ 3 for the later quantity.
  **K27_FOUR** strengthens it to N ≥ 4 on the tabular reading.
  Neither closes the right break. A continuous N is a relaxation.
* **OLD_FRACTION** assumes exactly a positive fraction j < 1 after
  the plain item. **J_HALF** instead specifies ½. This value is a
  conditional [C059 premise](../../../059/REPORT.md).
* **HT102** imports the [C049 GRA+PA bound](../../../049/pairs/NOTES.md).
  Assume the target is at least 1059, other contributions at most
  976 + 28 and two 33 entries under A574 have less than one further
  unit. Then 67a > 1059 − 1004 = 55. This requires both the earlier
  reading assumptions and *the same* marked grain scale at Khania.
  The test imports only a necessary inequality, not the complete
  HT 102 account.
* **SAME_VALUE** requires Na = jp. **DIFFERENT_VALUE** denies
  equality. **SHARED** sets p = 1, and **CAP_TWO** alternatively
  allows p up to 2. Neither claim follows from the sign shapes.

Even three units imply Na > 165/67. A proper fraction of a unit
no bigger than two cannot equal that, whatever the value of J.
At J = ½ equality requires **p > 330/67**. The tabular minimum
four requires **p > 440/67**. With only the imported inequality
both open bounds can be approached, using a = 55/67 + ε, p = 2Na
and ε positive. Examples include 331/67 and 441/67 respectively.
No inference of an actual ratio near either bound is justified.

### Paired histories and counterexamples

For example let p = a = 1 and N = 3. In one account the clerk
recorded half a unit of the plain item by mistake, removed it
and wrote three of marked grain for the same party. In another
the clerk cancelled an old registration of half a unit, then
reused the space for a separate registration of three of marked
grain. Both allow either incoming or outgoing movement. Neither
requires a new visible mark, a shared party label or identical
economic value. Distinguishing these histories would require
a parallel register, evidence of line boundaries before erasure
or a demonstrable connection of the old and new entries.

Equality itself survives if the HT scale fails. At p = 1 and
j = ½, three at one sixth or four at one eighth balance exactly.
These are hypothetical fractions, not readings of PA. Taking
the candidate [A = 1/20](../../../055/formal/sources/HT123.md)
literally with p = 1 would instead require ten. This is a witness
in the relaxed numerical domain only. A written ten is not
demonstrated by the three visible units. At p = a = 1 and N = 3,
dropping the fraction-only reading instead permits an earlier
total of three, without establishing such a reading on the clay.

### Recheck

Run `python3 -B research/iterations/064/challenge/revision/value.py`.
The [script](value.py) uses b = jp and z = Na. Domain positivity
gives an exact inverse j = b/p and N = z/a in the real relaxation.
Every case tests base, equality and inequality against the same
premises. [The record](value.json) includes 48 checks, nine
deletion-minimal conflicts and all 45 deletion assignments. An
assignment after deleting a domain condition need only satisfy
the remaining conditions. The [shared-unit conflict](import-SAME_VALUE.smt2)
is lost by [relaxing the earlier amount](no_fraction-SAME_VALUE.smt2)
or [changing units](above3-SAME_VALUE.smt2). The exclusion
concerns this conjunction of assumptions. Neither calculation
supplies the missing quantity on KH 22.
