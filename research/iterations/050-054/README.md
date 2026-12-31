# Campaigns 051–054

Read REPORT.md first. This supplement includes the 050 predecessor. See [C055](../055/README.md) for the subsequent investigation.

## Data

Run `python3 -B ../build_reader.py` in this directory to generate annotated.jsonl with the original C049 tokens and compact metadata. phrases.json is the corresponding 049 analysis export. These are research indexes. Their numeric aliases include earlier hypotheses and several known errors. Use the glyphs and qualified readings in the reports. Do not use the old digital 335 instead of the published 355 without labeling it. Reported group counts are possible denominators. No complete reconstruction of the persons or goods is assumed.

## Running the tests

Python 3.11 or later, standard library only. Run on an extracted copy from this directory. Scripts overwrite generated tables.

```sh
python -B verify.py
python -B endings.py
python -B roles.py
python -B baskets.py
python -B ht16.py
python -B joint.py
python -B bridge.py
python -B masked.py
python -B coupled.py
python -B compare_all.py
python -B audit_models.py
python -B classes.py
python -B selective.py
python -B transfer.py
```

verify.py reruns the independent team outputs and checks the primary counts from the supplied joint tables. coupled.py is the most expensive step. compare_all.py checks each saved witness after substituting its amounts. The two subdirectories have their own reports. The independent HT 16 analysis is in literature.md. No external downloads required.

- 051 uses totals/REPORT.md, totals/scope.py and totals/sensitivity.py. endings.py runs a different terminal filter. roles.py is an exploratory punctuation comparison. Among intact multi-sign KI-RO tokens with classifiable successors, five followed by dividers lead to labels, six without dividers lead to amounts. Other words show a strong general punctuation effect. Do not treat the pattern as lexical proof.
- 052 uses baskets.py for the repeated triple and fixed-position controls. ht16.py uses ht16_inputs.json. The proposal about J and E is conditioned on arithmetic or accepted values as specified.
- 053 uses joint.py for Khania rates. In joint.json n is the restored candidate, p, q and r count high shares for ten, four and n. Excess is the KH 13 surviving sum less 3. The loose equivalence between positive share sizes and the signs K and L₂ is an assumption. bridge.py imports the independent HT search. masked.py tests the five numerical choices and digit controls without fitting the final Khania count. See challenge/REPORT.md for incompatible rate assumptions and independent proofs.
- 054 uses coupled.py. Keys are the HT 100 count, HT 27a count, and four times HT 89 Y. Each table row contains one example per matched B,D pair. X and Y vectors store low and high rates and then high counts in order HT 89, HT 100, HT 27a, HT 94a first eleven. The 11 DD, DD row is used here. The second eleven remains disputed. compare_all.py and audit_models.py filter these pairs. The latter checks only the subset of fraction compounds involving its defined signs, with L standing for L₂. Its one_L column is a hypothetical extra L₂ on KH 13. The output counts compositions, not probabilities. extension.py is a secondary query at B = 2/9.
- classes.py and selective.py allow zero through a chosen cap per class, enforcing two shared labels. The W fits use six exactly and are diagnostic only. transfer.py tests HT 94a and includes an exploratory assumption of one invented residual group on HT 27a. It does not restore that group. No claim of historical reconstruction depends on that branch.

## Next discriminating test

Keep B symbolic until a complete numerical relation with independent scope is found. Check KH 13 physical boundaries and distinguish the word DA-I from a surviving suffix. Use a fresh DA-I candidate with a preserved fractional sum above a half to compare exact, nearest and pooled whole-part readings. Avoid tuning rates against the same objects as if independently validated.
