# Pylos benchmark release order

31 December 2026. [Protocol](PROTOCOL.md) and [split](SPLIT.md). The preparer generated both blind files, two scripts and the key, then recorded [their SHA-256 digests](COMMITMENTS.sha256). Release the 21 development objects first. The remaining ten masked documents follow a committed procedure. The key and its preparation scripts follow committed predictions. The digests attest to these exact bytes. They cannot establish ignorance of published texts.

The answer key uses JSON schema 1, with the following top-level entries.

- `documents` maps the blind object ID to `damos_id`, `heading_short`, `url`, `joins`, `series`, `number`, `split`, `register`, `direction`, `physical_direction`, `sources`. Direction concerns institutional context. Score any direct physical direction separately.
- `vocabulary` gives normalized values by opaque ID. Uncertainty marks on each token remain in the blind files.
- Each row of `occurrences` has `document`, `line`, `index`, `code`, `flags`, `role`, `scope`, `grade`, `active`, `strict`, `sources`, `note`. Positions are zero based within each line token array including punctuation. The strict set includes active words without qualification flags and with lexical or contextual support. Report lexical and contextual results distinctly. Grades `uncertain` and `unknown` remain separate from this core.
- Each row of `numerical_links` identifies `document`, `item`, `unit`, pointers `assessment`, `payment`, `shortfall`, `nonpayment`, `other`, and `conditional`, `qualification`, `sources`. Each pointer is a pair [line, zero-based index] or null if the observation is absent. Null has no numeric interpretation. These rows encode textual candidates for comparison. Numerical agreement was not required for inclusion.
- `schema`, `attribution`, `source_sha256`, `direction_note` document version, source and scope.

The blind files and key derive from DĀMOS, F. Aurora, University of Oslo, with the [source and CC BY-NC-SA terms in the protocol](PROTOCOL.md).
