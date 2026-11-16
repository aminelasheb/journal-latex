# Reviewer 2 — Document AI, computer vision and multimodal systems

Cycle 1; independent simulated review; 16 November 2026.

## Review identity and inspection boundary

Reviewed the complete actual `MALIN_Journal.pdf`, 23 physical pages, SHA-256 `a2987bce53e5b86eee812547e853bb35d9d966bbeafe56bb9a1603a96b7d9336` (independently checked). Page locators below refer to this PDF, not source-publication pagination.

Initial judgment was formed from this manuscript before targeted verification in primary publications and code. No previous internal review, audit conclusions, other reviewers' reports or coordinator conclusions were consulted. Read `peer_review_cycles/policy/VERIFIED_METHODSX_CRITERIA.md`; its distinction between verified templates and uncertain present editorial policy governs this assessment.

Materials actually inspected:

- Full `build/qa/manuscript_text.txt`; all 23 pages visually represented in `build/qa/contact-01.jpg` through `contact-04.jpg`, inspected with the image viewer. The latter covers pages 19–23. Contact sheets support overall layout inspection, not pixel-level certification of every small table cell.
- `main.tex` and every active section: frontmatter, background, review_design, literature, preparation, components including nested latest_implementation, workflow, evaluation, discussion, conclusion and declarations; `references.bib`; all four active vector sources `graphical_abstract.tikz`, `hybrid_extraction.tikz`, `architecture.tikz`, `patty_software.tikz`.
- The accompanying `supplementary/MALIN_reproduction_specification.md`.
- Targeted primary PDF verification: `Lasheb_Hybrid_Vision_Language_Extraction_for_Inclusive_and_Accessible_Educational_Content_DBIS2026_Tartu.pdf`, physical pages 8–13; `Lincker_Noisy_and_Unbalanced_Multimodal_Document_Classification_Textbook_Exercises_as_a_Use_Case_CBMI2023_Orleans.pdf`, physical pages 3–6. Both are in `C:/Users/lasheb/Documents/Malin Journal/` and were read only.
- Targeted latest extraction source in `C:/Users/lasheb/Documents/GitHub/extractionPipeline-TxtStyle/`: `pdfToTxtStyle.py`, `extraction-gemini-vision.py`, `postprocessing.py`, `pipeline.py`, `classify_extractions.py`, `classification/src/exercise_classifier.py`, and detection/cropping/annotation source searches. Checked base HEAD and working-tree status. No API keys were read.
- Targeted historical source in `C:/Users/lasheb/Desktop/patty/Patty/`: `backend/patty/extraction/extracted.py`, `extraction/submission.py` (field construction and numbered-record selection), `extraction/llm/base.py`, `extraction/llm/gemini.py`, `classification/models.py`, `classification/submission.py`, `adaptation/adapted.py` (model configuration and representation definitions). Confirmed HEAD `9bc8e7eaa673d884602ace49f1d1cdd4333c34c8` and existence of `backend/generated/patty_json_to_html.py`.

No inference, corpus-wide re-audit, archive recount, new rendering experiment or execution of the deployed platform was performed. The 278-body results are assessed as reported findings and an inspected protocol, not independently replicated here. All external source trees remained unchanged. Only this review report was written.

## A. Overall assessment

This is a useful, technically cautious critical synthesis. Its strongest aspect is distinguishing published hybrid extraction, the current extraction/classification working tree, the historical Patty application, observed interface behavior and a finite export cohort. These are often incorrectly treated as one implemented and evaluated system; this manuscript largely avoids that error. It also correctly distinguishes syntactic acceptance from preservation, image-file existence from pedagogical image ownership, and an interaction schema from accessible task equivalence.

The cross-repository preservation requirements and the strict-schema/permissive-parser distinction give the review a concrete contribution beyond retelling component papers. That contribution is an inspectable synthesis and compatibility analysis. Merely naming the obligations a “contract” would not constitute a new algorithm, and the manuscript appropriately disclaims that interpretation.

Revision is needed to make several central technical comparisons and evidence objects fully inspectable. In particular, the published model comparison uses different prompting procedures; the current classifier consumes the word bank through a rule not specified here; and the evolving working tree is not identified precisely enough to reproduce the implementation analysis. These problems can be addressed through text and recovery of existing artifacts. I do not consider a new integrated experiment essential for publication as a narrowly framed critical Review. It would be essential to promote the work to a validated integrated-method claim.

