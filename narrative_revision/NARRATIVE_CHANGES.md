# Narrative changes

One bounded narrative pass, completed 18 November 2026. Baseline: current 28-page manuscript, SHA-256 `34b4d584861544c86a2c620a411df21fdb1fea09a5cefe88259e1f676b8e8917`.

## Result

The continuous argument is now framed around preservation of the exercise and learner operation. Extraction supplies content and roles; classification guides the interaction strategy; generation creates typed controls; Patty supports preparation, correction and delivery. The preservation decisions connect these responsibilities without claiming a verified production bridge.

## Paragraph-level change ledger

1. **sections/background.tex** — Make the educational preservation problem the reason for the sequence of stages.

   - Previous opening: Three dependent questions organize the workflow.

   - Revised opening: The challenge is to preserve an activity while changing how it can be performed.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

2. **sections/background.tex** — Introduce Patty through its role and functions, retaining the unverified handoff.

   - Previous opening: The latest published MALIN extraction method addresses the first dependency through source-text anchoring and visual reasoning \cite{lasheb2026hybrid}.

   - Revised opening: Source-text anchoring and visual reasoning address the recovery problem in the latest published MALIN extraction method \cite{lasheb2026hybrid}.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

3. **sections/background.tex** — State the central question and derive the contribution from it.

   - Previous opening: The review asks what information must survive each transformation, which interfaces are implemented, and what evidence distinguishes compatibility from faithful accessible use.

   - Revised opening: How can AI-based extraction, classification and interactive adaptation preserve the information and pedagogical operations that make an exercise meaningful? Answering this question requires identifying what must remain recoverable, which changes require authorization and what evidence can verify each transformation.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

4. **sections/review_design.tex** — Give the export analysis a specific role within the evidence design.

   - Previous opening: A finite collection of adapted-exercise ZIP exports provides a separate output-level evidence cohort.

   - Revised opening: Output artifacts address a further question: what representations are actually retained after adaptation? A finite collection of adapted-exercise ZIP exports supplies this output-level evidence.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

5. **sections/literature.tex** — Connect layout analysis to the information required for the learner operation.

   - Previous opening: The distinction concerns the information required downstream.

   - Revised opening: For accessible adaptation, the decisive distinction is the function of content within an activity.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

6. **sections/literature.tex** — Interpret the benchmark comparison through the actual educational target.

   - Previous opening: For MALIN, an end-to-end evaluation unit should therefore be a complete adapted exercise with its source references, pedagogical operation, response structure and necessary visual information.

   - Revised opening: This difference in target determines the appropriate evaluation unit for MALIN: a complete adapted exercise with its source references, pedagogical operation, response structure and necessary visual information.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

7. **sections/preparation.tex** — Derive the preservation contract from the dependency between stages.

   - Previous opening: A complete exercise should keep its original fields and image references alongside derived classifier inputs.

   - Revised opening: The exercise must remain recoverable as its representation changes.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

8. **sections/preparation.tex** — Explain why the unchanged decision rules form an integrated framework.

   - Previous opening: These responsibilities guide selection of complementary mechanisms, rather than a parser ranking.

   - Revised opening: Taken together, these responsibilities follow the exercise from source evidence to the revision authorized for delivery.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

9. **sections/components.tex** — Lead extraction with its scientific problem before explaining the branches.

   - Previous opening: The DB\&IS method processes a page through two complementary branches \cite[Sec.~3; PDF pp.~8--12]{lasheb2026hybrid}.

   - Revised opening: Recovering an exercise requires both faithful source content and an account of how its parts belong together.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

10. **sections/components.tex** — Make classification the methodological bridge from recovery to interaction.

   - Previous opening: The international classification study constructs 2,566 single-label exercises from three French textbooks, retaining 32 adaptation classes \cite{lincker2023classification}.

   - Revised opening: Recovering content does not determine how the learner should respond.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

11. **sections/components.tex** — Explain the purpose of comparing the encoders while preserving the protocol.

   - Previous opening: The study compares French text encoding with CamemBERT, text--layout--image processing with LayoutLMv2, and French text plus layout with LiLT.

   - Revised opening: Different input views test which evidence supports that decision: French text encoding with CamemBERT, text--layout--image processing with LayoutLMv2, and French text plus layout with LiLT.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

12. **sections/components.tex** — Connect category prediction to strategy selection, retaining its limits.

   - Previous opening: Adaptation categories have a different purpose from subject labels.

   - Revised opening: The predicted category becomes useful only through the generation strategy it selects.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

13. **sections/components.tex** — Describe what generation produces and why rendering and correction follow.

   - Previous opening: The thesis describes cross-component adaptation \cite[Sec.~7.2; PDF pp.~165--167]{lincker2025thesis}.

   - Revised opening: A routing decision must now become an activity the learner can operate.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

14. **sections/components.tex** — Motivate expert review through contextual decisions rather than a detached study summary.

   - Previous opening: The 2025 transcription study gives a complementary account of expert work for visually impaired pupils \cite{pacini2025}.

   - Revised opening: Choosing a usable interaction also requires judgments that the source document alone cannot determine.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

