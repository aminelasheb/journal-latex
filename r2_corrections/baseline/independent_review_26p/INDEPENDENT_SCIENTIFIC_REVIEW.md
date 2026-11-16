# Independent scientific review — new MethodsX Review submission

**Manuscript:** *MALIN: Preserving Textbook Exercises across Extraction, Classification and Review-Enabled Adaptation*  
**Recommendation: Major Revision.**  
**Review date:** 16 November 2026

This is an independent AI scientific review, not an official MethodsX decision or a human peer review. I assessed the submitted work afresh as a targeted methodological **Review**, without consulting previous reviews, decisions, response letters or revision assessments. Page references below are the PDF's physical pages, which coincide with its displayed pagination.

## Overall scientific assessment

The paper addresses a substantive methodological problem: technical acceptance of a representation does not establish preservation of an educational task. Its strongest contribution is the separation of source recovery, instructional roles, interface compatibility, provenance, rendering and pedagogical equivalence. The distinctions between the published hybrid extractor, the latest selected working tree, historical Patty and observed exports are unusually careful. The manuscript does not misrepresent component scores as whole-chain accessibility accuracy.

The central weakness is that the proposed transferable framework is more clearly articulated as obligations than operationalized as a reusable comparative procedure. The external-method comparison establishes relevant scope differences but yields relatively few concrete selection decisions. The new executable example usefully demonstrates silent defaulting and information loss, yet its integrity boundary requires more precise treatment. Supplementary reproducibility remains conditional: hashes establish identity, but the locally prepared package is not yet a durable, independently obtainable research object, and its structural checker reuses cached strict-schema results.

These are remediable issues. I do not require a production integration experiment or a learner trial to support the paper's explicitly bounded structural findings. Acceptance would, however, be premature before the framework's operating rules, executable preservation scope and reproducibility pathway are made concrete.

## Contribution, novelty and transferability

The extraction algorithms, classifiers and adaptation platform are previously reported. Neither native-text anchoring, typed JSON, sidecars, expert review nor round-trip conversion is independently novel here. The worthwhile originality is their exercise-specific synthesis: protected characters can themselves be the learning target; word-bank structure can disappear despite parser acceptance; image existence differs from ownership; and recorded approval differs from enforced release.

This can transfer beyond MALIN because document-to-interaction systems share these boundaries. The native serialization collision is a persuasive small counterexample. It establishes why the original word-bank list cannot always be reconstructed from newline-joined native text. It does not establish that the exact sidecar implementation is uniquely necessary, or that preserving recoverable source fields preserves a learner's operation. The manuscript generally respects these distinctions. Stronger operational synthesis would make its contribution useful to an implementer choosing components, rather than principally to someone investigating this project.

## Major findings

### 1. Operationalize the comparison into a usable preservation procedure

**Location:** pp. 4–6, §§2.2.1–2.2.5 and Table 2; p. 13, Table 4; pp. 20–22, §§2.9.1 and 2.9.5.  
**Classification:** scientific synthesis/evidence gap, not a demonstrated factual error.

Table 2 compares architectures, task scopes and a normative accessibility standard. The text appropriately avoids ranking their scores. Nevertheless, most external-method conclusions are that exercise-level adaptation responsibilities are not reported. The S1 matrix expands the columns, but many entries remain NR and some evidence is expressly abstract/method-level. This establishes that general parsers do not answer the entire review question; it does less to show how a reader should choose and combine their complementary mechanisms.

Table 4 is valuable, but is primarily an L/H interface-concordance table. Its proposed obligations do not specify a common record, a decisive verification operation and the resulting permitted downstream claim. The assessment rubric on p. 19 addresses later evaluation, rather than fully filling this implementation-selection gap.

**Minimum correction:** add a compact decision procedure linking each preservation obligation to (a) the evidence-bearing source field/artifact, (b) candidate mechanism and conditions under which it is appropriate, (c) concrete verification and unsupported condition, and (d) claims that remain unjustified after it passes. For example, distinguish native-text anchoring from OCR recovery when no native stream exists, and crop-file validation from ownership adjudication. Give section/page or official-code locators for material comparison cells in S1, and distinguish full-method reading from abstract-level inference. Explain why the selected method families cover these decisions despite the targeted search.

No broad new benchmark is essential: the gap concerns a Review's synthesis and traceability, not comparative performance. A worked application of that procedure to the existing synthetic case would suffice to show its use.

### 2. The envelope check does not verify consistency of all native mapped content

