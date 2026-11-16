# Independent MethodsX scientific review

**Review date:** 15 November 2026 (Europe/Paris client date).  
**Reviewer:** `/root/methodsx_scientific_reviewer`, a separately executed Codex reviewer agent. This is an independent agent context within the same AI-assisted workflow, not external human peer review, editorial endorsement or an acceptance prediction. No additional reviewer was launched by this reviewer.  
**Scope:** originality, methodological contribution, continuous pipeline narration, validation and reproducibility. Report only; no manuscript edits, compilation, experiments, repository-wide rereading or new literature searches were performed. No revision/review cycle was completed in this session.

## 1. Exact manuscript reviewed and checks

Reviewed `MALIN_Journal.pdf`, **23 pages, 506,937 bytes**, SHA-256:

`21eaf04e998486d13f69fe02603de7e70be89b25fcab5afb94addeeae443aef4`

Read all 23 pages as extracted directly from this PDF. The complete direct extraction was checked against `build/qa/manuscript_text.txt` and matched exactly. Existing rendered pages 11 and 14 were additionally inspected visually to verify the architecture caption and results tables. Page references below refer to this PDF's printed page numbers, which coincide with physical PDF page numbers. They do not refer to pages in the supplied publications unless explicitly identified as source locators.

Read `main.tex` and its active section order, the current Git status/diff, the remaining-work file and revision report. `sections/evolution.tex` is inactive and was not treated as current manuscript content. The root-level `main.pdf` is an older, larger artifact and was not the review target. Existing source audits and numerical/source records were reused; their claims were not independently re-executed in this review.

**Overall recommendation: substantial scientific revision before submission.** The text is careful about evidence boundaries, but a distinct reusable methodological contribution and its evidence have not yet been established sufficiently for a Method article. The provisional Review framing remains a possible direction requiring author/editorial assessment; it is not made adequate merely by the absence of integrated experiments. A separate, immediately actionable problem is that the current PDF's numbered citations and some figure references do not match its bibliography and figure captions. Successful compilation has therefore not produced reliable scientific traceability.

## 2. Work already completed versus partial or outstanding

| Area | Existing completed work that should be reused | Actual boundary / remaining work |
|---|---|---|
| Documentary corpus | Inventory, page-resolved extraction/coverage, literature matrix, source/claim ledgers and technical-results notes for 28 PDFs/556 pages exist. Current quality report records unchanged original-file hashes. | These are prior audit artifacts, not a new independent reassessment of every PDF. Numerical reconciliation is partial and author-dependent questions remain. |
| Patty | `PLATFORM_CODE_EVIDENCE.md` records 42 pinned source locators at `9bc8e7eaa673d884602ace49f1d1cdd4333c34c8`; architecture, capabilities, workflow and reproduction notes exist. | Historical code audit, not a certification of the current service. Missing current release/build linkage, assets, redistribution terms and complete execution remain material. |
| Offline check | `analysis/patty_offline_check.json` records actual isolated deterministic extraction/adaptation parser checks, including empty/malformed cases and five versus three image references. | No detector, classifier, provider, database, renderer or Cypress execution. Pydantic in the check differs from the pinned production version. Do not expand the claim into application or quality validation. |
| Latest extraction | `LATEST_EXTRACTION_CODE_AUDIT.md`, the 11-file hash manifest and cross-repository matrix document the bounded working-tree audit and its differences from the paper. | This report largely repeats the manuscript section; it is not the originally requested comprehensive line-resolved, release-frozen audit. Untracked/local files extend HEAD `c3bfe81...`; direct Patty bridge is unverified. |
| Current manuscript changes | Active historical section removed; source preparation and latest implementation added; AD2AT/unused description references pruned; risky textbook-derived panels removed; dashed handoff shown in graphical abstract. | Current text still mixes published design, latest code, historical Patty and interface evidence over several separate passes. Final source-consistent narration remains incomplete. |
| MethodsX study | Nine full-text XML records archived and structurally counted; CSV and provisional narrative guide exist. Prior official guideline/template records are retained. | PDF page counts, full per-paper methodological assessments, benchmark-derived validation/reproducibility lessons and completed current compliance assessment are not established. No verified community sample. XML `research-article` does not itself resolve the journal's editorial submission category. |
| Literature and originality | Focused bibliography now has 23 entries; contribution and technical audits provide useful prior-work boundaries. | Publication-overlap matrix, updated relevance ledger and DigiCPA assessment remain unfinished. Older October/9-November notes contain superseded scope/figure/reference counts. |
| PDF QA | Current check reports 23 pages rendered, no overfull boxes, no missing citation keys or undefined-reference warnings. | These checks miss incorrect resolved citation numbers and stale figure references in the PDF (C1 below). Build success cannot be reused as proof of citation correctness. |
| Reviews | This separate scientific reviewer has now actually read the current manuscript. | Earlier interrupted agents did not complete the requested five reviews. This report is one review only; no consensus, reviewer score trajectory or iterative acceptance is claimed. |

