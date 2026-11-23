# Design QA: Linear A public research hub

Review date: 22 November 2026, America/Chicago.

Reference: https://pequalnp.com/live

Implementation: existing Linear A Sites project, local managed preview.

## Comparison and intent

The reference and implementation were captured together at the same desktop width. The comparison checked the warm paper background, compact masthead, dark latest-update bar, serif heading, monospace statistics and research identifiers, colored program map and accessible secondary navigation. The implementation adapts these structural elements to six actual Linear A programs and their evidence record. It preserves the project’s identity and attributes the reference.

The reference’s live fleet represents a different kind of operation. Here, a dated research snapshot and actual contribution activity are explicitly separate. This intentional difference prevents static campaign material from implying that agents are running.

## Visual and interaction review

- Desktop: the map, claim board, evidence detail and report reader were inspected at approximately 1348 pixels wide. Cards, headings, filters and reading columns fit without overlap.
- Narrow layout: the home map, native navigation menu, archive search and claim board were inspected in a 390 × 844 CSS-pixel frame. The actual content width and scroll width both measured 375 pixels, excluding the scrollbar. The diagram becomes a readable program grid and the board becomes a single column.
- Navigation: a program card opened its barrier, next test, findings and source reports. Its claim-board link applied the program filter.
- Claim filtering: searching `LA-048-001` returned the single qualified claim. Opening it exposed its recorded limits, connected experiment, earlier claim and report.
- Archive search: the word `unwritten` with the reports filter returned five relevant original reports/reviews, including a match in report body text. Search state survived navigation.
- Reader: the C048 report, table, citations and raw-file link rendered. Review identified and corrected a duplicated initial heading and emphasis parsing that could remove asterisks from numeric sign identifiers. A dedicated regression check covers the sign case.
- Contributions: the correction route carried the exact source path into the draft. A local test title autosaved and survived reload; it was then cleared. No test contribution was submitted to the public database.
- Activity: manual Refresh showed a new checked-at time after requesting the actual activity endpoint. No synthetic activity was displayed.
- Console: no site-origin warnings or errors appeared in the reviewed pages. Browser-extension metadata messages were unrelated to the application.

## Issues resolved

1. Research freshness: the former C044 presentation is now current through C048.
2. Archival completeness: earlier nested reports/code are indexed with recovery provenance; the missing C++ extension was added to file serving and code categorization.
3. Scientific scope: the shared HT89 banner now includes “under the tested model”; evidence-detail assumptions are prominent.
4. Reading fidelity: initial report titles render once and numeric sign asterisks remain visible.
5. Runtime size: one compressed archive pool replaces duplicated embedded content while retaining full downloads.

The automated release gates cover source-byte integrity, provenance membership, contribution visibility, safe rendering, archive routes and research calculations. They supplement the browser review and do not establish a decipherment.

final result: passed
