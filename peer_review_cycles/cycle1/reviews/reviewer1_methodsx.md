# Independent AI scientific review 1 — cycle 1

Date: 16 November 2026. Role: MethodsX fit, distinct contribution, critical methodological synthesis and reproducibility. This is an independent AI assessment, not human peer review or an official journal decision.

Reviewed output: `MALIN_Journal.pdf`, 23 physical PDF pages, SHA-256 `a2987bce53e5b86eee812547e853bb35d9d966bbeafe56bb9a1603a96b7d9336` (verified against the file). Page references below are PDF/printed manuscript pages, which coincide.

Materials read: complete manuscript text (`build/qa/manuscript_text.txt`), all four rendered contact sheets covering pages 1–23, `main.tex`, all transitively active section files (including `latest_implementation.tex`), `references.bib`, active TikZ figure sources, and `supplementary/MALIN_reproduction_specification.md`. The supplied `VERIFIED_METHODSX_CRITERIA.md` and official downloaded Review template v6 and Method template v7 (September 2024) were consulted for category and format. Inactive manuscript alternatives were not treated as submitted content. No previous reviewer reports, internal scientific conclusions or other agents’ opinions were read. No experiments, inference runs, parser reruns or manuscript edits were performed. Source-reported numerical claims were assessed as reported; this review is not an independent replication of their underlying datasets.

The complete current Guide for Authors was not available in the supplied verified policy. The official downloaded template is concrete evidence of its stated requirements, but does not prove that every historical requirement remains unchanged in November 2026, or that LaTeX equivalence is accepted.

## A. Overall assessment

This is a potentially publishable **critical methodological Review**, with a narrower and more defensible contribution than a newly validated integrated method. Its best contribution is the analysis of information preservation across incompatible versions and components: native versus regenerated text, instructional versus layout labels, predicted versus overridden classes, settings versus routing labels, schema acceptance versus field retention, and exported bodies versus approved complete outputs. Table 3, the publication/working-tree comparison and the exported-body analysis supply more than a chronology of the project. The negative findings and careful separation of evidence types are substantial strengths.

The manuscript does not claim that the 278 bodies demonstrate pedagogical correctness, or that published extraction scores establish the performance of the modified implementation. It explicitly avoids pooling unlike metrics and double-counting overlapping publications. Those choices strengthen technical credibility. The discussion of intentional spelling errors, answer leakage and image ownership gives the preservation requirements an educational rationale.

The current submission is nevertheless not ready for MethodsX. The strongest risks are an incomplete and partly hybrid template, an evidence-selection procedure that a reader cannot reconstruct, insufficiently recoverable identities for the analyzed extraction working tree and validation procedure, and a contribution framed as an interface specification whose operational content is still largely prose. These can primarily be addressed through substantial text, supplementary documentation and recovery of existing artifacts. A learner trial or a newly implemented converter is not essential to the stated narrow Review claim. If the authors choose to claim an effective integrated method instead, the evidence requirements change materially.

## B. Core criteria

1. **Technical logic — YES.** Sections 2.3–2.7 and 4 distinguish source evidence, semantic transformation, prediction, generation, rendering and approval. Sections 3.4 and 4.4 correctly separate strict schema compliance from permissive parsing and rendering. The analysis does not make educational effectiveness follow from software functionality.
2. **Technical detail — PARTIALLY.** Mechanistic detail is unusually good for the historical platform: classifier length, class count, response types, precedence among edits and adjustments, omission behavior and settings provenance are described. However, the central preservation contract has no complete field-level normative mapping or defined conformance procedure, and the analyzed modified working tree is not fully identifiable (pp. 6–9, 12–13).
3. **Reproducibility — PARTIALLY.** The Patty SHA, validator versions, cohort denominators and schema/model hashes are helpful (pp. 13, 15, 20; supplement). Protected inputs, unpublished working-tree changes, incomplete canonicalization details and unspecified source-block recovery prevent independent reproduction from the supplied publication package alone. This does not invalidate the claims, but limits verification.
4. **Usefulness — YES.** Readers integrating document parsers with accessible adaptation can use the failure boundaries, asset/provenance requirements and distinction between routing and learner needs. The usefulness would increase if the contracts became a compact, directly applicable assessment artifact rather than obligations dispersed across the narrative.
5. **Distinct contribution beyond earlier work — PARTIALLY.** Already published algorithms and performance are acknowledged as prior work (p. 19, Section 4.5). Cross-version analysis, export-structure evidence and the synthesis of preservation obligations form a distinct analytical contribution. The manuscript still needs a clearer derivation and worked application of that contribution to avoid reading as a detailed project/software account. Universal novelty is neither demonstrated nor required for a useful Review.

