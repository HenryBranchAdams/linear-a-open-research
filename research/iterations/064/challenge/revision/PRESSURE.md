# What would rescue equal value?

1 January 2027 UTC. [Sensitivity design](PRESSURE_PLAN.md), a
selected extension of [the revision test](VALUE.md). This analysis
perturbs imported assumptions. It supplies no lost entries.

In the relaxed [HT 102 comparison](../../../049/pairs/NOTES.md),
let C be the total written A574 count. Initially 66 ≤ C < 67.
Allow a reduction of the target from 1059, or an increase in
the upper bound on other contributions from 1004, totalling d
units. Allow C < 67 + h instead. Let m be the minimum number
after the revised KH 27 item, p the proposed size of a \*303 unit
in plain grain, and r the upper limit on the proposed earlier
fraction. Preserving quantity requires a ≤ pr/m, where a is
the proposed size of an A574 unit. If r = 1 the old fraction is
strictly smaller. If r = ½ take it to be exactly ½.

The marked contributions must then satisfy

    55 − d ≤ Ca < (67 + h)pr/m.

Equality at the right boundary is impossible. With shared base
units, a proper earlier fraction and at least three later units
one needs **more than 32⅔ additional plain units**, or **more
than 98 extra marked units** if the missing A574 allowance alone
changes. At a half-unit earlier fraction the plain bound becomes
43⅚. For a minimum of four it becomes 46⅝.

These are sharp infima for the stated real relaxation. For d
or h just above either boundary choose C halfway between
max(66, (55 − d)m/(pr)) and 67 + h. Take the earlier fraction
as ½ in that branch, otherwise halfway between (55 − d)m/(pC)
and one. Put N = m and a = pj/N. The two values agree and Ca
exceeds the required amount. With an increased plain allowance
the remaining contribution can be set to 1059 − Ca. Alternatively
keep the other contribution fixed at 1004 and check against
1059 − d. This argument relaxes possible written fractions and
other HT readings. It is not a proof of an inscriptional solution.

Run `python3 -B research/iterations/064/challenge/revision/pressure.py`.
[Witness table](pressure.tsv) checks 3 or 4 minimum surviving
units, p = 1 or 2, and both fraction conditions. At each boundary
it supplies original-variable witnesses a tenth, a thousandth and
a millionth above the excluded limit, using exact arithmetic.
