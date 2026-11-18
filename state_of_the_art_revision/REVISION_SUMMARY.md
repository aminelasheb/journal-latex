# Revision summary

Completed one focused enhancement on 18 November 2026.

## Changes
- Renamed existing §2.1.2 to “State of the art and methodological positioning”; its position under Method details is unchanged.
- Added educational classification distinctions and two verified primary references: PLOS ONE cognitive-level classification and the EDM EduQuest dataset/annotation study.
- Added external generative transformation and inspectable-authoring evidence: the version-pinned Learn Your Way technical preprint and published CHI SimStep study.
- Consolidated the LayoutLMv3 caveat and strengthened the final synthesis linking recovery, educational decisions and executable interaction.
- Net addition: 284 whitespace-delimited source tokens; manuscript length 29 pages, compared with 28 at baseline. No new table or figure.

## Exact edit scope and recovery
Only sections/literature.tex and references.bib changed. All original bibliography entries are byte-preserved; additions are appended. All other source files, including Abstract/frontmatter, numerical results, D1–D8, synthetic checks, export/failure accounting, figures, conclusions and declarations, match the saved baseline. Existing uncommitted changes were preserved. LATEX_SOURCE_DIFF.patch records this task alone and passes reverse-application checking.

The specifically requested timestamped PDF was absent from the project/source tree. The actual latest canonical PDF, containing the most recently approved Abstract, was preserved and used; its baseline hash and all source hashes are in baseline_manifest.json. No older version was substituted.

## Verification
- Built with the established build/compile.ps1 script.
- 39 bibliography entries, 97 citation commands, 19 cross-reference commands.
- 136 actual rendered citation/reference links checked against bibliography identities and label destinations: zero errors.
- Each new rendered bibliography title and DOI independently matched to its verified identity (new_reference_identity_checks.json).
- All tables, figures and equations are unchanged, including Table 2. Their numbered citations update through BibTeX keys.
- No duplicate keys/DOIs, unresolved citations/references, overfull boxes or detected horizontal boundary violations.
- All 29 pages rendered; five contact sheets inspected, plus full-size affected p.5, Table 2 on p.6 and new bibliography entries on p.28. No clipping/overlap observed.
- Final PDF SHA-256: 2fc4efe6be469d8ee1a2426e9de22fc2671e245f7eae8a848b0c29dc324ebce4.

## Review structure and limitations
The retained official MethodsX Review template (Version 6, September 2024; analysis/official_sources/review_template.docx.txt) was checked for structure: Background, Method details, Conclusion and existing information/declaration elements remain in place. No Method Article-only validation requirement, unverified page limit or new major section was imposed. The official Elsevier Research Elements page still links a Review template, but direct ScienceDirect access remains restricted; this is a structure-preservation check, not certification of current submission compliance or acceptance.

No newly cited bibliographic identity remains unresolved. Source-version limitations are disclosed: Learn Your Way is a technical preprint; EduQuest uses a proceedings-supplied repository DOI; SimStep's author copy is 32 pages with placeholder publication furniture, so final metadata comes from ACM/Crossref and included methods/evaluation claims are cross-checked against indexed ACM primary text. The official final ACM download returned 403. No final-PDF pagination or identical-draft claim is invented.

No external inference, new experiment, production edit or reviewer was run. Earlier scientific/access/rights/author-confirmation issues remain outside this enhancement.

## Evidence files
STATE_OF_ART_GAP_ANALYSIS.md; VERIFIED_PRIMARY_SOURCES.md; CLAIM_TO_SOURCE_MATRIX.md; COMPARABILITY_AND_VERSION_CHECK.md; REDUNDANCY_AUDIT.md; SCIENTIFIC_POSITIONING.md; LATEX_SOURCE_DIFF.patch. Machine checks and renderings are retained beside these reports.