**Article-type suitability — UNCERTAIN in its present form.** Review is defensible: the official Review template explicitly concerns evaluation of methodological prior art through a procedural, critical approach, not necessarily a new algorithm. The manuscript has such analysis. But its project-centred source selection and stand-alone “Method validation” section make the intended category less clear, and the required Review information is incomplete. A Method article is not automatically justified by the structural checks; those do not validate the proposed interoperability chain.

## C. Section assessment

- **Title and abstract — ACCEPTABLE.** The title is concise and the abstract candidly states the contribution and boundaries. “Accessible adaptation” is the application objective, not a demonstrated outcome; the abstract makes that distinction adequately.
- **Highlights — ACCEPTABLE.** Three relevant points. Rename the section “Review Highlights” for the supplied Review template. The third point best expresses the distinctive analytical contribution.
- **Graphical abstract — ACCEPTABLE.** Clear overview, dashed unverified handoff and explanatory caption. A separate submission asset and the required size/readability must be confirmed; the embedded figure alone does not establish this.
- **Background and positioning — ACCEPTABLE.** Relevant motivation, explicit limitations, appropriate complementary parsing literature. The Review question could be answered more directly through a defined synthesis framework.
- **Methods/review procedure — NEEDS IMPROVEMENT.** Section 2.1 declares targeted selection but does not identify the full 28-document set, search period or practical inclusion decisions.
- **Architecture and contracts — NEEDS IMPROVEMENT.** Clear implementation account and good evidence boundaries; insufficiently operational specification and incomplete citation of the modified extraction snapshot.
- **Validation/evidence — ACCEPTABLE.** Proper denominators, version boundary and uncertainty. The procedure needs an exact recoverable supplement; new learner experiments are not required for the reported structural result.
- **Tables and figures — ACCEPTABLE.** Contact-sheet inspection found coherent layout without an obvious overlap or clipping defect. Table 3 is central but dense; Table 4 appropriately prevents leaderboard interpretation. Six numbered tables, two numbered figures and one graphical abstract appear within the supplied ten-element ceiling. Contact sheets do not establish fine print accessibility or an independently supplied graphical-abstract file.
- **Discussion — VERY GOOD.** Substantive discussion of preservation, clustering, task equivalence, source restrictions and the contribution boundary. Some limitations recur across multiple sections and could be consolidated.
- **Conclusion — ACCEPTABLE.** Answers the preservation problem at a general level and avoids claiming a validated converter. A more explicit answer to each stated Review question would strengthen the Review format.
- **References and availability — NEEDS IMPROVEMENT.** Twenty-three references are manageable, with useful identifiers and status distinctions. The 28-document evidence base is not mapped to the bibliography; the modified extraction route lacks a retrievable versioned reference; the supplement remains a specification prepared for sharing, not an established public artifact.

## D. Numbered findings and resolution criteria

### R1-F1 — CRITICAL — incomplete Review submission format and mandatory information

**Classification:** Documented format discrepancy and submission-readiness concern, not a scientific falsification.

**Location:** p. 1, title/Highlights; p. 2, Specifications table; p. 13, heading “3 Method validation”; p. 20, declarations.

**Problem/evidence:** The downloaded official Review template states that its section headings should not be changed and all unmarked sections are mandatory. The PDF has no author/affiliation/corresponding-author information, CRediT statement or declaration of interests. Its specifications substitute “Workflow,” “Central question,” “Resources” and “Validation boundary” for required fields including the reviewed methodology name, keywords, resource availability and Review question. “Highlights” differs from “Review Highlights.” A separate Method validation section resembles the Method template, although its presence is not by itself evidence of an explicit prohibition in the Review instructions. No accepted LaTeX equivalence was established. These issues create a credible editorial return risk before scientific review.

**Required action:** Prepare the actual submission using the accepted Review template or obtain authoritative confirmation of equivalent formatting. Restore the Review headings/fields and place evidence assessment within the Review’s Method details structure as appropriate. Human authors must supply authorship, CRediT, competing-interest and funding/acknowledgment information truthfully. Provide a separate compliant graphical-abstract asset.