15. **sections/components.tex** — Tie the complementary illustration study to task-preserving review.

   - Previous opening: Illustration-role prediction addresses a complementary decision within the overall accessibility problem.

   - Revised opening: Visual review therefore concerns the consequences of a role decision, not merely its predicted label.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

16. **sections/latest_implementation.tex** — Explain why the implementation distinction matters for the next-stage decision.

   - Previous opening: Both representations describe an exercise, but differ in field names, classifier inputs and assets.

   - Revised opening: The downstream decision depends on how the recovered exercise is transferred, not only on whether both systems can parse JSON.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

17. **sections/workflow.tex** — Relate the platform to the operator and learner roles established earlier.

   - Previous opening: Patty organizes textbook transformation through an operator interface, API, worker, persistent records and export renderers \cite{pattyaudit}.

   - Revised opening: Patty brings these transformation and review decisions into an operator environment: an interface, API, worker, persistent records and export renderers organize textbook processing \cite{pattyaudit}.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

18. **sections/workflow.tex** — Explain the methodological purpose of persistence before listing architecture.

   - Previous opening: A Vue/TypeScript operator interface communicates with FastAPI; a separate Python worker processes persistent stage records in PostgreSQL.

   - Revised opening: Keeping the selected interaction traceable requires persistence beyond the rendered page.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

19. **sections/workflow.tex** — Connect delivery back to the preservation framework without implying integration.

   - Previous opening: The stage contracts distinguish implemented representations from proposed conversion obligations (Table~\ref{tab:pattycontracts}).

   - Revised opening: The delivery problem brings the stage contracts together: the released interaction must retain both the exercise information and the decisions that produced its selected revision.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

20. **sections/evaluation.tex** — Introduce technical evidence through the questions it can answer.

   - Previous opening: Table~\ref{tab:evidence} summarizes selected results using their original task units.

   - Revised opening: Each stage raises a different verification question: whether content was recovered, an adaptation category identified, or an output represented consistently.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

21. **sections/evaluation.tex** — Interpret the export observation as bounded evidence about representations.

   - Previous opening: The serialization check observes removal of the four additional display properties; the reference renderer consumes the generator aliases but does not identify those four names as typed display inputs.

   - Revised opening: The distinction between acceptance and preservation is visible in serialization: the four additional display properties are removed, while the reference renderer consumes the generator aliases but does not identify those four names as typed display inputs.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

22. **sections/discussion.tex** — State the reusable inference rather than recap a sequence of project publications.

   - Previous opening: The strongest combined finding is a convergence of requirements and technical mechanisms.

   - Revised opening: The methodological link between the stages is the information each must leave available for the next.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

23. **sections/discussion.tex** — Draw an explicit methodological implication from the existing qualified findings.

   - Previous opening: The research also provides negative or qualified findings that should shape the workflow.

   - Revised opening: Component results also identify where those dependencies are vulnerable.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

24. **sections/discussion.tex** — Connect structural findings to reproducible delivery instead of treating them as an isolated audit.

   - Previous opening: The real export cohort further distinguishes an adaptation body from a reproducible transformation record.

   - Revised opening: The export cohort shows why the learner-facing body and the transformation record serve different purposes.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

25. **sections/discussion.tex** — Make the contribution visible and proportional to the existing evidence.

   - Previous opening: The algorithms and component experiments are already published.

   - Revised opening: The original contribution lies in making these cross-stage dependencies explicit, rather than proposing new component algorithms or experiments.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.

26. **sections/conclusion.tex** — Answer the Background question through the cross-stage preservation argument.

   - Previous opening: Accessible textbook transformation depends on preserving the exercise across successive representations.

   - Revised opening: AI-based textbook transformation can preserve a meaningful activity only if information and decisions remain recoverable as its representation changes.

   - Scientific boundary: original evidence, attribution and local implementation/evaluation limits retained. Exact before/after text is in `paragraph_changes.json` and the source patch.


## Scope and verification

26 paragraphs in 10 active section files were revised. No section was moved or renamed. Title, Abstract, keywords, highlights, bibliography, declarations, tables, figures, equations and supplementary evidence remain unchanged. No new literature, experiment, source audit or reviewer was commissioned.

Rebuilt with `build/compile.ps1`; citations checked with the established rendered-link checker. All pages were rendered and all five contact sheets inspected; diagrams, tables, running text and references remain legible. No overfull boxes, unresolved references or detected boundary violations. The manuscript remains 28 pages.


## Recovery and deliverables

`baseline/` preserves editable sources, original figures and the previous PDF. `baseline_manifest.json` records hashes; Git status/diff preserve the starting state (clean). `MANUSCRIPT_SOURCE_DIFF.patch` contains only manuscript section edits and passes reverse-application checking. The canonical PDF is `../MALIN_Journal.pdf`; the requested revision copy is `MALIN_Journal_Narrative_Revision.pdf`.
