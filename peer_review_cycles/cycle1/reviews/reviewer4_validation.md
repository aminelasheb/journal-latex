# Independent scientific review — Reviewer 4, cycle 1

Profile: statistics, experimental validity and reproducibility. Date: 16 November 2026.

## Materials and independence

Reviewed the complete actual 23-page `MALIN_Journal.pdf`, SHA-256 `a2987bce53e5b86eee812547e853bb35d9d966bbeafe56bb9a1603a96b7d9336`, through the complete extracted text and all four contact sheets (pages 1–23). Traced the active document from `main.tex`, inspected active evaluation/front matter and figure source/citations, and checked the reference list/bibliography. Read `peer_review_cycles/policy/VERIFIED_METHODSX_CRITERIA.md`. The initial manuscript assessment preceded inspection of factual audit records. No previous reviewer reports, internal scientific conclusions or other cycle-1 reviews were read.

Subsequent targeted verification: original DB&IS 2026 PDF pp. 11–14; original ICALT 2025 PDF pp. 4–5; selected fields of `analysis/patty_export_audit/audit_results.json`; `PATTY_EXPORT_STATISTICS.csv`; `analysis/latest_extraction_file_manifest.csv`; `supplementary/MALIN_reproduction_specification.md`; the existing audit and isolated-model validation scripts; and exact bytes/model block of reference `backend/patty/adaptation/adapted.py`. No new validation run, inference, complete ZIP re-audit or repository-wide audit was performed. Hash calculation and arithmetic checks only supplement document inspection. Counts below are verification of recorded evidence, not independently regenerated experimental results.

## A. Overall assessment

This is a useful, unusually careful methodological synthesis of dependencies and failure boundaries. Its strongest scientific choices are distinguishing native text from visual recognition, source preservation from parser acceptance, and the independent extraction implementation from historical Patty. The manuscript does not treat 278 outputs as 278 successful source exercises, does not pool incompatible component metrics, and explicitly leaves learner outcomes and matched cross-repository integration unproved. Those limitations are appropriately compatible with a narrowly framed critical Review; a learner trial is not required to substantiate the structural observations.

The structural cohort is well accounted for in the available records: 556 JSON member occurrences reduce to 278 binary/canonical bodies, 36 CM1 and 242 CE2; 277 namespace/filename identities reflect the two distinct CE2 P52Ex1 bodies. Recorded strict acceptance is 31+194=225; isolated-model acceptance is 278; versions are 275 v1 and three v2. The six image-bearing bodies and absence of accompanying HTML/assets support the stated renderability boundary. These are finite-artifact counts, so a population confidence interval is neither needed nor justified.

Two areas need revision: the accompanying reproducibility specification contains a demonstrably wrong identification of a hash, and the 791-exercise comparison needs clearer reporting of which protocol details remain unknown rather than merely requesting pinning in the future. A modest, content-free executable supplement would materially improve the repeatability of the article's own structural analysis. No fatal scientific defect was established within the current Review scope.

## B. Criteria and article type

- **Technical logic/detail: PARTIALLY.** The stage mechanisms and Table 3 contracts are explicit, and pp. 15–16 separate acceptance, preservation and correctness. However, the 791-exercise metrics cannot yet be reproduced or fully interpreted from reported matching/normalization/denominator details (R4-F2).
- **Reproducibility: PARTIALLY.** Reference commit, schema hash, Python/Pydantic versions and restricted-input boundary are stated. The model-block hash is misidentified (R4-F1); the shareable supplement specifies outcomes and a conceptual procedure without a self-contained check implementation or exact canonicalization recipe (R4-F3).
- **Utility: YES.** Contract boundaries, the worked comparison of strict schema versus permissive parsing, and the distinction between source exercises and retained bodies are directly useful to implementers and evaluators. Utility here is methodological, not demonstrated accessibility benefit.
- **Distinct contribution: YES, within the stated scope.** The cross-representation preservation specification and version-qualified output analysis go beyond repeating component scores. They do not establish a new extraction algorithm, converter, production release or universal novelty.
- **Review type: YES scientifically; formal compliance UNCERTAIN.** The critical, targeted synthesis and explicit review question support a methodological Review. The verified policy records distinguish Review and Method templates and do not establish editorial acceptance of this LaTeX structure. Separate Method validation and Discussion sections may need author/editor reconciliation with the verified Review template.
- **New implemented-method type: NO on present evidence.** The missing matched converter trace and configuration concordance prevent treating the combined chain as a newly validated implemented method. This does not negate the Review contribution.

