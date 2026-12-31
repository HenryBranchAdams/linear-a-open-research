# Unit sequences on five Linear B tablets

31 December 2026. The preparer has inspected the readings. The scorer requested a named damaged case and knows which kinds of comparisons were sought. The procedure tests recovery under information loss. The sample was deliberately selected for contrasts after screening texts, so do not estimate a corpus prevalence, claim independent discovery or count each entry as a separate object.

## Why these objects

Take the preselected KN V 60 [+] 151 and four different objects. Match one by local administrative setting and short unmarked run, a second by a long run and a closing comparison, a third by two possible count categories on one object, a fourth by a long series with an explicit count sign. The local comparison is limited to the general setting. A common writer, usage, archive date or joined text is not required. The screening register list, original identities, positions, reading alternatives and sources follow the prediction. No C062 Pylos assessment or control objects or Knossos flock sample enter this task.

Keep each DĀMOS object intact with all associated lines, subdivisions, edges, faces, erasures, blanks and damage, using the human-facing DĀMOS order. Mark unlabelled lines in their encountered order. Do not set gaps to zero. Keep uncertainty and supply in distinct flags. Use a fresh set of opacity codes with no crosswalk to any other benchmark. Withhold archive, scribe, site, field character offsets and original identifiers. Opaque ordering has no historical significance.

## Tasks

1. Does each written one count a person, a non-person quantity, or something unknown? Identify portions with different roles on the same object. Do not infer what is counted from the identity of the preceding label.
2. Are labels persons, collectives, places, recipients of another kind or descriptions? Distinguish a count from a label or beneficiary. Keep uncertain individual identities open.
3. Which sign, if recovered, would discriminate? Predict the role of repeated indicators and whether any individual quantity belongs to a summary. Identify the nearest rival for each interpretation and specify a failure condition.
4. Transfer only a distinction that survives its closest negative control. Score lost and restored readings separately. Distinguish a lexical identification, documentary context, a tentative interpretation and no ground truth. Receiving a designation or a numeral alone does not settle custody.

## Format and release

Each blind file contains schema 1, attribution, stage and five documents. Each document has `id` and `lines`. Each line has a unique `line` and ordered `tokens`. A token has type `t`, value `v`, `flags`. Read each quantity by its document ID, line and **zero-based sequential index among all number tokens on that line**, including erased numbers. This index remains invariant as other tokens are hidden. Each positive identified numeral remains numeric. Tokens for gaps, divisions, traces, erased zones and vacant areas remain visible. A marker of uncertainty follows the affected token status as encoded in DĀMOS.

- `stripped` removes every item and unit sign, preserving ordinary word groups.
- `untyped` includes all transcribed groups with one neutral type. Equality within one file remains visible. This ablation is meaningful only to a procedure that reads this file in isolation.
- `typed` retains opaque word, item and unit classes as transcribed in this edition. The latter two indicate classes of notation. Their semantic identities stay withheld.

Commit the releases by SHA-256 before prediction. Record a fixed procedure or predictions on the stripped file before using additional markers. Freeze predictions before the answer key. The scorer must track any recognition and cross-stage comparisons explicitly. The preparer separately grades quantity referents and label roles. A physically present classifier can be more secure than a proposed reading of the transaction.

[Source and terms](../benchmark/PROTOCOL.md). DĀMOS, F. Aurora, University of Oslo, selected and transformed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Pinned corpus SHA-256 `eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2`.