## B. Core criteria

- **Technical steps logical and sufficiently detailed: PARTIALLY.** Branch roles, field preservation, category-to-strategy routing, typed output, review and export selection form a coherent dependency chain. However, model-specific extraction prompting and the latest classifier's exact word-bank handling are missing from the technical account (R2-F1, R2-F2).
- **Reproducibility: PARTIALLY.** Historical Patty is pinned, production versus validation Pydantic versions are distinguished, and the export-analysis denominator is explicit. The latest implementation is only a base commit plus mutable changes, and the structural supplement is a protocol rather than an executable reproduction package (R2-F3, R2-F4). Complete end-to-end reproduction is expressly not established.
- **Utility to others: YES.** The paper identifies concrete failure boundaries relevant to educational document processing: silent field dropping, incomplete image mappings, source-sensitive punctuation, omitted exports and ungated approval. These lessons apply beyond MALIN without requiring universal superiority claims.
- **Distinct contribution: YES, as a critical Review.** The publication/source/interface separation, compatibility requirements and qualified analysis of real exported structures form a distinct synthesis. **NO** new extraction algorithm, demonstrated converter or validated accessible-use result is established; this negative assessment does not negate the review contribution.
- **Article-type fit: UNCERTAIN.** The manuscript expressly calls itself a methodological review and substantially performs critical prior-art synthesis. Its stand-alone “Method validation” section and original finite-cohort checking also resemble method reporting. The verified Review template excludes separate Materials & Methods/Results sections, but does not settle the journal's treatment of this precise hybrid structure or LaTeX equivalence. Authors should confirm Review fit and present structural verification as evidence within that scope, rather than silently change category or assume acceptance of the current arrangement.

## C. Section grades

- Title and abstract: **ACCEPTABLE** — scope and negative boundaries are unusually clear; the title's broad extraction-to-adaptation trajectory is qualified in the abstract.
- Highlights: **ACCEPTABLE** — useful dependencies, without headline performance inflation.
- Graphical abstract: **ACCEPTABLE** — dashed handoff and caption distinguish unverified integration; the human-review line is explicitly a requirement.
- Background: **VERY GOOD** — clearly explains why exact pedagogical content matters and avoids deriving intervention effectiveness from contextual studies.
- Methods / review procedure: **NEEDS IMPROVEMENT** — technical input rules and implementation identity need the revisions below; targeted rather than systematic selection is disclosed.
- Architecture: **VERY GOOD** — historical versus latest paths and storage/execution boundaries are clear. Figure 1 is expressly a publication reconstruction, not a code diagram of the current tree.
- Validation: **NEEDS IMPROVEMENT** — careful scope, but model-specific procedures and a more reproducible structural-analysis record are needed.
- Tables and figures: **ACCEPTABLE** — source units and noncomparability across Table 4 rows are clearly stated; Table 5 needs its prompting-protocol qualification.
- Discussion: **VERY GOOD** — distinguishes fidelity, review effort and actual learner use; avoids claiming that schema acceptance certifies accessibility.
- Conclusion: **ACCEPTABLE** — accurately limits the evidence and does not imply successful interchange.
- References and availability: **NEEDS IMPROVEMENT** — historical source is well identified, whereas the latest tree and executable verification artifacts remain underidentified. This is not a finding that all bibliography entries are wrong or unavailable.

## D. Numbered issues

### R2-F1 — MAJOR — Evidence gap: the within-study VLM comparison omits different prompting procedures

**Location:** pp. 5–6, §2.4.1, paragraph beginning “A VLM receives”; p. 14, §3.2 and Table 5/caption.

**Evidence:** Primary DB&IS PDF physical p. 9, §3, paragraph beginning “The prompting strategy depends…” says Gemini uses a single multimodal request, while local Llama/Qwen use two sequential requests: textual/semantic extraction first, visual crop association second, followed by deterministic merging. The reviewed account presents the common branches and compares configurations but does not report this procedural distinction.

**Problem:** This is a material part of the extraction method, not simply an omitted hardware setting. Table 5 can otherwise be read as changing only the VLM, although request decomposition and merging also change. The manuscript's existing term “configuration” and caveat about missing branch ablations are helpful but do not reveal this known difference.

**Action:** Describe the single-step versus two-step paths and label Table 5 as a comparison of the source's complete model-and-prompt configurations. State that its ranking does not isolate model architecture or multimodal capability under identical prompting. Do not invent an equalized comparison.

