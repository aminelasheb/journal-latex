# Note3 — Minimal authorial-voice refinement

Six sentences changed in sections/components.tex (§2.2.2–2.2.4; PDF pp.9,11–12,14). No paragraph, heading or section was reordered; no first-person research participation was added. The complete active manuscript was read before editing. Existing explicit attribution was retained wherever needed for external methods, study/version boundaries, corpus differences and unresolved source discrepancies.

## Exact sentence changes and reasons

### 1

Before: The paper evaluates four VLM configurations over 100 pages and 791 exercises from five publishers.

After: The four VLM configurations were evaluated over 100 pages and 791 exercises from five publishers.

Reason: Make the evaluated configurations the subject; the surrounding published-method context and original population remain explicit.

### 2

Before: Lincker distinguishes two classification targets: a \emph{pedagogical operation} describes what the learner is asked to do, whereas an \emph{adaptation category} specifies how the exercise can be presented and answered, particularly when handwriting or visual organization creates a barrier.

After: Exercise classification addresses two complementary targets: a \emph{pedagogical operation} describes what the learner is asked to do, whereas an \emph{adaptation category} specifies how the exercise can be presented and answered, particularly when handwriting or visual organization creates a barrier.

Reason: Lead with the scientific distinction; the same Lincker citation and exact section/appendix locators remain in the paragraph.

### 3

Before: A matching activity may use choice controls: the thesis groups \texttt{Associe} within CM rather than defining a separate matching-widget family.

After: A matching activity may use choice controls: \texttt{Associe} belongs to CM rather than a separate matching-widget family.

Reason: Explain the same source-defined family membership directly; retain the existing Figure4.3 citation in this paragraph.

### 4

Before: Table~4.1 of the thesis makes the distinction concrete through two visually similar sentence-completion tasks \cite[Sec.~4.2; Table~4.1]{lincker2025thesis}.

After: Two visually similar sentence-completion tasks make this distinction concrete \cite[Sec.~4.2; Table~4.1]{lincker2025thesis}.

Reason: Make the documented tasks the subject; preserve the identical citation and exact table locator.

### 5

Before: A complementary example in Appendix~D uses \texttt{Echange} to turn a task asking learners to put supplied words in order into manipulable word units \cite[Appendix~D, Table~D.1]{lincker2025thesis}.

After: For a task asking learners to put supplied words in order, the \texttt{Echange} adaptation presents the words as manipulable units \cite[Appendix~D, Table~D.1]{lincker2025thesis}.

Reason: Describe the adaptation mechanism directly while retaining the source-specific AppendixD citation.

### 6

Before: The examples page pairs adapted JSON with rendered interactions, including editable swappable units for sentence construction.

After: Adapted JSON is paired with rendered interactions, including editable swappable units for sentence construction.

Reason: Remove page-centered narration without adding a platform capability, deployment claim or claim of new execution; the same interface citation supports the paragraph.

## Preservation and build

Only the six recorded substitutions differ from the preserved source. Title/Abstract, all other sections, numerical results and experimental conditions, bibliography, S1/S2, all tables/figures/captions/equations/assets, D1–D8, conclusions, Data/code and AI-use disclosure retain identical bytes. All citation/reference/label commands in the edited file are identical and in the same order. The only removed numeric-token occurrence is the redundant narrative mention of thesis Table4.1; the exact Table4.1 citation locator remains unchanged. No metric, population, category count or model version changed.

Paragraph count, headings and their order are unchanged. The unverified extraction-to-Patty handoff and all scientific limitations remain. No new example, reference, experiment, source audit, peer review or supplementary relocation.

Established build/compile.ps1 passed: 30 pages;39 references;142 rendered citation/reference links checked, zero errors. No overfull boxes, undefined citations/references, duplicate labels or LaTeX errors. Affected pages were rendered and inspected.

Canonical output: ../MALIN_Journal.pdf. Revision copy: MALIN_Journal_Authorial_Voice.pdf. Exact source diff: MANUSCRIPT_SOURCE_DIFF.patch (reverse-application check passed). Baseline source/PDF and prior Git changes are retained locally. No new supporting package was created.

Final PDF SHA-256: `bf6b2a3a0569cee318b48e0186b80b56817cd4b577a4c5113c24ef0a0b077b3b`.
