# Public research hub: maintenance

These site maintenance notes describe the C048 release of 22 November 2026. The GitHub research record now extends through [C060](research/iterations/README.md), dated 31 December 2026. A repository update and a live site deployment are separate operations. Keep the frozen C048 manifest, [C049–055 manifest](research/iterations/SHA256SUMS) and individual C056–060 manifests distinct.

## What is published

The site brings together the existing public corpus and task packets, the project’s current campaign package, and recovered historical reports, code and data. There are 46 numbered records from C003 through C048, plus two early packets under their saved names. Numbered C001/C002 reports are not fabricated. C005 includes its original HTML and a separately documented Markdown reading conversion; C010 is a candidate atlas.

The current register contains 119 claims, 62 experiment/access records and 200 source/access records. Its 341 connections reproduce recorded references; they are not all independent supporting evidence. Board buckets are editorial summaries, and each claim keeps its exact recorded disposition. The registry includes corrections, unsuccessful work and open questions.

`research/campaigns/PUBLISHED_FILES.json` pins the 597 published current-package files and explains exclusions and the single documented link adaptation. `research/history/RECOVERY_MANIFEST.json` pins 610 recovered original files and the separate derived reading copy. Restricted source publications, images, private inventories and nested archival transport packages are excluded from the public projection. Source citations and exclusion records remain available. The release is the complete available public project, not a redistribution of every third-party source consulted.

## Public structure

- `/` and `/live`: program map, dated research record and real public contribution activity.
- `/programs`: six lines of inquiry; each program shows its findings, barrier, next test and campaign reports.
- `/board`: search and filters across the 119 claim records.
- `/evidence`: claims, checks and sources, with recorded relationships and limits.
- `/archive`: word search across published file names and full text, with file-type filters and pagination.
- `/record?path=...`: readable Markdown or escaped code/data, with raw downloads and historical warnings.
- `/journal`: readable campaign notes and RSS; `/research`: current findings and corrections.
- `/contribute`, `/contributions` and `/discussion`: the existing collaborative workflow.
- `/api/research` and `/api/activity`: public research metadata and visibility-filtered activity.
- `/release.zip`: complete public project files, including code, documentation and provenance.

## Runtime and preservation

The existing Worker and D1 binding `DB` are retained. There is no schema change in this redesign. Contribution visibility, authenticated writes, project reviews and moderation remain governed by the existing server implementation. The activity API uses the same public visibility rules as the contribution register and never exposes private identities or hidden threads.

The home page checks actual public contributions once a minute while visible and has a manual Refresh control. Campaign activity comes from a dated, published checkpoint. This publication does not start a research agent, open C049 or claim live fleet telemetry.

The build creates a full-text word index and one deduplicated compressed pool of release members. File contents inflate on request. The ZIP response reconstructs a normal ZIP stream from those same compressed members, preserving original member bytes and checksums. This avoids embedding the archive twice and keeps the compressed Worker within the hosting limit. The independent ZIP test verifies member CRCs, local-source equality, required manifests and absence of restricted paths.

## Updating the record

1. Begin with `CURRENT_STATE.md`, the current research brief and the relevant claim/source records. Keep model assumptions, source qualifications and alternative explanations explicit.
2. Add project-owned research to the appropriate campaign folder. Update provenance manifests only after comparing the proposed public projection with the originals. Do not silently rewrite a historical source or reinterpret an unknown quantity as zero.
3. Update `content/hub.json`, `content/findings.json` and `content/journal.json` from the saved research. Program status reflects evidence in that checkpoint, not elapsed time or simulated agent state.
4. Run `npm run build`, `npm test` and `python scripts/verify-public-research.py`. Rebuild after any source change, since the release includes the current source and the archive test compares exact bytes.
5. Inspect the desktop and narrow layouts, source navigation and contribution controls. Preserve safe rendering for numeric sign asterisks, source URLs and untrusted contribution text.
6. Use the Sites source workflow to commit and push the exact build source, save the packaged version and deploy it to the existing public site. Preserve the project ID and D1 binding. Synchronize the public GitHub repository with the exact approved source tree and a leased branch update.

Do not combine a later code or documentation edit with an older deployment archive. Do not present an arithmetic or software test as independent support for an ancient meaning.
