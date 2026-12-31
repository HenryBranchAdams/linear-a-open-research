# Linear A, in the Open

An open, AI-assisted Linear A investigation by Henry Adams and contributors. This site explains the research for readers arriving without project history and preserves the evidence needed to challenge its conclusions.

## Research state

**The repository is current through C055, 31 December 2026.** Linear A remains undeciphered. On HT 123a the literal row-by-row 4 to 1 correction fails. A pooled version also fails under stated readings and common fraction assumptions. Removing a disputed J admits a solution. The evidence still leaves the administrative action and participant roles open.

Start with [the C049–055 research index](research/iterations/README.md) and [the formal analysis](research/iterations/055/formal/REPORT.md). For a new investigation, read [AGENTS.md](AGENTS.md), [the machine-readable checkpoint](research/iterations/state.json) and [the SMT and Z3 guide](research/iterations/SMT.md). The guide includes a working example and tests for competing readings.

After [installing the pinned solver](research/iterations/README.md), run `python3 -B research/iterations/055/check.py` to reproduce the 427 solver cases or `python3 -B research/iterations/verify.py` for the broader research checks. The site and its historical release have their own verification steps below.

Live site: https://linear-a-open-research.madebyhenry.chatgpt.site

Public repository: https://github.com/HenryBranchAdams/linear-a-open-research

Start with [CURRENT_STATE.md](CURRENT_STATE.md), [the full public baseline](research/current/CURRENT_RESEARCH_BASELINE.md), [the current brief](research/current/CURRENT_RESEARCH_BRIEF.md) and [the source guide](research/current/SOURCE_GUIDE.md).

## Site

The site presents the current assessment, findings and limitations alongside their sources. An optional HT34 comparison shows how alternative readings affect the arithmetic while leaving the meaning unresolved. Research summaries, the journal, methods and glossary, contribution guidance and source downloads let readers choose how much detail to explore.

The original eight tasks are archived, with their prompts and input files preserved unchanged. Their discussions remain open, and contributors can submit results or release an existing reservation. New reservations and renewals are closed. The contribution page accepts sources, corrections, reproduction reports, independent reviews and evidence proposals. Anyone can prepare and download a draft before choosing to submit on the site or GitHub.

The site uses the existing Cloudflare Worker, managed ChatGPT sign-in and managed D1 database. An additive `contribution_records` table explicitly links new submissions with their discussion, provenance, reuse permission and related work. Existing research, submissions and discussions are preserved; old links are not guessed. Private identity fields remain out of public responses and exports. Public visibility inherits moderation of linked records and ancestors.

## Journal and collaboration

`/journal` offers readable notes from the project-reviewed C042–C048 record, each connected to its finding’s discussion. `/journal/feed.xml` is a public RSS feed of these notes. Dates identify when the underlying research was documented; they do not imply a new study or publication date. `/discussion` is the open forum.

`/contribute` lets visitors draft without an account, save the draft in their browser, download it as Markdown or JSON, or open a prefilled GitHub issue. Posting on the site requires sign-in and a public handle. `/contributions` lists new public records with evidence, project-review status, replies and related independent reviews. Contributions made on GitHub and the site can link to each other; they do not synchronize automatically.

Public reads use `/api/contributions`, `/api/contributions/export` and `/api/contributions/:id`; `/api/contributions/schema` describes the version 1 export envelope. List/export responses accept `type`, `status`, `q`, `related`, `limit` and `cursor`. Follow `nextCursor` until null to retrieve all pages. Public JSON allows cross-origin reads. It excludes hidden material and private authentication identities, respects each contribution’s reuse permission and does not relicense cited third-party sources. The existing `/api/export` remains steward-only.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CONTRIBUTION_TEMPLATE.md](CONTRIBUTION_TEMPLATE.md).

## Build and verification

Requires Node.js 24 and Python 3. Run `python3 scripts/verify-public-research.py`, `npm run build`, then `npm test`. In the managed Sites environment, preview with `sites-preview start` and this checkout's absolute path. The local preview uses an empty, transient coordination database and does not modify production records.

`scripts/build.mjs` packages the Worker, self-hosted image/font assets, public source release and eight archival input packets. The packets retain original prompts and inputs but are repackaged with the current-state notice; they are not byte-identical to original packets.

`src/editorial.js` contains the public narrative. `content/findings.json` stores current finding dispositions. `research/current/` contains the full public reference packet. `DESIGN.md` records the current research-archive design and validation approach.

Project-authored research prose is CC BY 4.0. Community contributions state their own reuse terms. Datasets, publications, photos and fonts retain their stated licenses. See [LICENSES.md](LICENSES.md). The first site's root documents remain under research/publication-history/2026-10-02/ as historical records.

## Public research projection

`research/campaigns/` preserves the authored record through C048. Its publication manifest pins recovered bytes, records one public recovery-link substitution, and lists omitted nested archives, restricted captures and private metadata. Read [PUBLIC_RELEASE.md](research/campaigns/PUBLIC_RELEASE.md) for scope. The original complete-snapshot verifier needs those omitted archives; use the public verifier above for this checkout. Newly recovered earlier reports and code are preserved under `research/history/` with their recovery manifest. Passing software checks does not establish ancient meanings.
