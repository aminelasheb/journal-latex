# Pedagogical integrity: performed screening and proposed expert review

| Namespace | Artifact | Flag occurrences | Static flags |
|---|---|---|---|
| CM1_2019 | P13Ex7.json | 6 | empty_contents |
| CM1_2019 | P15Ex15.json | 1 | empty_contents |
| CE2_2019 | P33Ex8.json | 6 | empty_contents |
| CE2_2019 | P121Ex17.json | 1 | empty_lines |

Performed: exhaustive structural inspection, not expert scoring. 10 empty/whitespace-only text nodes were found in the 278-artifact cohort; empty text is not necessarily a defect. CE2 P121Ex17 has an empty instruction.lines array and three configured controls. The separate CE2 P18Ex8 has no configured control nodes. Empty content containers in other flagged records may be intentional blank editable targets. No empty phase/page/line list is repaired or automatically declared erroneous. No explicit answer/value/selected/correct/defaultValue-style fields were found by the specified key screen (0 occurrences); answer leakage through ordinary text/options/examples remains unassessed. Showing supplied choices or editable original text can be intentional. The exported collection alone cannot establish instruction or operand preservation.

## Reproducible human protocol (not performed)

Freeze a rights-cleared source→adapted JSON→HTML case bundle with versions and hashes. Two qualified reviewers should independently assess cases using explicit criteria; retain their judgments and adjudicate disagreements. Record each criterion as preserved / specific defect / uncertain / not applicable, with source/output pointers and severity justified by the learning task. These are proposed coding categories, not scores already assigned. Do not compute fidelity percentages until reference scope, denominator and adjudication are established.

| Criterion | Static evidence | Additional evidence and judgment |
|---|---|---|
| Instruction completeness | Nonempty fields, phase-specific directives | Original instruction and all phases; expert checks retained subquestions and reformulation |
| Statement/operands | Text/control structure and empty containers | Original operands/word banks; expert maps each required item without correcting intentional errors |
| Intentional errors/blanks | Literal strings preserved for comparison | Original source and pedagogical objective; distinguish target error from extraction failure |
| Images | Identifier syntax, repeated references, asset availability | Original page and crop ownership; expert decides essential/informative/decorative role |
| Response action | Configured control types/options | Task objective plus rendered HTML; suitable motor/visual demands require expert/user context |
| Answer leakage | Prefill markers, examples, hints and choices can be located | Expert checks whether any shown information supplies the required inference; source comparison essential |
| Semantics | Internal contradictions can be flagged | Full task/source; meaningful equivalence cannot be inferred from schema validity |
| Navigation | Explicit phase/page order; generator settings | Full HTML/browser exercise; confirm every item and follow-up reachable and stable |
| Functional accessibility | Static control names establish no conformance | Browser keyboard/focus/assistive technology tests for declared requirements |
| Review/approval | No event metadata in these exports | Attributed correction/approval history and release/omission reconciliation |

Prioritize all flagged records, schema/runtime discrepancies, both P52Ex1 variants and all image-bearing/multiphase cases, then a prospectively defined sample of ordinary cases. This risk-based selection is not a representative population estimate. Do not infer that an empty optional example/hint/reference is an omission. No actual expert ratings, learner experiment or pedagogical-fidelity rate was produced.


Audit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.