**Resolution criterion:** A complete submission package maps to every mandatory Review-template field, with author-confirmed declarations and a verified acceptable format. Do not fabricate declarations to close the checklist. Current-policy uncertainty should remain explicit until verified.

### R1-F2 — MAJOR — evidence corpus and targeted selection cannot be reconstructed

**Classification:** Reporting/evidence gap.

**Location:** p. 3, Section 2.1, paragraphs 1–3; p. 19, Section 4.5, paragraph 1; pp. 20–23, References.

**Problem/evidence:** “28 documents (556 physical PDF pages)” sounds like a defined documentary corpus, but the paper lists 23 references and does not identify all 28 documents, their versions or their analytical roles. Counts need not agree, because some references are contextual and some files may be overlapping reports, but the relationship is unexplained. Publisher records, repositories and Crossref identify discovery routes, not the search time window, stopping rule or inclusion/exclusion choices. Declaring the review non-systematic appropriately limits inference; it does not make selection traceable.

**Required action:** Add a concise corpus inventory and a narrative selection account: cutoff date, discovery routes/terms or practical selection rule, project-core versus complementary sources, versions, duplicate report families and exclusions relevant to the Review question. Explain how 28 documentary items relate to the references and to implementation/export evidence. A PRISMA-style systematic review is not required.

**Resolution criterion:** An independent reader can identify the entire analyzed corpus and understand why each item supports a particular transformation or conclusion, without accessing internal reviewer reports.

### R1-F3 — MAJOR — claimed interface specification needs a defined reusable output

**Classification:** Scientific presentation/design concern; no demonstrated factual error.

**Location:** pp. 2–3, final Background paragraph; p. 8, “Handoff to the next stage”; p. 12, Table 3; p. 19, Section 4.5, paragraph 2.

**Problem/evidence:** The central contribution is repeatedly called an “interface specification,” yet Table 3 largely records obligations such as retaining each source field, mapping word banks/styles, verifying ownership and reconciling omitted outputs. It does not define how fields are represented, how null/empty/missing values differ, how protected text is compared, how asset identity is resolved, or what evidence counts as passing these requirements. This is a useful requirements analysis, but leaves the reusable deliverable less specific than its label suggests. The reader gets substantial software detail without a correspondingly compact route from reviewed evidence to a usable contract.

**Required action:** Either consistently call the contribution an evidence-qualified requirements framework, or provide a minimal normative contract/checklist with scope, input/output fields, preservation assertions, explicit unresolved decisions and conformance evidence. Show one original/synthetic worked example of an obligation and failure boundary, clearly marked as explanatory rather than empirical validation. Connect the obligations to the source evidence from which they are derived. Do not pretend that a proposed mapping is an implemented converter.

**Resolution criterion:** A reader can apply the framework to a new pipeline and identify required evidence, failed checks and unresolved compatibility decisions. This can be resolved through synthesis and documentation; no learned-model trial is required.

### R1-F4 — MAJOR — reported structural verification is not yet reproducible from the accompanying specification

**Classification:** Artifact/reproducibility gap.

**Location:** p. 15, Section 3.4, paragraph 2; p. 20, Data and code availability; supplementary specification, “Reference objects” and finite-cohort steps 2–5.

**Problem/evidence:** The supplement usefully supplies hashes and expected counts, but describes rather than delivers the exact checking procedure. It does not define canonical JSON byte serialization, recursive-inspection limits or an exact script/command. Recovery of the isolated model block refers to markers in `patty_json_to_html.py` without supplying a fully resolved source location and extraction recipe. The four archive identities/member ledger are not part of this shareable specification. Consequently a permitted independent reproducer could apply a different canonicalization or model extraction while believing they follow the same protocol. Expected outcomes are not a substitute for a recoverable procedure.

**Required action:** Recover and package the exact existing verification script, environment specification, bounded archive/canonicalization rules and a non-content manifest where permissible. Provide an explicit restricted-access route for protected inputs and a resolvable source-block definition. Clearly distinguish reproducibility of this isolated validation environment from the historical production requirements. If some artifacts cannot be shared, state the resulting verification limits instead of suggesting full independent reproduction.

**Resolution criterion:** An authorized reproducer can obtain the defined inputs and exact procedure and regenerate the cohort identities and three validation denominators. This requests documentation/artifact recovery, not a new cohort, renderer test or production inference run.

### R1-F5 — MAJOR — modified extraction implementation has no complete scientific identity

**Classification:** Provenance/evidence gap.