## C. Section grades

- Title: ACCEPTABLE — clear scope; accessible adaptation remains the objective rather than a proven outcome.
- Abstract: ACCEPTABLE — accurately qualifies 791 and 278 evidence; reproduction claims inherit the supplement issue.
- Highlights: ACCEPTABLE — relevant methodological observations.
- Graphical abstract: VERY GOOD — dashed unverified handoff and explicit validation requirements are informative.
- Background: ACCEPTABLE — motivates preservation without inferring efficacy from contextual research.
- Methods/review design: ACCEPTABLE — targeted selection and overlapping reports are disclosed; reproducible structural procedure needs improvement.
- Architecture/contracts: VERY GOOD — implementation/version distinctions are specific and useful.
- Validation: NEEDS IMPROVEMENT — sound boundary discipline, but R4-F1–F3 affect repeatability/interpretation.
- Tables: ACCEPTABLE — original task units and distinct denominators are visible; Table 5 needs an adjacent explicit protocol-unknown statement.
- Figures: VERY GOOD — conceptual reconstruction is distinguished from working-tree execution.
- Discussion: VERY GOOD — clustering, source restrictions, human correction and unknown integration are handled responsibly.
- Conclusion: ACCEPTABLE — proportionate to the synthesis and structural evidence.
- References/availability: NEEDS IMPROVEMENT — source references are traceable; the accompanying reproducibility artifact needs the corrections below.

## D. Findings

### R4-F1 — MAJOR — Error: model-source hash identifies the wrong object

**Location:** p. 15, §3.4 paragraph 2 (claim that the accompanying specification records schema/model-source hashes); p. 20, Data and code availability; supplementary specification, Reference objects, third bullet.

**Problem/evidence:** The supplement states that SHA-256 `79b693ad5a6c818b3898ee2094c2ef1d763b93e2c0a000c10c30e334192d1a04` identifies the isolated block between `patty_json_to_html.py` markers. It is actually the SHA-256 of the complete `adapted.py` bytes. The existing validation script sets `source_sha256=hashlib.sha256(source.read_bytes()).hexdigest()`, consistent with that full-file identity. The block produced by the script's `read_text().split(...)` recipe, then UTF-8 encoding, hashes to `561a3c3a0e14f40c24d5d0eb863d969c95007787741a8e130b5fd3e4b76667f1`. The existing loader reads the module as text, takes `text.split('# patty_json_to_html.py begin')[1].split('# patty_json_to_html.py end')[0]`, prepends imports (`from __future__ import annotations`, `from typing import Any, Iterable, Literal`, `import typing`, `import pydantic.alias_generators`), executes it in a registered `types.ModuleType('isolated_patty_adapted')`, calls `Exercise.model_rebuild(_types_namespace=m.__dict__)`, then `Exercise.model_validate(j)` without serialization/repair. The block digest above excludes those prepended imports and uses the resulting read_text-normalized string encoded as UTF-8. An independent reader following the specification would incorrectly conclude that the recovered model block was wrong.

**Required action:** Relabel the present digest as full-module SHA-256. If retaining a block digest, state the exact extraction, newline and encoding convention and supply its correct digest. Keep full-module and executed-block identities separate.

**Resolution criterion:** A reader can recover the permitted reference module, reproduce each advertised digest for its explicitly named object, and identify the model block actually loaded. Documentation/existing verification; no new experiment needed.

### R4-F2 — MAJOR — Evidence gap: 791-exercise comparison remains underdefined

**Location:** p. 6, §2.4.1 final paragraph; p. 14, §3.2 opening paragraph, Table 5 caption and final paragraph.

**Problem/evidence:** The original DB&IS PDF p. 12 supports 100 pages, five publishers, 791 manually annotated exercises and the reproduced four-model scores. It describes content F1 as syntax-sensitive and image recall as bounding-box alignment, but does not provide the precise exercise matching rule, handling of missed/spurious exercises in each denominator, tokenization/normalization, image threshold, uncertainty or native/scanned composition there. The manuscript correctly requests definitions/code for comparisons with general parsers, but does not explicitly state that these unknowns also limit interpretation of its own within-study comparison. The phrase that native content and visual inputs were evaluated together can be read as a documented shared-input protocol, although the publication does not establish every per-configuration input/configuration detail. The 791 count alone is not an independent-layout sample size, as the Discussion correctly observes.