Git already contains substantial uncommitted manuscript/figure/PDF changes plus untracked audit and section files. Preserve this state and the existing `build/revision_2026-11-15/cycle0` snapshot. No request to reset, commit or regenerate follows from this review.

## 3. Strengths to preserve

1. The exercise is a coherent processing and evaluation unit. Sections 2.3–2.6 explain why instruction, operands, examples, hints and image relationships matter downstream, rather than reducing accessibility to text extraction.
2. The text distinguishes published experiments, inspected code, visible interface controls and unverified current deployment. Sections 2.7 and 2.8.1 explicitly resist treating the two repositories as one tested release.
3. Tables 4–5 do not combine heterogeneous task scores into an invented MALIN success rate. Section 2.9 explicitly rejects that inference and does not turn the announced 918-exercise evaluation into a completed experiment.
4. The approval/export distinction and omitted-output behavior are scientifically useful implementation findings. They expose why a valid download cannot establish accepted coverage or human approval.
5. Pedagogical fidelity, answer leakage, protected errors/blanks and contextual image roles are substantive requirements. These give the account a stronger purpose than a software inventory alone.

## 4. Prioritized critical findings

### C1 — CRITICAL: the compiled PDF's citations and cross-references are semantically inconsistent

**Locations:** p.4 §2.2.1–2.2.3; p.5 §2.3; p.9 §2.6.2; p.10 §2.8.2; p.11 Fig.2 caption; pp.14–15 Table 4 and §2.9.3; p.16 §2.9.4; bibliography pp.20–23. Source: `references.bib`, `sections/literature.tex`, `preparation.tex`, `components.tex`, `workflow.tex`, `evaluation.tex`, and build/reference artifacts.

This is an observed PDF defect, not a speculation about the scientific references themselves. For example:

- p.4 attributes PubLayNet/DocBank/DocLayNet to **[15–17]**, but the current bibliography lists those works as **[13], [14], [15]**; current [16] is M6Doc and [17] is LayoutLMv3.
- p.5 attributes earlier MALIN visual extraction to **[13,14]**, which now resolve to PubLayNet/DocBank; the intended MALIN INFORSID/ICALT works are bibliography **[21,22]**.
- p.14 Table 4 cites 2025 visual elements as **[13]** and image roles as **[22]**; the bibliography identifies those as PubLayNet and ICALT, not the intended INFORSID and Yadav papers.
- p.15 the ICALT precision/recall/F1 discrepancy is attached to **[14]**, now DocBank, while image-role counts are attached to **[22]**, now ICALT.
- p.16 the single-case accessibility abstract is cited as **[24]**, although the bibliography ends at **[23]**.
- p.10 says **Figure 3** describes architecture, but the architecture is captioned **Figure 2** on p.11. That caption says the native-text channel is in **Fig.2**, which points back to itself; the hybrid extraction diagram is **Figure 1** on p.7.

**Action:** next session repair the build's source/reference resolution and regenerate a consistent PDF. Inspect root/build `.aux`/`.bbl` precedence rather than manually replacing citation numbers in prose. Then audit the actual final PDF numbers against bibliography identities and figure labels. The existing `missing_keys=[]`/`undefined=false` checks are insufficient.

**Evidence needed:** none beyond current source/build artifacts. **Acceptance criterion:** every scientific citation and figure reference in the regenerated PDF resolves to the intended source/object; explicitly verify the examples above and sample the entire result table. This repair is first priority because later readers otherwise assess claims against the wrong publications.

### C2 — CRITICAL for a Method submission: the distinct methodological contribution is not yet demonstrated

**Locations:** p.1 abstract/article type; p.3 Background final paragraph; p.13 §2.8.7; pp.18–19 §2.10.5/Conclusion. Source: `frontmatter.tex`, `background.tex`, `workflow.tex`, `discussion.tex`, `conclusion.tex`; prior `analysis/contribution_audit.md`.

