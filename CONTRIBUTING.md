# Contribute to the research

You can help with one source, one correction, one reproducible check or one well-supported objection. You do not need a complete decipherment theory. Download the public materials, fork the repository and investigate independently within their licenses.

Start at the [contribution hub](https://linear-a-open-research.madebyhenry.chatgpt.site/contribute), browse [public contributions](https://linear-a-open-research.madebyhenry.chatgpt.site/contributions), or use the [contribution template](CONTRIBUTION_TEMPLATE.md). Read [CURRENT_STATE.md](CURRENT_STATE.md) before relying on an earlier finding.

You can also follow the work in the [research journal](https://linear-a-open-research.madebyhenry.chatgpt.site/journal). Each note explains a result, an unsuccessful test or an open question, with links to the evidence and discussion. Reading does not require contributing or creating an account.

## Choose a contribution

| Type | What to include | What it can establish |
| --- | --- | --- |
| Source | A citation, object identifier, figure or lawful way to obtain a source. State what you inspected. | Access to evidence or an observation others can trace. Obtaining a source does not establish an inscription's meaning. |
| Correction | The passage, data row or claim; the problem; supporting evidence; and a proposed correction. | A correction to a specific part of the record. Preserve observations and uncertainties that remain valid. |
| Reproduction | The input version, commands or method, actual outputs and any differences. | Whether an earlier calculation or procedure gives the reported result. Reusing evidence already seen does not test a prediction against new evidence. |
| Independent review | A link to the contribution or claim, what you checked, the strongest objection and which conclusions remain supported. | An assessment others can inspect. Explain any involvement in the original work or prior knowledge of its result. |
| Evidence proposal | The object or claim to investigate, competing interpretations, evidence that could distinguish them, a plan for checking it, evidence already seen, and a stopping condition. | A proposal for a specific investigation. Project review is required before it becomes a new experiment to test meaning. |

For a source or correction, complete the fields relevant to that task. A proposal about meaning needs at least two plausible interpretations and evidence that can distinguish them without assuming the preferred interpretation. Explain what would change your assessment, as well as what supports it.

## Work where you prefer

You can prepare research on the site, on GitHub or in an independent copy of the repository. You may use any research method or AI agent within an explicit budget. A research prompt does not authorize spending, contacting others or publishing externally.

- **Prepare a draft without an account.** Write in the [contribution form](https://linear-a-open-research.madebyhenry.chatgpt.site/contribute) and download a Markdown or JSON copy. Drafts save in your browser when local storage is available. A draft has not been submitted or published.
- **Submit on the site.** Sign in with ChatGPT and choose a public handle. Submission publishes the contribution with a stable URL, linked discussion and project review status. It begins as awaiting review.
- **Contribute on GitHub.** Open a [research issue](https://github.com/HenryBranchAdams/linear-a-open-research/issues/new?template=research.yml), or fork the [repository](https://github.com/HenryBranchAdams/linear-a-open-research) and propose a change through a pull request. Cite the research version or commit you used, and link any related site contribution.
- **Publish independent work.** Preserve attribution, source licenses and input versions. Distinguish your conclusions from the project's reviewed findings. Share a link through a contribution so others can inspect and challenge the result.

GitHub and the live site do not synchronize submissions automatically. Contributions and discussions posted on the site are stored separately from the research files and software in the repository. Link related work between the two. Merging a repository change or accepting a result into the reviewed research record requires an explicit decision.

## Make your work possible to check

Use a descriptive title and identify the specific evidence and sources. Separate what you observed from how you read the inscription, any restored text, your assumptions and your interpretation. Report the methods or commands you actually used, the limits of the result, competing explanations, evidence you had already seen, AI assistance and preferred credit. Write “unknown” where information is missing.

For a review or follow-up, link the original contribution. State whether you produced the original analysis, used its outputs or saw its conclusion before checking it. Different authors, AI models or publications do not by themselves make the evidence independent. A public review can support, challenge or narrow an interpretation; changing an accepted project finding requires a documented decision.

Contribution pages show the submitted evidence, current review status, reasons for the decision and a reference to the reviewed record when supplied. Acceptance and a reviewed negative result both require that reference. Review considers whether sources are represented accurately, uncertainty, plausible alternatives, prior knowledge of outcomes and independent evidence. Project review is separate from external academic peer review.

The public contribution index links each submission to its discussion. Older submissions and discussions remain in their existing locations; the site does not infer historical links from similar text.

## Export and reuse public contributions

These read-only endpoints are available without signing in:

- `/api/contributions`: a paginated list of public contributions.
- `/api/contributions/export`: a paginated JSON export that also includes replies and review history.
- `/api/contributions/schema`: the JSON Schema describing the export format.

Exports use format version 1 and include public attribution, evidence, sources and review information. Each response contains one page. When `nextCursor` is not `null`, pass its value as the `cursor` query parameter to request the next page. Continue until `nextCursor` is `null`. Hidden contributions and private account identifiers are excluded. The private administrative export is separate.

When saving a snapshot or creating a mirror, record the export time and original contribution URLs. Public records may later be corrected or hidden; a snapshot records what was visible when collected. Preserve each contribution's reuse terms and third-party restrictions.

Choose reuse terms for **your original contribution text** when submitting:

| Selection | Meaning |
| --- | --- |
| `CC-BY-4.0` | Others may reuse your original text under Creative Commons Attribution 4.0, with attribution. |
| `CC0-1.0` | You dedicate your original text to the public domain under the CC0 1.0 terms. |
| `UNSPECIFIED` | No additional reuse license is granted. Public access and export do not imply permission to relicense or republish the text. |

Your choice does not change the rights in quoted scholarship, linked images, datasets or other people's work. It does not apply retroactively to older submissions. Credit original authors and image makers, and link to restricted plates and publications. SigLA-derived material retains its recorded CC BY-NC-SA 4.0 conditions. See [LICENSES.md](LICENSES.md) for the project's licenses and exclusions. Share only material you have the right to make public, and leave private contact details out of public fields.

## Where the research stands

The repository covers research through C055. Read [the current state](CURRENT_STATE.md), [campaign index](research/iterations/README.md) and [SMT and Z3 workflow](research/iterations/SMT.md) to reproduce a result or prepare a competing interpretation. C056 is the next available number. The older vessel research below remains open to new evidence.

One useful source for the C044 vessel question is Duhoux's complete 2003 ceramic comparison, especially §4.1.2. In C044, the inspected shape evidence favored a bronze-cauldron interpretation of HT31's first vessel sign, while a conventional vessel category without a fixed material remained plausible. A ceramic vessel matching the sign's combined features, or evidence of the sign's use across materials, could change that assessment. A meaning exclusive to bronze, an administrative action and participant roles remain unestablished.

The complete Duhoux chapter and the relevant original Puglisi figures have not been inspected. The complete Flouda 2024 study is also still needed. Requests for evidence have been prepared but not sent.

A lawful complete copy or a new way to obtain a source can allow a specific source investigation to resume. Read the [current research brief](research/current/CURRENT_RESEARCH_BRIEF.md) for the evidence needed and conditions for starting or stopping work. The [source guide](research/current/SOURCE_GUIDE.md) states what has and has not been inspected. Submitting a contribution does not create a campaign, reserve a task or authorize an experiment.

The eight original tasks are archived. Their original prompts, inputs and identifiers are preserved. New reservations and renewals are closed for lead work, replication and external work. Existing contributors may release a historical reservation, submit results or discuss them. You can contribute an independent reproduction without reopening an archived task.

## Check a software or data change

Run `python3 scripts/verify-public-research.py`, `npm run build`, then `npm test`. Report which checks you ran and which inputs were unavailable. The original full-snapshot verifier needs archives and private inventories omitted from this public release. The public verifier checks the files included here. Passing software checks does not establish ancient meanings.