**Required action:** Add a concise protocol-availability statement next to Table 5 distinguishing reported facts from unknowns, including scoring denominators, matching/normalization, source modality, training/test or prompt-development overlap, and exact configuration parity. Recover scoring code/configuration only if already available and permitted; otherwise mark these points as unresolved and retain scores strictly as source-reported descriptive results. Do not invent definitions or imply an independently verified ranking.

**Resolution criterion:** A reader can tell which quantities are source-reported, which protocol details were recovered, and which limit comparability/reproduction. No new experiment is necessary for a Review; new claims of controlled superiority would require further evidence.

### R4-F3 — MAJOR — Reproducibility concern: supplement is not yet sufficient to repeat the article's own structural check

**Location:** p. 15, §3.4 paragraph 2; p. 19, §4.4 paragraph 3; p. 20 availability; supplementary Finite-cohort procedure steps 2–5.

**Problem/evidence:** Restricted original inputs are openly acknowledged and are not themselves an error. However, the accompanying document says only “bounded recursion” and “canonical JSON content,” without the actual recursion/resource bounds, UTF-8/BOM/nonstandard-constant/duplicate-key policy, exact canonical serialization, or isolated model-loading/rebuild recipe. These choices exist in the inspected local scripts, including namespace+canonical-hash identity and duplicate ZIP-name selection by body hash. The scripts also contain machine-specific paths and are not identified as a deposited supplementary execution package. Expected totals alone do not specify those operations.

**Required action:** Supply a small content-free runnable validator or exact pseudocode with those choices, configuration and environment installation details. Include a synthetic fixture demonstrating duplicate ZIP names, equivalent serialized bodies, distinct content sharing a filename, ignored extra fields and v2 aliases. Identify the restricted archive/member manifests by hashes and explain how an authorized reproducer can obtain them, or state explicitly that exact cohort verification remains access-dependent. Do not redistribute protected exercise text merely to resolve this issue.

**Resolution criterion:** With permitted archives/reference source, another analyst can repeat 36/242 identity selection and all three acceptance counts without guessing implementation choices. A synthetic fixture verifies the released check's mechanics, not pedagogical performance. This is documentation/software packaging and existing-artifact recovery, not new scientific experimentation.

### R4-F4 — MINOR — Concern: rounding caveat overstates an apparent composite discrepancy

**Location:** p. 14, §3.2 final two sentences.

**Problem/evidence:** Applying Eq. 2 to the printed rows yields Gemini 0.931588, Llama 4 0.7851935, Qwen 0.773376 and Llama 3.2 0.234821. Differences from the printed global scores are all below 0.0006. Values at three-decimal precision can account for this; the data do not establish an arithmetic contradiction. The current statement is literally true but could imply a substantive unresolved inconsistency adjacent to the genuine ICALT discrepancy.

**Required action/resolution:** Say explicitly that differences are compatible with rounding and that full precision is required for exact recomputation. Preserve the heuristic-weight warning. Text correction only.

## E. Independent recommendation

**ACCEPT WITH TEXT REVISION**, using the requested legacy simulated categories, not an actual journal decision. This includes correcting and making concrete the accompanying reproduction documentation. I do not require new learner experiments, an invented source denominator, or a completed cross-repository integration to support this narrowly framed Review. If authors instead claim a validated new end-to-end method, the present recommendation would not cover that changed scope.

## F. Three principal risks

1. An irreproducible or misidentified supplement undermines the article's most concrete new numerical observation (structural acceptance), despite internally consistent counts.
2. The 791-exercise headline can look more controlled/reproducible than the accessible protocol establishes.
3. Readers may transfer parser acceptance to source fidelity, rendering or accessibility; the manuscript already counters this well and should retain those boundaries during shortening/template conversion.

## G. Correction routes

- **Text:** R4-F2 explicit unknowns and source-reported status; R4-F4 rounding qualification.
- **Existing verification/documentation:** R4-F1 object/hash correction; R4-F3 exact algorithm, environment and content-free validator packaging.
- **Artifact recovery:** Authorized archive/member manifests and scoring/configuration artifacts if they exist. Input rights and release provenance remain externally dependent; do not claim recovery is guaranteed.
- **New experiments:** None essential for the current structural/synthesis claims. Rendering, field retention, correction effort, learner outcomes and matched integration require their own evidence only if promoted to demonstrated outcomes.
- **Author decisions:** Confirm Review category/template handling and what supplementary code/manifests may lawfully be shared. Publicly reproducible regeneration of historical adaptations remains irreducibly blocked by missing generation/source/review provenance; the current Review can handle that by maintaining its explicit limits.