**Resolution criterion:** A reader can identify the number and function of requests and the merge step for each compared model family using this review; the text does not attribute the difference solely to model choice. Existing source verification and text are sufficient; no new experiment is required for the Review.

### R2-F2 — MAJOR — Evidence gap: the latest classifier input contract does not specify word-bank handling

**Location:** p. 8, §2.4.3 “Handoff to the next stage”; p. 9, §2.5.2 and “Implemented classifier inputs and routing”; p. 12, Table 3, Exercise fields and Classification rows.

**Evidence:** Latest `classification/src/exercise_classifier.py`, function `exercise_inputs`, joins nonempty `instruction`, `hint`, `example` with spaces for input one, and joins `properties.labels` followed by `statement` with newline separators for input two. `classify_extractions.py::classify_file` copies original JSON fields and appends `classification`. Historical `backend/patty/extraction/submission.py` joins `consignes`, `conseil`, `exemple` with newlines; it places `enonce` alone in `statement_text`, while `references` and `autre` enter adaptation `full_text`. Historical `classification/submission.py` uses those two stored text inputs.

**Problem:** The review identifies preservation of labels/word banks as important, but only states that latest JSON gains a label and that Patty takes two text inputs. Its nearby unqualified “statement forms the other” rule is accurate for Patty, not for the latest classifier's word-bank-prefixed statement. The distinction changes what evidence reaches the classifier and how a proposed handoff must be evaluated.

**Action:** Explicitly label the historical routing paragraph as Patty, add the latest two-input construction including word-bank order and separators, and retain the distinction between derived classifier text and original structured fields. State that the latest `classification` value is not automatically an imported Patty decision.

**Resolution criterion:** A reader can reconstruct both input pairs from one synthetic exercise containing a word bank, hint and reference; the two implementations and any proposed mapping remain distinguishable. A text specification or harmless synthetic illustration suffices.

### R2-F3 — MAJOR — Evidence gap: source-level claims about the latest tree lack an immutable evidence identity

**Location:** p. 6, §2.4.3 opening paragraph; p. 19, §4.4; p. 20, Data and code availability; supplementary reproduction specification.

**Evidence:** Manuscript gives base `c3bfe81` and correctly admits modified/untracked files. Direct read-only checks confirmed full base SHA `c3bfe81fdc15d9d22d46312f69da03ebf08763cf`, modified extraction/orchestration-related tracked files and untracked classifier, orchestration and service files. The structural supplement pins Patty/schema/model objects, but does not identify this latest code snapshot.

**Problem:** Checking out that base cannot reproduce the latest mechanisms being reviewed, including orchestration and classification. Honest disclosure of mutability prevents a false release claim but does not permit another investigator to determine whether they are inspecting the same evidence. These mechanisms support the review's own contribution, not merely background software context.

**Action:** Preserve the inspected non-secret source snapshot or a permitted patch plus all relevant untracked source files, with date, full base SHA and a path/hash manifest. Cite its access location or controlled-access process in the paper/supplement. Do not capture credentials, copyrighted inputs or generated private data. If preservation is impossible, explicitly make these observations dated and nonreproducible and reduce any stronger reproducibility implication.

**Resolution criterion:** An authorized reader can recover the same source bytes for each latest-tree mechanism asserted, or can clearly see which assertions remain unrecoverable observations. Existing artifact recovery is sufficient; no fresh model run is needed.

### R2-F4 — MAJOR — Evidence gap: the new structural-verification result has a prose protocol but no exact executable analysis record

**Location:** p. 15, §3.4, protocol paragraph and Table 6; p. 20, availability statement; `supplementary/MALIN_reproduction_specification.md`, Reference objects and Finite-cohort procedure.

**Evidence:** The supplement gives versions, schema hash, model-block hash and expected counts. It instructs bounded ZIP recursion and canonical JSON deduplication but supplies no actual recursion bound, canonicalization expression, validator invocation, isolation wrapper or per-body result manifest. Its model-source reference names `patty_json_to_html.py` markers without giving the exact containing path; the historical `backend/patty/adaptation/adapted.py` actually contains those markers, and a separate generated file also exists.

**Problem:** This is the manuscript's own finite-cohort result. Count expectations are not executable methods. Canonicalization/namespace identity and model-block extraction are sufficiently consequential that two reasonable implementations could process different units or wrappers. Original inputs may legitimately remain restricted, but the non-content analysis procedure need not remain implicit.

