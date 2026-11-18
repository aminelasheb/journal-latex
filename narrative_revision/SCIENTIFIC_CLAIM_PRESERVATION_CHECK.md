# Scientific claim preservation check

## Automated invariants
- All numerical-token multisets are identical within each active section file, including scores, sample sizes, splits, dates, versions, counts and model-number strings.
- All citation, reference and label commands are identical and in the same order within each section; optional citation locators are retained.
- Every table, figure and equation environment is identical. All original figure assets and diagram files are byte-identical.
- `main.tex`, `references.bib`, frontmatter and declarations are byte-identical. Title, Abstract, keywords, highlights, funding, AI-use statements and other declarations therefore remain intact.
- The common evidence-boundary paragraph is unchanged verbatim.
- The existing supplementary evidence was not edited or re-executed.
- The source-only patch passes `git apply --reverse --check`; no baseline working changes were discarded.

## Scientific equivalence checks on revised prose
The edited paragraphs were compared with the saved baseline for mechanism, attribution, evidence class and downstream implication. This was a preservation review of existing statements, not a new independent audit of original papers or production code.

- Background: adds an explicit question and introduces documented Patty functions earlier. The latest extractor-to-Patty handoff remains explicitly unverified.
- Comparative review: retains the distinction between layout labels, instructional roles and the complete exercise as a proposed evaluation unit. No new parser comparison or superiority claim.
- Preservation decisions: motivates the existing responsibilities; exact operational rules and their unvalidated cross-project applicability remain unchanged.
- Extraction: complementary native-text/typographic and visual branches retain the same model-specific orchestration, sources and scope. Existing implementation differences remain explicit.
- Classification: explains the transition from recovered fields to adaptation routing without changing data, model configurations, reported performance, label inventories or safeguards' proposed status.
- Adaptation: describes typed controls and HTML as the documented output, with all versions, model options, schema limitations, ongoing evaluation and contextual expert-study boundaries retained.
- Interface conversion: motivates the need for explicit mapping without expanding the prototype beyond its selected flat-field/word-bank/asset subset. Unsupported channels and missing production trace remain stated.
- Human supervision: relates persistence and selected revisions to delivery; approval remains non-gating in the reference routes and the release policy remains proposed.
- Exports: all accounting paragraphs and tables remain unchanged. The revised interpretation still separates acceptance, serialized-field preservation, rendering impact and pedagogical correctness. No fidelity or accessibility result is inferred.
- Discussion/conclusion: the opening question is answered by recoverable content, explicit decisions and authorization, rather than by claiming a completed end-to-end experiment. Proposed requirements remain distinct from validated outcomes.

## Essential evidence retained
- Published hybrid extraction: 100 pages / 791 exercises / five publishers; content F1 0.897, JSON score 0.998, image recall 0.978 remain attributable to the published Gemini configuration.
- Separate classifier: 2,566 exercises / 32 categories; accuracy 0.802 and macro-F1 0.714 remain separate from runtime textual routing.
- Export cohort: 278 distinct bodies, 225 strict-schema passes and 278 isolated-model acceptances; the 53-failure partition, version counts and diagnostic units remain intact.
- Synthetic checks: original assertions, controlled mutations, exact-character/type checks and helper/schema fixtures are unchanged; no additional execution was performed.
- No matched production trace, validated end-to-end accessibility result or pedagogical-effectiveness result has been introduced.

## PDF verification
- Baseline and revised length: 28 / 28 pages.
- Protected environments: 7 tables, 3 figures, 3 equations.
- Bibliography: 35 entries; 92 source citation commands and 16 cross-reference commands.
- Rendered checks: 128 citation/cross-reference links, zero errors; numeric labels matched to bibliography identities and actual label destinations.
- No unresolved references/citations, overfull boxes or detected page-boundary violations.
- All 28 pages rendered; five contact sheets visually inspected for layout, diagrams, tables and references. No clipping or overlap observed at that inspection scale.
- Revised PDF SHA-256: `33bd99d39ac5cef6a7a08613795a6de8188aa6f8be22c2cd18644386af5b1d58`.

Machine-readable evidence: `preservation_checks.json`, `verification.json`, `baseline_manifest.json`; rendered pages in `layout/` and compilation record in `compilation_console.txt`.

## Residual scope
This pass improves the scientific argument without changing its evidence. It does not resolve pending scientific, access, archival, rights or author-confirmation issues from earlier reports, and does not establish submission readiness.