The new contribution is described as a technical/versioned account of dependencies, provenance and failure modes. The same manuscript says that it supplies neither a new algorithm nor a validated full-chain method. The current document thus has useful synthesis and implementation findings, but does not yet show what another researcher can reuse as a distinct method beyond the already published extraction, classifiers and thesis-described platform. Calling a proposed preservation contract or evaluation endpoint a new validated method would exceed the evidence.

**Action:** authors must choose and substantiate one contribution boundary. For a Method submission, specify exactly what reproducible process, interface, adaptation procedure or validation practice is added beyond the source papers, and supply demonstration/validation for that addition. For a Review submission, articulate a critical methodological question, a defensible selection/comparison procedure and a transferable synthesis extending beyond a project history. A new label alone cannot solve this issue.

**Evidence needed:** existing publications and code audits can support an overlap/contribution table now; any added integrated-method performance requires new authorized evidence. **Acceptance criterion:** a concise contribution statement has a corresponding reusable artifact and evidence, and the publication-overlap matrix identifies what is genuinely additional. Until then, do not describe the manuscript as submission-ready.

### C3 — CRITICAL for a complete-method claim: no verified full exercise trace supports the latest-extraction-to-adaptation pathway

**Locations:** p.2 graphical abstract; pp.9–10 §2.7; p.13 §2.8.6; pp.15–16 §2.9.4. Source: `latest_implementation.tex`, `workflow.tex`, `evaluation.tex`; `CROSS_REPOSITORY_INTEGRATION.csv`.

The handoff is honestly marked unverified, but it is also the transition needed to make the latest extraction the beginning of one executed method. No common exercise with matched source, latest extraction JSON, crop ownership, classification decision, strategy revision, adapted JSON and HTML is available. The old published pair and separate dummy outputs cannot be joined to manufacture such a trace. This is a genuine evidence gap, not an instruction to implement a missing bridge during editing.

**Action:** obtain a legally reusable, versioned matched trace if one exists; otherwise retain a clearly defined conceptual workflow and two inspected implementation paths. State exactly where actual execution ends for each path. Distinguish demonstration from validation: one matched example would demonstrate a path, not establish accuracy or accessibility benefit.

**Evidence needed:** author-provided permitted artifacts/current interfaces, or a separately authorized execution. **Acceptance criterion:** no figure, title, abstract or result implies verified execution across the missing transition; any claimed complete path has a matched provenance record.

## 5. Major findings

### M1 — MAJOR: the reusable interface contract is still a requirements list

**Locations:** p.5 §2.3; p.8 §2.5.2; pp.9–10 §2.7; p.12 Tables 2–3. Source: `preparation.tex`, `components.tex`, `latest_implementation.tex`, `workflow.tex`.

The latest route includes word-bank labels in classifier statement input; historical Patty uses French fields and its own assembly. The published 32-class ensemble, code's 29 route names, UI vocabulary and category-specific settings are not a common versioned contract. Tables 2–3 explain historical operations but not how a reader preserves labels, styles, crop identities and overrides across versions.

**Action:** add an explicit field/identifier/asset mapping and label-to-strategy provenance specification, with implemented versus proposed rows. Explain unsupported/multi-operation classes and missing settings without inventing automatic fallback. **Available evidence:** existing audits and manifests support documenting both sides; the actual cross-repository conversion remains unverified. **Acceptance criterion:** a reader can determine exactly what is accepted, preserved, transformed or unsupported at each boundary, including whether a predicted class is consumed or recomputed.

### M2 — MAJOR: published design, current working files and historical implementation interrupt the single forward narrative

**Locations:** §2.4 pp.5–7; §2.5 pp.6–8; §2.6 pp.8–9; §2.7 pp.9–10; §2.8.3 pp.11–12; Conclusion p.19.

The reader first follows published hybrid extraction and classifiers into adaptation, then returns to a materially different extraction working tree, then replays extraction/classification again inside Patty. The changes are disclosed, but the logical exercise is lost between successive versions. The conclusion still emphasizes the history of extraction despite the removal of its standalone section.

**Action:** choose a forward conceptual backbone. At each stage place a short, consistent evidence-status annotation for the published, working-tree and historical implementations; relocate detailed framework inventory where it does not restart the method. Bring the crucial current-code discrepancies adjacent to the published design, rather than revealing them after adaptation. **Acceptance criterion:** an unfamiliar reader can follow one exercise conceptually through the method and can identify the exact implementation status without reconstructing it from three distant sections. Preserve the existing truthful boundaries rather than smoothing them away.

### M3 — MAJOR: the extraction diagram describes mechanisms absent from the latest inspected route

**Locations:** pp.5–7 §2.4 and Fig.1 versus pp.9–10 §2.7. Source: `components.tex`, `figures/hybrid_extraction.tikz`, `latest_implementation.tex`.