**Location:** p. 9, §2.4.3, “Isolated preservation procedure”; pp. 16–17, §2.8.4, especially the round-trip and changed-target-text arguments; p. 22, Conclusion.  
**Classification:** demonstrated prototype limitation with a claim-boundary/evidence gap.

I reproduced all 24 assertions using the actual frozen model and consumer function. The positive result is sound for the supplied fixture and mutations. However, `reverse()` reconstructs labels exclusively from `sidecar.labels` and never reads native `properties.autre`. In an additional deterministic check, replacing the native word-bank text with `WRONG WORD BANK` still returned a source object exactly equal to the original. Historical adaptation full-text assembly consumes `autre`, so this divergence can affect the downstream text while the envelope round-trip passes.

A second check added `\\image{missing}` to the allowed labels list. Conversion accepted it without requiring an asset mapping: reference scanning explicitly excludes labels. This does not prove incorrect behavior in the exercised fixture, but shows that “asset-manifest errors” rejection only covers the scanned scalar fields. The accepted input vocabulary is wider than that verification domain.

These observations do not invalidate the collision demonstration or initial field equality. They show that source recoverability and native-payload consistency are separate obligations, just as model acceptance and preservation are separate elsewhere in the paper.

**Minimum correction:** either enforce consistency between `autre` and the declared sidecar word bank on reverse/verification, and scan or explicitly disallow image markers in every accepted source field; or narrow the stated contract to identify these unchecked cases prominently. Add focused counterexample assertions for the chosen behavior. Distinguish “changed statement text detected” from integrity checking of arbitrary target text. Clarify that stored source/class/asset context is retained metadata and is not independently authenticated by the source-content digest.

These small deterministic checks are essential because they directly exercise the framework's central preservation boundary. More exercise counts or learner experiments would not resolve this issue.

### 3. Make the supporting research object independently usable and distinguish recomputation from cached agreement

**Location:** p. 3, §2.1, frozen-source paragraph; pp. 17–18, §2.8.5; p. 21, §2.9.4; p. 23, Data and code availability and supplementary declaration.  
**Classification:** reproducibility/access evidence gap; no false-public-release statement identified.

The source manifest is meaningful: all 33 selected source files matched their declared hashes in my check. All 27 release-manifest entries also matched, and the four S1/specification files matched their packaged copies. This establishes reproducible identification of the materials inspected. It does not establish future access for reviewers or readers. The package excludes the actual source and protected bodies, and its README still describes permissions and deposit as pending.

More specifically, `deep_schema_check.py` loads the pinned model and checks serialization, but copies `schema_valid` and the earlier-version acceptance flags from the cohort manifest. It does not independently recompute the 225/278 strict-schema count or reconstruct the original deduplicated cohort. The README admits this, and the reproduction specification supplies a prose recipe. The manuscript's quantitative structural analysis is consequently less directly replayable than the interface example.

**Minimum correction:** provide a stable versioned S1/S2 release or a precise, workable controlled-access procedure, with the source files obtainable at the frozen hashes and their rights status stated. Package an executable strict-schema validation step and cohort-identity verification that consume authorized archives, without relying on stored verdicts as validation inputs. Explicitly label cached fields versus recomputed outputs in the resulting report. Publicly shareable synthetic valid/invalid schema bodies can demonstrate the checker without redistributing textbook content.

Public release of protected textbooks is not required. Nor is a full deployed application release essential for this Review. The essential requirement is that the new executable claims have an attainable, documented route to independent reproduction.

## Minor findings

### 4. Complete the Review submission metadata and declarations

**Location:** p. 1, Article information; pp. 22–23, end matter.  
**Classification:** editorial/submission completeness.

The PDF contains no author/affiliation/corresponding-author information, CRediT author statement or declaration of interests. If intended as an anonymized review copy, author details may be supplied separately under the journal's workflow; the missing declarations still require a submission plan. The official Review template explicitly requests these elements. Complete them in the appropriate submission files. This is independent of scientific merit and requires no experiment.

### 5. Make validation coverage legible without treating 24 as 24 independent challenges

**Location:** p. 1, Abstract; p. 17, §2.8.4, assertion-list paragraph.  
**Classification:** reporting precision.

The manuscript truthfully calls this one exercise plus controlled mutations. Several assertions nevertheless share the same successful output: Unicode, blank preservation and statement equality are overlapping observations, while T03 checks statement equality after conversion rather than enumerating every mapped field. The round-trip provides broader equality evidence, with the limitation in finding 2. T21 checks an explicit null but does not itself compare it with an absent-key case.

