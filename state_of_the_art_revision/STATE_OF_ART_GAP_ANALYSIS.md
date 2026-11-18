# State-of-the-art gap analysis — before manuscript edits

## Baseline and reading
The current canonical MALIN_Journal.pdf was preserved with all section sources, bibliography and figures. Its SHA-256 is d83bc14aedd97b2427842a64b643f3cdc7cf9bc8bca31c22165d74667c162a22 (28 pages). The specifically named MALIN_Journal(20261118-160427).pdf was not found in the source/project tree; the current canonical file contains the latest author-requested Abstract and narrative. It is the retained working baseline, with no rollback to an older version. All 28 PDF pages, including tables, figures, equations, declarations and references, were read as extracted text; active related-work and review-design sources were also examined. Existing uncommitted Abstract changes were preserved.

## Already adequate
- Section 2.1.2, baseline pp.4–6: dataset supervision, layout versus instructional roles, native-text anchoring, hybrid/VLM families, parsing evaluation, task-sensitive image alternatives, constrained generation, item interchange, provenance and web/publication accessibility.
- Table 2 already distinguishes architectural mechanisms from evaluated responsibilities and avoids a leaderboard. It does not need another parser row.
- Sections 2.2.2–2.2.5 already supply detailed MALIN extraction/classifier/generation/Patty implementation distinctions. Section 2.3 covers results, isolated checks, export bodies and proposed educational assessment.
- Discussion already treats recall versus recognition, context-dependent adaptation, sampling and missing end-to-end evidence. Repeating these examples would add little.

## Scientifically useful additions to investigate
1. **Educational classification target**. Missing: external evidence separating cognitive-demand labels and question/answer format from adaptation routing. Why: prevents interpreting all educational classification as the same task. Integrate one short paragraph in 2.1.2 after document-evaluation granularity, before accessible task equivalence. Original candidates: Mohammed & Omar, PLOS ONE 2020 (actual classifier); EduQuest, EDM 2024 (format/Bloom annotations). Do not repeat the MALIN dataset, encoder descriptions or scores from 2.2.3; refer to that section.
2. **Generative transformation versus new-content generation**. Missing: an external source-based textbook transformation and its actual evaluation target. Why: situates Patty within established AI-supported transformation rather than suggesting it is the first. Candidate: LearnLM Team, Towards an AI-Augmented Textbook, version-pinned technical preprint. Integrate a concise comparison with source/operation preservation; no learning-effect comparison with MALIN and no claim that this study validates disability-specific adaptation.
3. **Inspectable intermediate representations in educational authoring**. Missing: external human-in-the-loop interactive authoring with explicit representation transitions. Why: connects structured generation and operator review to prior methodological practice. Candidate: SimStep, CHI 2026. Include only after full primary methods/evaluation access, or exclude if unavailable. Distinguish simulation authoring from adapting one existing exercise.
4. **Synthesis of generation, formats and verification**. Existing final paragraph distinguishes grammar, schema and web access but does not yet connect the external educational evidence. Replace/consolidate that paragraph to explain the complementary responsibilities, using existing grammar/standards references and the newly verified educational sources. No separate major heading.

## Additions deliberately avoided
No new generic document-parser descriptions, benchmark numbers, standards catalogue, production implementation details, classification-label mappings, learner experiments or unsupported absence/priority claims. Classification/adaptation evidence may justify two short thematic paragraph headings within 2.1.2, not a new Related Work section. Table 2 can remain byte-identical; the new education studies are compared in prose without pretending their tasks are interchangeable.

## Comparisons needing stronger interpretation
The parsing-family paragraph lists Donut/Nougat/olmOCR separately; consolidate around source channels and output targets using existing verified reports, without asserting new capabilities or current-version performance. The standards paragraph already states their scope; retain rather than repeat it. Conclude with the additional obligation to retain or explicitly authorize the learner operation.

## Verification gate
No candidate is yet authorized for manuscript inclusion by this gap analysis. Full-text methods, evaluation, metadata and version checks must precede any edit. Final inclusion/exclusion and locators will be recorded in VERIFIED_PRIMARY_SOURCES.md and CLAIM_TO_SOURCE_MATRIX.md. This is a targeted enhancement, not a new systematic-review screening exercise.