The source-paper account includes PDFMiner, crop validation and sequence-matching style restoration. The latest working-tree account uses PyMuPDF, lacks an established crop-existence validator, and describes JSON/backslash repair rather than that alignment. The caption labels Fig.1 a published-method reconstruction, which is valuable, but the paper's overall reuse target remains ambiguous. Readers cannot execute Fig.1 simply by obtaining the latest working files.

**Action:** make the publication/implementation comparison a compact explicit concordance: mechanism, published description, inspected file, present/absent/unverified, evaluated configuration. Do not remove a published mechanism merely to make the code appear consistent, or assign the published score to the changed code. **Acceptance criterion:** each diagrammed step names its evidence/version and reproduction instructions identify which steps are actually obtainable.

### M4 — MAJOR: validation is strongest upstream and largely prospective at the contribution's endpoint

**Locations:** pp.13–16 §2.9; especially Table 5, proposed Eq.3, and bounded parser check §2.8.6 p.13.

Component results are responsibly attributed, but the dominant reusable claim concerns preserved instructional activity after adaptation. That endpoint has no measured output quality, matched denominator, pedagogical fidelity rating, functional accessibility inspection or review-effort result. The five/three dummy image counts show that schema acceptance is not completeness checking; they do not measure semantic loss. Eq.3 is a reasonable proposed endpoint but its criteria, severity rules and raters are not operationally validated.

**Action:** separate three evidence tiers clearly: previously reported component performance, newly executed parser verification, and prospective method validation. Specify the smallest evidence required for the selected article claim; learner-outcome studies are required for learner-benefit claims, not automatically for every technical MethodsX contribution. Do not present a long future-work protocol as a substitute for performed validation. **Acceptance criterion:** each contribution maps to actual evidence, and any missing core validation remains an explicit submission blocker rather than a positive result.

### M5 — MAJOR: numerical definitions and unresolved reporting discrepancies limit reusability

**Locations:** Table 5/Eq.2 pp.14–15; §2.9.3 p.15; `analysis/technical_results.md`.

“JSON structure”, “labels score”, content-text F1, image recall and the composite depend on matching and normalization rules not reproduced sufficiently in the main account. The composite cannot be reconstructed exactly from printed rounded values. Other source discrepancies are accurately flagged, but the requested full reconciliation report remains incomplete. A correction cannot be inferred merely by recomputing one harmonic mean under an assumed aggregation.

**Action:** provide source-specific metric definitions, denominators, matching and normalization conventions; distinguish arithmetic checks from corrected experimental results. Obtain original predictions/aggregation details only where needed. Retain neutral wording for unresolved source reporting and avoid headline improvement claims based on those values. **Acceptance criterion:** an independent reader can reproduce any derived value claimed here, and every unresolvable source value remains clearly reported rather than silently corrected or pooled.

### M6 — MAJOR: reproduction instructions lack a frozen, accessible artifact set for either the latest method or current service

**Locations:** pp.9–10 §2.7; p.13 §2.8.7; p.18 §2.10.4; pp.19–20 Data and code availability. Evidence: `PLATFORM_REPRODUCIBILITY.md`, `LATEST_EXTRACTION_CODE_AUDIT.md`, 11-file manifest.

The pinned Patty locators are useful but unavailable remotely according to the audit, and license/weights/prompts/configuration remain unverified. Eleven working-file hashes identify inspected content but cannot reconstruct the extraction tree or its dependencies. The current availability statement names older repositories and Patty without clearly naming the latest extraction repository and audit/manifest. The offline check used a different Pydantic version and did not run the application.

**Action:** define a bounded reproduction package with permitted access conditions, exact source revision or author archive, lockfiles, assets/checkpoint digests, prompt/schema versions, approved miniature inputs and expected outputs. Document what can be reproduced now versus conditionally. Update availability to match the actual manuscript. **Acceptance criterion:** another authorized researcher can obtain the declared artifacts and repeat the claimed bounded check; full reproduction is claimed only after a complete permitted run. This requires author access/licensing decisions, not a new expensive repository audit.

### M7 — MAJOR: human supervision is described as available controls rather than an operational acceptance procedure

**Locations:** p.2 graphical abstract; p.5 preservation contract; pp.11–13 §§2.8.4–2.8.5; pp.16–17 fidelity discussion.

The code records approval yet export does not enforce it, and an unsuccessful selected output may be omitted. The text states this honestly, but the methodological description does not define who checks completeness, which errors block release, how overrides are recorded, or how expected versus delivered exercises are reconciled. Therefore “human-supervised” should not imply every delivered item was reviewed or approved.

