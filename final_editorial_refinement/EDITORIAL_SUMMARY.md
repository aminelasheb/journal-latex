# Final light editorial pass

Eleven local wording substitutions in sections/components.tex and sections/evaluation.tex. Existing paragraphs, headings, section order and the research argument are preserved. No first-person research participation was added; the existing “We propose” remains limited to the Review’s prospective evaluation.

## Main improvements

- Lead with the adaptation taxonomy and its exact filters instead of the thesis as grammatical subject; retain the source citation and separate study populations.
- State the multipleChoiceInput/multipleChoicesInput version distinction directly, retaining both names and the requirement for versioned conversion rules.
- Replace ambiguous or awkward wording about the transcription workflow, category selection and configuration retrieval.
- Present the composite extraction score and its heuristic weights directly; preserve published-result attribution and the uncompleted status of the earlier proposed evaluation.

Necessary explicit attribution remains for external prior art, incompatible implementations, corpus versions, unresolved reporting discrepancies and overlapping evidence. Already clear paragraphs were left unchanged.

## Verification

All numbers in both edited files have identical token counts and values. Every citation/reference/label command is identical and in the same order. Tables, figures/captions, equations, paragraph counts and headings are unchanged. All other source files, the title/Abstract, bibliography, supplements, visual assets, D1–D8, conclusion, Data/code and AI-use disclosure are byte-identical to the recoverable baseline. No science, reference, experiment or supplementary package was added or relocated.

Established build/compile.ps1 passed:30 pages,39 references,142 rendered citation/reference links checked without errors. No undefined references/citations, duplicate labels, overfull boxes or LaTeX errors. Affected pages9,12–14,18,21 were visually inspected. Exact reversible delta: MANUSCRIPT_SOURCE_DIFF.patch. Baseline source/PDF and prior Git changes are retained.

Canonical PDF: ../MALIN_Journal.pdf. Revision copy: MALIN_Journal_Final_Editorial.pdf. Final SHA-256: `e0dc538c61abe4ce7f03c516b3adb2e4df49ed3451388bc1033412d30fb23e14`.

## Exact changes and reasons

1. **sections/components.tex**

Before: The reported text fields include instruction, labels, statement, hint, example and references.

After: These text fields include instruction, labels, statement, hint, example and references.

Reason: Remove unnecessary documentary qualification within the already identified published architecture.

2. **sections/components.tex**

Before: When native text is unavailable, the reported route uses the visual model for recognition and structuring.

After: When native text is unavailable, the image-based route uses the visual model for recognition and structuring.

Reason: Name the input condition directly; retain the separate fidelity requirement.

3. **sections/components.tex**

Before: The thesis starts from 36 adaptation categories and retains 33 after excluding \texttt{NonAdaptable}, \texttt{Atypique} and the very rare \texttt{EchangeLettre} class; multi-label exercises are also excluded from its single-label experiment. Its distinct operation corpus contains 3,301 exercises in 16 classes

After: The adaptation taxonomy initially comprises 36 categories, with 33 retained after excluding \texttt{NonAdaptable}, \texttt{Atypique} and the very rare \texttt{EchangeLettre} class; multi-label exercises are also excluded from this single-label experiment. The distinct operation corpus contains 3,301 exercises in 16 classes

Reason: Lead with the taxonomy and corpus rather than the thesis; preserve every filter, count, citation and distinction from the published32-class study.

4. **sections/components.tex**

Before: The examples above make the category a decision between recovered content and generated interaction.

After: These examples show why category selection links recovered content to generated interaction.

Reason: Replace awkward decision-between wording with the same cross-stage relationship.

5. **sections/components.tex**

Before: It describes requests, preparation, retrieval, adaptation choices, verification, delivery and feedback.

After: The transcription workflow encompasses requests, preparation, retrieval, adaptation choices, verification, delivery and feedback.

Reason: Make the studied workflow the subject; keep explicit attribution to the2025 study and its participants.

6. **sections/components.tex**

Before: The thesis representation uses names such as \texttt{multipleChoiceInput}, whereas the platform interface uses \texttt{multipleChoicesInput}. The names belong to distinct representation versions.

After: Distinct representation versions use \texttt{multipleChoiceInput} and, in the platform interface, \texttt{multipleChoicesInput}.

Reason: Explain the exact schema-name distinction directly; preserve the requirement for stated versions/conversion rules and avoid claiming a verified converter.

7. **sections/components.tex**

Before: rather than inheriting whichever configuration is current at inspection time.

After: rather than inheriting whichever configuration is current at retrieval time.

Reason: Describe record retrieval rather than external inspection; preserve concrete settings/model provenance.

8. **sections/evaluation.tex**

Before: These source-reported results do not isolate model architecture under identical prompting.

After: These published results do not isolate model architecture under identical prompting.

Reason: Keep prior-publication status without repetitive source-analysis language.

9. **sections/evaluation.tex**

Before: The paper's composite score is

After: The extraction comparison uses the composite score

Reason: Introduce the unchanged equation through its scientific purpose and original comparison.

10. **sections/evaluation.tex**

Before: The weights are explicitly described as heuristic

After: The weights are heuristic

Reason: State the same property directly, with the identical supporting citation.

11. **sections/evaluation.tex**

Before: The thesis proposes comparing adapted content and reformulated instructions against 918 manually adapted exercises from a CM1 textbook excluded from model training

After: A previously proposed evaluation compares adapted content and reformulated instructions against 918 manually adapted exercises from a CM1 textbook excluded from model training

Reason: Retain previous-proposal status and the exact citation; the following sentence still states that completed results are unavailable.
