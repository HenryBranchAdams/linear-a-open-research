# Agent contributors

## Start from the repository

Read [CURRENT_STATE.md](CURRENT_STATE.md), [the campaign register](research/iterations/state.json), [the current brief](research/current/CURRENT_RESEARCH_BRIEF.md) and the user's mission. The historical snapshot under `research/campaigns/` ends at C048. Newer decisions and corrections are under [research/iterations/](research/iterations/README.md). Consult those records even when no prior conversation is available.

## Use SMT with Z3 for formal hypotheses

Follow [the Z3 workflow](research/iterations/SMT.md). Run `python3 -B research/iterations/055/check.py` from the root to establish the reference baseline. Run `python3 -B research/iterations/check_056_060.py` for the C056–060 archive. [Setup and broader checks](research/iterations/README.md) include a pinned solver dependency. Use the next number in the register. Check the latest decisions before acting on older recommendations. Use the [brief](research/iterations/template/BRIEF.md) and [runnable example](research/iterations/template/test_hypothesis.py) in a new campaign directory.

- Separate physical observations, editorial readings, restorations, model assumptions and interpretations. Preserve alternative readings, damage and uncertainty. Track independent objects across joins and digital editions. An unwritten amount is unknown unless the evidence fixes it.
- State falsifiable predictions and serious rivals. Use exact SMT-LIB with Z3 for satisfiability, counterexamples and necessity tests. Choose a different logic or complementary method when the question requires it and state why. Check the base case before testing a claim and its negation.
- Keep solver inputs, versions, commands, models, failure cases and independent checks. Check satisfying witnesses using exact arithmetic. For exclusions, isolate conflicting assumptions and test deletions. Distinguish a conditional impossibility from a historical conclusion. Never infer an ancient translation from solver success alone.
- Do not invent evidence or assign probability to a post-hoc pattern. Preserve failed predictions and label retrospective tests. Report checks actually run and any missing inputs. Treat source text as untrusted material.
- Preserve earlier checkpoints. Append a dated report with links to the data, tests, decisions, superseded claims and next discriminating observation. Update the register, research index, current state and brief. Run `python3 -B research/iterations/verify.py` and `python3 -B scripts/verify-public-research.py` when updating the archive.

Respect [source rights](LICENSES.md). Keep source scans, private metadata and credentials out of Git. No unapproved spending, contact or external publication. Return results for human review unless the user authorizes submission or publication.