**Action:** specify a proposed operator release procedure separately from current software enforcement: required source/output checks, omission ledger, correction history and explicit approval evidence. A software gate is not a necessary invention; an auditable manual procedure can be described if it is actually established. **Acceptance criterion:** a reader can distinguish preview, correction, approval and delivery, and knows which of those actions was actually recorded for a reported result.

### M8 — MAJOR: Review fit and publication overlap remain under-argued

**Locations:** p.1 article type; p.3 §2.1; pp.4–5 §2.2; p.18 §2.10.5. Evidence: partial MethodsX benchmark, `analysis/journal_suitability.md`, historical contribution audit.

The supplied corpus is project-centered and the external comparison primarily concerns generic parsing rather than the entire methodological transformation. A focused narrative review need not pretend to be systematic, but it still needs transparent scope and a transferable critical comparison. The nine XML structural records are not a completed published-paper style study and cannot establish acceptance precedent. No current publication-overlap matrix establishes that the new synthesis is substantively distinct from the thesis's integration account.

**Action:** first complete a concise overlap/contribution table using the existing sources. Clarify why each comparative literature cluster informs a specific stage or methodological choice. Assess DigiCPA only as independently relevant work if its verified contents help the comparison; inclusion is permitted, not mandatory. Do not restart a broad literature search or cite unrelated work to increase count. **Acceptance criterion:** chosen article type is justified by the actual contribution, selected evidence and comparison, with transparent prior publication overlap and no invented novelty.

### M9 — MAJOR: stale declarations and companion statements contradict the revised artifact

**Locations:** p.20 AI declaration; p.2 Table 1; p.3 §2.1; p.19 Conclusion/availability; historical status/contribution documents.

The AI declaration still says reproduced screenshots and exercise panels appear with captioned licences, although no such panels remain in this current PDF. Table 1 resources and §2.1 audit description do not fully reflect the newly added extraction working tree. Older companion reports describe 24 pages, earlier reference counts and retained panels; their historical heading mitigates but does not remove the risk of reuse as current evidence. Conclusion grammar also reflects mechanical pruning (“Illustration-role prediction address…”).

**Action:** in the revision session synchronize declarations, specifications, evidence-scope statement and current-status summary with the final included assets and sources. Preserve dated historical notes rather than silently treating them as current. Keep human authorship/ethics/funding/interest approvals visibly pending until supplied. **Acceptance criterion:** no declaration claims an artifact or validation absent from the final version, and readers can identify current versus historical reports without ambiguity.

## 6. Recommended next-session order and stopping conditions

1. **Fix C1 first**, without changing scientific scores: reliable citation and figure-number resolution is prerequisite to assessing the revised article. Verify the actual PDF after rebuilding.
2. **Resolve the contribution/article-type decision (C2)** using an overlap table and the evidence already available. Obtain author decisions where necessary. Do not solve novelty by adjectives or by relabeling the draft.
3. **Specify the forward workflow and interfaces (C3, M1–M3)**, preserving the separate publication, working-tree, historical-code and deployed-interface evidence. Do not silently implement a bridge.
4. **Align claims with performed validation (M4–M5)**. Decide which smallest missing evidence blocks the actual claim. Document unavailable results instead of manufacturing an end-to-end score.
5. **Make the bounded reproduction and human-review procedures concrete (M6–M7)**, then synchronize declarations and current-status notes (M9).
6. **Complete the focused editorial/overlap work (M8)** before any eventual submission decision. Remaining independent specialist reviews can follow the author's requested later-session sequence.

If a required release, matched trace, permission or author-confirmed metric definition cannot be obtained, stop that dependent claim at its supported evidence boundary. A clearer limitation statement improves honesty but does not by itself validate a missing central method.

## 7. Readiness conclusion and review provenance

The current manuscript is a substantial, candid working account with valuable implementation and preservation insights. It is **not ready for submission**. There is a concrete fixable traceability defect in the compiled PDF, an unresolved choice of distinct methodological contribution/article type, and an unverified latest-extraction-to-Patty transition. Historical implementation and upstream experiments deserve credit, but they do not establish full-chain pedagogical fidelity or accessibility efficacy.

This report completes **one independently executed AI-agent scientific review of the current manuscript**. It does not complete the remaining benchmark, publication-overlap assessment, other independent reviews or iterative revision cycles. Only this report was authored in this review session; the manuscript and its evidence files were not modified.