**Location:** pp. 6–7, Section 2.4.3, first three paragraphs; p. 13, Section 2.7.4; p. 20, availability.

**Problem/evidence:** Base commit `c3bfe81` plus modified/untracked files is candid but does not identify the actual source object underlying new claims about orchestration, classification, JSON handling and absence of crop checking. The bibliography identifies Patty by an immutable SHA, but supplies no corresponding repository URL, archived patch/file manifest or exact snapshot identity for this working tree. The paper therefore makes source-analysis claims about an object that a reader cannot recover. Explicitly withholding published performance attribution is correct, but does not resolve source reproducibility.

**Required action:** Preserve the analyzed tree as a permission-compatible snapshot, or supply the repository identifier, base SHA, exact patch and hashes for modified/untracked analyzed files. Add a stable reference and the date/scope of inspection. Where sharing is restricted, state an access route and narrow claims to what can be documented.

**Resolution criterion:** The precise analyzed extraction implementation, rather than merely its base commit, is identifiable and recoverable for review. No end-to-end integration experiment is required to support source-level claims.

### R1-F6 — MINOR — specifications-table integration wording is insufficiently scoped

**Classification:** Wording concern.

**Location:** p. 2, Table 1, “Validation boundary” row: “Component experiments and documented integration”; compare p. 8, handoff paragraph, and pp. 19–20, Conclusion.

**Problem/evidence:** The sentence is defensible for the historical thesis/Patty route, but in the opening summary “documented integration” could be read as covering the hybrid extraction-to-Patty route. The later text expressly denies that interpretation. A specifications table should state its own boundary.

**Required action:** Identify the documented historical Patty chain explicitly and distinguish the latest extraction/classification route’s unverified interchange.

**Resolution criterion:** The table, read on its own, cannot attribute validated or documented cross-repository integration to the latest extraction route.

## E. Independent recommendation

**ACCEPT WITH TEXT REVISION**, using the requested legacy simulated categories. This is not acceptance of the current submission package, and not a prediction of an editorial decision. Substantial Review restructuring, provenance documentation and recovery of existing verification artifacts are required. The recommendation is justified because the narrow critical-synthesis contribution does not intrinsically require a new experiment to be scientifically meaningful, and the present text already respects its performance boundaries.

If essential existing artifacts cannot be recovered or made reviewable, the authors should narrow the corresponding source-analysis/reproducibility claims. If instead they recast the work as a validated integrated method or claim accessibility benefit, this recommendation no longer applies without the necessary new evidence. The legacy statement concerning rejection when additional experiments are essential has not been confirmed as current Review policy.

## F. Three principal publication risks

1. **Editorial return for incomplete/uncertain Review-format compliance and author declarations**, independently of scientific merit.
2. **A project account perceived as insufficient critical methodological synthesis**, because the corpus selection and operational reusable contribution remain insufficiently explicit.
3. **Non-reproducible new analytical claims**, because the modified extraction snapshot and structural-check procedure/input identities are not fully recoverable from the proposed publication package.

## G. Evidence/action needed, separated by kind

**Text and synthesis:** Clarify the review corpus/selection process; distinguish historical integration in Table 1; align the Review questions and conclusions; state whether the reusable deliverable is requirements or a normative specification; consolidate repeated limitations. These address R1-F2, R1-F3 and R1-F6.

**Existing verification/artifact recovery:** Recover the exact analyzed extraction tree, checker, canonicalization rule, schema/model extraction recipe and permission-compatible manifests; add stable identifiers and access instructions. Recovering an already existing permitted trace may improve illustration but is not a prerequisite to the narrow Review. These address R1-F4 and R1-F5; they should not be replaced by fabricated examples presented as real runs.

**New experiments:** None is essential to defend the narrowly stated review/requirements claim after the above corrections. A matched interchange execution would be needed to claim an implemented bridge. Renderer/assistive-operation tests would be needed to claim renderability or functional accessibility of the 278 bodies. Expert fidelity assessment, effort comparison and intended-user evaluation are needed for their respective stronger claims. These are different endpoints and should not be collapsed into a mandatory learner trial for a technical compatibility observation.

**Author/editorial decisions:** Confirm Review as the intended category and verify the actual accepted submission format; supply genuine authorship, contributions, conflicts and acknowledgments/funding statements; decide what source and derived artifacts can lawfully be shared and establish a workable restricted-access route. These decisions cannot be inferred by an AI reviewer. They close R1-F1 and determine how the remaining reproducibility limitations can be represented.
