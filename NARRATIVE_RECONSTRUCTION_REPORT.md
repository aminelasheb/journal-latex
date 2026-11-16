# Narrative reconstruction — C2, C3, M1, M2, M3

Focused revision of the existing manuscript, 15 November 2026. The corrected C1 build workflow and BibTeX keys/figure labels are retained. Snapshot: `build\contribution_revision\baseline-20261115-234105`; it includes current source, figures, PDF, corrected build script, C1 verification and prior Git diff/status. No reset, commit, new reviewer, broad search, inference or source-repository modification.

## Evidence reused and targeted checks

Reused the independent scientific review, C1 audit, remaining-work list, contribution/source ledgers, original P13 full-text method pages, cross-repository matrix, Patty S01–S42 locators, reproduction notes and bounded extraction manifest. Targeted inspection checked `cropImages.py`, `drawBoxes.py`, `classification/src/exercise_classifier.py`, Patty's `extracted.py`, extraction text assembly and TSV export. These checks confirmed named crop/overlay identity, word-bank assembly, English/French fields, silent extra-field defaults and TSV limits. No complete repository audit was rerun.

## Revisions and finding status

| Finding | What changed | Status and remaining evidence |
|---|---|---|
| C2 | CONTRIBUTION_BOUNDARY.md separates published methods/experiments, software implementation and this paper's additional interface specification/audit findings. Background, scope, discussion and conclusion now state that bounded contribution. | Partially resolved. A distinct validated Method contribution remains unestablished. Authors must approve scientific scope/type; a Method claim requires an additional reusable procedure/artifact and appropriate evidence. Existing provisional Review framing retained, not treated as automatic acceptance. |
| C3 | The source-preparation stage now identifies two implemented paths; extraction handoff explicitly names representations and conversion gaps. The conceptual exercise continues through classification, strategy, generation, rendering and review without being called an executed cross-repository release. | Claim boundary clarified; empirical integration remains unresolved. No matched trace was created or inferred from unrelated examples. An authorized source→JSON→class→settings→adapted JSON→HTML trace and frozen versions are still required for an actual complete-path demonstration. |
| M1 | PIPELINE_INTERFACE_CONTRACTS.md covers all eight transitions, source/page/exercise identity, text roles, word banks, crop assets, classifier labels, strategy/settings provenance, overrides, output and approval/export state. Compact manuscript table replaces the historical stage inventory. | Addressed at documentation level. Implemented fields and proposed compatibility obligations are explicit. No lossless converter or release provenance package is claimed; those require implementation/testing and author assets. |
| M2 | Latest implementation and historical extraction evidence moved adjacent to published extraction, before classification; actual classifier routing placed beside classification; generation/settings/controls moved into adaptation. Delivery/runtime discussion follows output and review. Conclusion follows preservation dependencies rather than chronology. | Targeted narrative reconstruction completed; no independent re-review in this session. Published studies support the forward method rather than form separate chapters. |
| M3 | EXTRACTION_IMPLEMENTATION_CONCORDANCE.md records mechanism-by-mechanism evidence. Extraction text and published-method caption directly distinguish PDFMiner/PyMuPDF, crop validation, style alignment, JSON repair, model requests and evaluation configuration. | Documentation mismatch addressed. Published mechanisms remain described as published; missing current-code mechanisms were not invented. Published scores are not attributed to the modified tree or deployed service. Reproducing those scores remains conditional on matching artifacts. |

## Current reading order

Source preparation/preservation → published extraction with adjacent current-code concordance → structured-output handoff → classification and concrete routing → strategy/generation/typed controls and visual review → correction, export and execution provenance → unchanged task-specific validation evidence → discussion and bounded conclusion.

The proposed compatibility record is a reporting/conversion specification, not a newly invented database schema. TSV is expressly insufficient to transfer styles, crop assets, strategy provenance or an imported class override. Word banks cannot be silently dropped, and equal label names cannot prove checkpoint equivalence. Existing schemas and prompt/settings versions remain version-specific.

## Verification

- Final PDF: 23 pages, SHA-256 `1cba6d464387ed76c5506c7e327721a39749f926aa103511439af4293a05ef19`.
- Citation integrity: 23 bibliography identities, 67 active citation commands, 9 object-reference commands, 93 actual rendered internal links checked, zero mismatches. Evidence: `build/contribution_revision/verification.json`.
- `references.bib`, `sections/evaluation.tex` (all reported results/tables/formulae) and corrected `build/compile.ps1` are byte-identical to baseline. Five numerical source paragraphs covering classification and illustration experiments remain exact; their placement/supporting context was reorganized. No published score or dataset count was corrected or invented.
- All pages rendered; contact sheets inspected; no horizontal boundary issues, overfull boxes or unresolved citations. The updated contract table and published-method figure caption are included. All 28 original PDFs retain their hashes.
- Old C1 report describes its original corrected snapshot. Its resolution is preserved; this revision's link/page map is the new verification JSON rather than the historical page map.

## Next author decisions / scientific blockers

Approve the contribution statement and provisional Review direction; determine whether there is a separate Method contribution with evidence. Supply a permitted matched trace/frozen extraction release and deployment provenance before claiming full integration. Existing validation, metric clarification, copyright, authorship and declarations remain outside this focused revision. No submission-ready status is asserted. Stop here before further independent reviews.