**Action:** Recover and provide the actual bounded inspection/validation script or an exact executable equivalent, its hash, explicit identity rules and model-block extraction/import setup. Provide a permitted content-free or controlled-access per-body ledger linking identity to version and each validation outcome, with errors classified rather than interpreted as failed adaptations. Specify the exact source path and markers used. Keep the stated nonproduction environment distinction.

**Resolution criterion:** Given permitted archived inputs and the pinned historical source, a second reader can deterministically derive the 278 identities and 225/278 outcomes without guessing implementation details. This requests recovery/documentation of existing analysis; it does not require regenerating adaptations, changing the cohort or running new educational experiments.

### R2-F5 — MINOR — Evidence gap: headline extraction measures remain named rather than operationally defined

**Location:** p. 1 abstract; p. 14 Table 5 and final §3.2 paragraph.

**Evidence:** DB&IS physical p. 12 describes textual fidelity as syntax-sensitive content F1 and image recall as bounding-box alignment for spatial traceability, but does not supply full matching/tokenization rules there. The review correctly says matching and normalization code is required for comparison. Its Table 5 nevertheless does not distinguish whether “image recall” denotes detector localization, exercise association or a combined test.

**Problem:** A reader may associate the 0.978 image value with the crop-existence predicate discussed in §2.4, although those are different checks. The incompletely specified source metric is an uncertainty, not grounds to declare the reported number false.

**Action:** Add a compact metric definition/boundary note: source-reported image recall concerns spatial alignment, while crop existence and correct exercise ownership are separate; precise threshold/matching rules are not recoverable from the inspected description. Similarly identify content F1 as source-defined, not whole-exercise exact match. Recover scoring code if already available; otherwise retain explicit unresolved definitions.

**Resolution criterion:** None of the three different image checks is substituted for another, and the abstract's F1 cannot be read as 89.7% wholly correct exercises. No new scoring experiment is required unless an independently recomputed result is claimed.

## E. Independent recommendation

**ACCEPT WITH TEXT REVISION**, for the stated critical-Review contribution, with the major issues above resolved through accurate procedural descriptions and recovery of existing verification artifacts. This is a simulated independent recommendation, not an official editorial verdict or a prediction of journal acceptance.

I found no established fatal technical contradiction requiring rejection of that scoped review. The unavailable matched extraction-to-adaptation trace, renderer validation and learner evaluation prohibit stronger implementation/effectiveness claims; they do not automatically invalidate a review that expressly withholds those claims. If the authors choose to claim a validated integrated method, essential new evidence would be needed and this recommendation would no longer apply under the legacy simulated categories.

## F. Three principal risks

1. Readers infer a controlled VLM comparison or one frozen processing system from evidence that combines different prompting protocols and software generations.
2. The review's own technical contribution cannot be independently reconstructed because the latest source and structural-analysis execution record are not recoverable.
3. Schema/parser success is taken as field preservation, renderability or accessibility, especially for word banks and image assets. The current caveats substantially mitigate this risk and must remain prominent.

## G. Actions by evidence class

**Text revisions:** Describe model-specific prompting; give separate latest and historical classifier input rules; distinguish crop-file existence, spatial recall and ownership; keep component results separate from integration and learner outcomes. Clarify the status of the article's critical Review structure with the journal-facing template requirements.

**Existing verification / artifact recovery:** Freeze or hash the actual latest non-secret source; recover the original structural-analysis script, exact model-block extraction procedure and permissible result ledger; recover exact scoring definitions if already available. These are documentation/recovery tasks, not demands for new model inference.

**New evidence, conditional on stronger claims:** A matched source-to-extraction-to-category-to-strategy-to-body-to-render trace would establish an implemented bridge; field-preservation and image-ownership comparisons would assess its fidelity. Controlled correction-effort and intended-user studies would address utility and accessibility effectiveness. None should be invented, and none is required merely to retain the present critical-Review scope.

**Author decisions:** Confirm Review-category fit and source/artifact access terms; decide which evidence can be shared openly versus through authorized access; retain the distinction between the published evaluated configuration and the inspected working tree. Do not describe renamed contracts as algorithmic novelty or treat the structural cohort as a representative performance benchmark.

**Concise conclusion:** Strong, appropriately bounded technical synthesis; revise the prompting comparison, classifier input contract and reproducibility artifacts. The manuscript supports a critical Review, not a validated integrated accessibility pipeline.
