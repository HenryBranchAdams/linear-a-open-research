# Surface commitments before reading the physical key

31 December 2026 UTC, after the [plan](PLAN.md) at `aa5a3e1`. I have opened the sign sequences and support labels, including AP Za 2, without inspecting the C049 material outcomes or new source images. The [mask](mask.json) preserves all occurrences across 1,612 admitted records and 109 exclusions. [Selection](selection.py) generates [158 physical candidates](forecast.tsv), of which thirteen have the pair in an intact indexed group, three have it only in a marked group, 55 have a different intact group of two or more signs, and 87 have neither. Both single signs in the ordered pair must be separate code points. An intact group is a token composed entirely of signs, before consulting the apparatus. This is an index criterion and does not certify ancient integrity.

## Calls

Take coordinates from the first qualifying group in each text. Test the appropriate window against the whole object's inscription and against the particular field where the signs occur. The columns surface and form are the locked calls. Use the C049 frame on its own scope first and label an additional physical reading separately. If a plate changes the identity, number of faces or admissibility of a group, retain the original and adjusted verdicts.

|Group containing I–*301|Admitted objects|Primary surface|Primary form|
|---|---|---|---|
|A-TA-I-*301-WA-JA|IO Za 2, 3, 7, KO Za 1, PK Za 12, SY Za 2 and 4, TL Za 1|Lateral|Table|
|JA-TA-I-*301-U-JA|AP Za 1|Lateral|Table|
|A-TA-I-*301-WA-E|PK Za 11|Lateral|Table|
|TA-NA-I-*301-U-TI-NU|IO Za 6|Lateral|Table|
|TA-NA-I-*301-TI|PS Za 2|Lateral|Table|
|A-TA-I-*301-DE-KA|ZA Zb 3|Lateral transfer|Table transfer|

The clay extension is deliberately outside the stone comparison. The jar, stone cup and KO base already contradict the invariant table rule. Use it to quantify failure. The surface test for clearly vertical walls is separate from an unresolved slope at a mouth, lip or shoulder. Three marked Syme groups (1, 3 and 8) receive no primary claim. A secondary comparison allows the same lateral/table prediction if both signs prove usable in the source. Score a control with at least one intact sign group but no intact or marked I–*301 as upper, other form. Do not count the absence of I–*301 on a broken object as evidence that it was never present.

**AP Za 2.** The indexed text begins ]NA-SI, I-PI-NA-MA[ and gives 23 apparent signs in interrupted groups. There is no intact group for the primary test. Retain that abstention. The visible terminal NA-SI followed by I-PI-NA-MA is compatible with the later part of the KO formula. Test a conditional secondary prediction of a lateral continuous field for this surviving sequence and a second lateral field or register for ]PI-MI-NA-TE. A top placement or an uninterrupted single register without the second field would falsify the corresponding call. An alternate rule extrapolating the absent pair as a genuine absence would predict upper. Check whether AP Za 1 and 2 are physically separate before counting any contrast. No missing opening or join is predicted in the primary comparison.

## Risks

The index gives exactly two preceding signs **within the group** for all thirteen intact occurrences. Eleven are the first written group. PS Za 2 and ZA Zb 3 have preceding text. Both are first on a new indexed line. IO Za 3 has an initial separator. Do not infer that editorial newlines are physical starts. Check the stronger layout prediction that in each of these forms, I–*301 occupies positions 3–4 of an independently bounded field, row or side of a vessel. A line chosen using expected formula order cannot independently verify its opening. An ordinary divider between words does not alone start a new field. Test any surviving continuous inscription where an earlier group precedes the target in that field as a negative. Record whether either sign itself crosses an edge. The strongest fixed-phrase rival licenses the exact common opening only. A fixed-position rival selects any pair in positions 3–4 and has no I–*301-specific meaning. Observations only of group-internal position are not independent physical results.

Length and surface can covary. Mark as lateral if the inscription reaches 18 signs (three six-sign groups), or in a separate model if it has any indexed newline. Also compare the exact common opening alone, all I, all *301, TI–*301, RA-TE, U-NA-(RU-)KA and all other internal sign pairs meeting the same flank thresholds. Present every winning tie. For simple learned controls, withhold each whole site and estimate a binary majority from the retained objects by class of support, by physical form, by number of breaks, by nearest length, or overall. If no class is available or frequencies tie, abstain and state the denominator. For nearest length take every training object at the minimum absolute difference in visible sign count. Also hold out the whole matched sign-group family wherever feasible. The only post-selection tests here concern a known corpus. These rules can be carried to genuinely new material only by recording predictions before access to its outcomes.

Run `python3 -B research/iterations/066/surfaces/selection.py`. SHA-256 of the forecast is `0c203d920574415a6601b55563d78058ee48c9f7b08263573bfc16e29283dc68`. The mask is `e51ef63c7bf091e8bd95e3c89099a7c131982ffa174ac0b3523cfa27ab632b6f`. Provenance follows the [C049 reader](../../049/reader/README.md).
