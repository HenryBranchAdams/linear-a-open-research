# Testing Linear A hypotheses with SMT and Z3

Use this workflow for hypotheses about quantities, groupings, scope, ordering and sign correspondences. Read [the research state](state.json) and [the current brief](../current/CURRENT_RESEARCH_BRIEF.md) before selecting an object. The primary test is satisfiability modulo theories (SMT) using Z3. Python generates portable SMT-LIB 2 files. The [method comparison](055/formal/REPORT.md) explains the choice of exact linear real arithmetic, the strengths of discrete search and proof assistants, and where statistical assumptions enter.

## Start a reproducible run

Install the [reference environment](README.md) and run the following from the repository root. The starter creates a new directory for its outputs.

```sh
python3 -B research/iterations/055/check.py
python3 -B research/iterations/check_056_060.py
work=$(mktemp -d)
python3 -B research/iterations/template/test_hypothesis.py "$work/example"
cat "$work/example/results.json"
```

[The starter](template/test_hypothesis.py) is a worked example with a known outcome. On the fourth row of HT 123a, the proposed exact equality is `15 + J + E = 4(4 + E)`. The right side exceeds the left by `1 + 3E − J`. For positive E and J below one, that difference is positive. The exact hypothesis fails even though the assumed fraction domain is consistent. A hypothetical difference below one is possible. No evidence for an ancient tolerance follows. This example illustrates what a solver result can and cannot decide.

| Run | Expected | Check |
|---|---|---|
| baseline | sat | The starting assumptions have a model. |
| literal | unsat | The proposed equality contradicts those assumptions. |
| relaxed | sat | The altered rule admits a witness. |
| necessity | unsat | Negating the positive discrepancy is impossible within the model. |

## Define what would change the decision

1. Identify the physical object, surface and line. Give the edition, page or figure, source URL and any relevant measurements. Track joins, mirrors and aliases. Separate observed strokes, editorial readings, supplied material and interpretive assumptions.
2. Write a falsifiable claim and at least one substantive rival. Give each the same evidence and explicitly list any differing premises. Record predictions, exclusion criteria, selection history, the held-out unit and the stopping rule before seeing a fresh outcome. Call previously inspected cases retrospective.
3. Choose the smallest adequate logic. The [C055 engine](055/formal/engine.py) implements QF_LRA. Use exact ratios such as `(/ 1 2)`, positive or open bounds where warranted and finite disjunctions for readings. Model unknowns explicitly. Absence of a written quantity does not justify zero. Constrain a label to the actual finite alternatives before reasoning about sign identities. Numerical distances between Unicode values have no linguistic meaning.
4. Name each independent premise. Use a separate baseline satisfiability query, then test the claim, its negation and rivals under matching scope. Split branches when combining them would hide which reading drives an outcome. For products of unknowns, non-linear laws or discrete accounting, choose an appropriate theory or exact enumeration and document the change. Never silently discretize a continuous variable.
5. Check a returned model against the original equations using exact arithmetic. For a proposed unique correspondence, block the entire projected assignment and query again. For an exclusion, minimize the conflicting assertion groups by deletion, save a witness after each removal and check the key step independently by algebra or finite search. A deletion witness refers to the reduced conflict. Other constraints in the full model may still preclude that witness.
6. Stress the result across damage, plausible readings, alternative section boundaries, scale conventions and error tolerances. Keep controls and failed predictions with the positive results. Identify the next observation that would separate the survivors. A new edition of a known object is evidence about the reading of that object.

## Interpret the answer

| Solver answer | Defensible conclusion |
|---|---|
| `sat` | At least one assignment fits. Report a witness and whether alternatives survive. |
| `unsat` | This set of premises is incompatible. Identify the conflict. The solver alone cannot identify the mistaken historical premise. |
| `unknown`, timeout or execution error | Unresolved. Record the failure, versions, settings and query. The reference wrapper stops on unrecognized status. |

A necessity claim requires a satisfiable base and an unsatisfiable negation. A direction of transfer, a sound value or a translation requires independent evidence. Do not turn model counts into probabilities. A second run of the same engine checks reproducibility. It does not independently certify an impossibility proof.

## Reference cases

- Compare [the pooled EJ model](055/formal/queries/aggregate.smt2), [the E-only rival](055/formal/queries/aggregate_no_J.smt2) and [the bound test](055/formal/queries/aggregate_bound.smt2). The [reading review](055/formal/sources/HT123.md) and [derivation](055/formal/REPORT.md) explain why changing a single contested sign matters.
- Follow one ID from [the 384-row comparison](055/formal/matrix.csv) into [the queries](055/formal/queries/) and [the model and conflict register](055/formal/results.json). There are 425 core files plus [a jar fit](055/formal/queries/jar_fit.smt2) and [a blocked rival](055/formal/queries/jar_rival.smt2). The 774 core solver calls include internal checks. These are different counts.
- For sign work, compare [the sign study](055/formal/SIGNS.md) with [the independent enumeration](055/names/model/check.py). Check what disappears when a damaged reading or a selected comparison is removed.

## When unknown rates multiply unknown quantities

See [C057](057/REPORT.md) for a linear relaxation. Prove that every original solution maps into the projected constraints. An impossible projection then excludes the original. For a surviving projection, construct and verify a solution in the original variables before claiming feasibility. The [quota comparison](056/evidence/QUOTAS.md) illustrates a reversible change of variables using the signs of the coefficients.

For a sign comparison, separate the [incidence constraints](058/REPORT.md) from a [position-order preference](060/REPORT.md). If a rule is inferred from variable usage, release it in a control. Report the full candidate set as well as any conditional preference.

## Leave the next campaign usable

Create a sibling directory such as `research/iterations/061/` only when starting that investigation. Copy [the brief template](template/BRIEF.md) and [starter script](template/test_hypothesis.py) into it. Replace the worked example and predicted statuses. Keep the source record, code, every decision-bearing query, solver versions, witnesses, conflicts, independent checks, exact rerun commands and report together. Store any licensed derivatives with attribution. Leave restricted source material outside Git.

Keep earlier checkpoints intact. Record corrections and superseded claims explicitly. Give the new campaign its own manifest and regression checks. Update [state.json](state.json), [the index](README.md), [CURRENT_STATE.md](../../CURRENT_STATE.md) and the current brief with the decision, its conditions and next test. Run the existing suites and the new check from a clean checkout. A later agent should be able to challenge the conclusion from these files alone.