Retain the count, but summarize coverage by distinct contract obligation and state which assertion checks each. Avoid implying independent experimental repetitions. Describe the optional-null assertion precisely, or add the corresponding absent-key check if maintaining that distinction as a tested result. No arbitrary quota of exercises or tests is warranted.

### 6. Preserve the distinction between published claims and independently verified results

**Location:** pp. 15–16, Tables 5–6 and Eq. 2; p. 18, §2.8.6; p. 22, Conclusion.  
**Classification:** minor evidence-reporting clarification.

Attribution is generally strong: the 0.897 content F1 is explicitly a published component result, the classifier's 32 classes are separated from the 29-name runtime route, and orchestration differences qualify the hybrid comparison. The inconsistencies in published F1 and majority baseline are reasonably bounded; the review does not pretend to repair them. Keep these qualifications near every future headline reuse of the numbers.

For the newly recomputed composite scores, provide the short arithmetic expression or supplementary calculation with inputs. For source-reported scores lacking recovered definitions or predictions, preserve “source-reported” labels and avoid converting acknowledged uncertainty into an apparently validated metric. My review did not independently re-evaluate the underlying published predictions.

## Reproducibility and validation judgment

The 278 objects are correctly described as distinct exported JSON artifacts, not 278 independently traced source exercises or successful adaptations. The manifest has 36 CM1 and 242 CE2 records, 275 v1 and three v2 bodies, 225 cached strict-schema passes and 278 cached model passes. I verified these manifest totals, not the original protected bodies. The strict/permissive distinction, field removal, duplicate filename and missing assets are scientifically informative structural observations. No accessibility, renderability, source ownership or release-quality inference follows from these counts, and the paper expressly says so.

The missing production trace is therefore an evidence ceiling, not intrinsically grounds to reject this Review. The dashed handoff and version differences prevent extrapolation to a deployed latest-extraction-to-HTML chain. A matched trace becomes essential only if that stronger claim is made. The proposed acceptance conjunction is a reasonable prospective endpoint; its unvalidated rubric and undetermined cases are adequately acknowledged.

## MethodsX Review suitability

Elsevier's official Research Elements page confirms a distinct MethodsX Review template. The supplied official v6 September 2024 template calls for critical evaluation of methodological prior art and does not impose a Method article's new end-to-end validation requirement. I independently attempted the current Guide for Authors and received HTTP 403; I therefore do not assert additional current rules from it. I impose no invented page limit. The paper's seven tables, two numbered figures and graphical abstract total ten visual elements, consistent with the consulted template's allowance.

The submission is plausibly suitable as a Review if its transferable critical synthesis and supporting evidence are completed. It should not be judged as though it claimed a newly validated deployed Method.

## Materials and checks actually completed

I read all 26 pages of the actual PDF, including equations, tables, captions, references and declarations, and visually inspected all five supplied contact sheets. The PDF SHA-256 matched `c4b0843cc38f0013eb1eb247e00d10396cce12746028cfbf23446a4bb74dab5e`; extraction with PyMuPDF confirmed every page matched the supplied text. Initial manuscript reading preceded artifact inspection. I read S1's inventory/protocol/comparison, S2's reproduction specification, README, manifests, locator report, fixture, converter, test assertions and structural-checker code; inspected the exact frozen extraction model, input-construction function, historical full-text assembly and adapted-model base; verified hashes; reran the 24 interface assertions; and ran the two focused counterexamples above. Execution outputs stayed in this review's own folder. No providers, model inference, database, exports or browser rendering were executed. No previous scientific review or editorial decision was consulted.

Policy sources: [Elsevier Research Elements](https://www.elsevier.com/researcher/author/tools-and-resources/research-elements-journals); [official MethodsX Review template](https://legacyfileshare.elsevier.com/promis_misc/MethodsX-Review-Template.docx), read through its permitted verbatim local extraction; [Guide for Authors](https://www.sciencedirect.com/journal/methodsx/publish/guide-for-authors), access unsuccessful.

## Five priority improvements and recommendation

1. Turn the responsibilities matrix into a traceable component-selection and verification procedure.
2. Resolve or explicitly bound native-word-bank/sidecar consistency and image-reference coverage.
3. Provide a durable, attainable S1/S2 access route and executable strict-schema recomputation.
4. Complete author/contribution/interest metadata and submission declarations.
5. Report checks by preservation obligation, keeping all published, cached and newly executed evidence distinct.

**Major Revision:** the paper has a defensible methodological contribution and careful limits, but its reusable procedure and independently replayable preservation evidence need completion before acceptance. The necessary work is focused analytical and deterministic verification, not an obligatory learner study or production trial.
