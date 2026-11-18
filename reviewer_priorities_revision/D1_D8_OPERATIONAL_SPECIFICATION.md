# Operational preservation specification

Eight responsibilities are retained; D2 owns authorization of pedagogical transformations and structured task representation, and D7 checks their rendered realization. The matrix gives input evidence, preconditions, representation/mechanism/transformation, comparator, exact normalization, outcomes and retained evidence. It distinguishes normative obligations from inspected mechanisms and executed subchecks.

Default preservation is exact Unicode code-point equality and exact list/key/structure identity. NFC and NFD are different; ordinary/nonbreaking spaces, line breaks, French punctuation, intentional blanks/errors, ligatures and hyphenation are not silently normalized. PDF text-layer defects (including ToUnicode problems), missing/duplicated characters and ambiguous reading order require a visual/source comparator and adjudication. An alignment-only copy may have an explicitly declared matching normalization, but it cannot authorize changing learner-visible content. No tolerance threshold is validated or proposed as an acceptance score.

Source exercise record means the pre-conversion JSON object. Patty model payload means the French-field target consumed by the inspected model, not text embedded in a PDF. Sidecar means separately retained list structure/context. Envelope means target payload plus sidecar and record digest. Record digest is SHA256(json.dumps(record,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')); it preserves string code points and distinguishes missing/null. It identifies that record, not the textbook PDF, the legitimacy of the supplied context, or an authenticated sender. A separate document digest is supplied context and in the synthetic fixture identifies authored worksheet text, not PDF bytes.

Structured multipart items, table coordinates/spans, math notation, typography/font/color/local style overrides and reading-order recovery require their own reference maps under D1/D2. The isolated flat-field converter implements none of those channels and rejects unknown fields. No typed schema can certify an image description does not reveal an answer; that is an expert judgment about the source objective, protected information, learner operation, authorized change, response requirements and essential context.

## Application record and declared scope

Before assessment, identify the source document/exercise and candidate output revision by permitted stable identifiers and digests. Freeze the relevant parser, schema, classifier vocabulary, generator/provider, prompt/settings revision and renderer configuration; unavailable values stay unknown. Record the source modality, permitted processing/reuse and the intended learner operation. Establish the applicable review/release policy and mandatory checks before inspecting whether the candidate passes. A declared scope cannot omit a required educational check merely because its evidence is unavailable.

For each rule, retain: input representation; comparator identity/version; required evidence and its location; verification operation; subcheck outcomes; reason; assessor role/competence and authority; timestamp; exercise/output revision; unresolved evidence request; supported conclusion and excluded claims. A blank record template accompanies this specification. Raw protected content need not be published: use authorized local references, permitted hashes and an access procedure. A hash identifies supplied bytes, not their legitimacy or an authenticated author.

## PASS / FAIL / UNDETERMINED aggregation and adjudication

Apply the outcome policy to mandatory subchecks first, then to rules, then to the declared exercise/release scope. An established FAIL prevents a global PASS; report FAIL with its comparator and the exact violation even if other checks are unknown. If no required check fails but mandatory evidence is missing or unresolved, return UNDETERMINED. PASS requires every applicable mandatory check to pass. Truly non-applicable subchecks require a source-specific reason and an authorized scope decision; they remain listed and are not converted into technical passes. Missing images, missing review or an unavailable browser are evidence gaps, not automatic non-applicability. If applicability itself is unresolved, the affected decision is UNDETERMINED.

An expert can resolve an unknown when adequate source/task evidence and relevant competence are available; record the evidence, role, authority, scope, exercise/version, judgment and reasons. Adjudication retains initial disagreements, the adjudicator's decision and the resulting comparator. It cannot replace missing evidence with confidence, override a known protected-content violation without a legitimately revised task authorization, or retrospectively redefine the learning objective to fit the output. Corrections create a new candidate revision and require affected checks to be repeated; untouched checks may be carried forward only with explicit dependency/version evidence. No expert assessments have been executed for this extension.

Report a verdict with its scope: a model/field subcheck PASS does not imply a complete-rule PASS or an authorized accessible release. The original worked fixture remains globally UNDETERMINED for complete exercise adaptation because PDF recovery, pedagogical authorization, rendered interaction and release evidence are absent. This is an operational decision policy, not a validated pedagogical score, assessor-reliability estimate or learning-effect measure. It introduces no numerical tolerance or compensating average.

## D1 Native characters

**source evidence:** Source PDF bytes/native stream and rendered page; frozen parser version.

**input condition:** Usable native characters exist; otherwise scan/OCR branch.

**candidate mechanism:** Native extraction and visual grouping (Docling §3.1–3.3); recognition for scans (MinerU §3.2); anchoring (olmOCR §2).

**required transformation:** Retain source characters with role/page offsets; record recognized text separately.

**verification:** Compare protected characters and reading order against source; record modality and disagreements.

**failure or undetermined:** Fail on a protected-character change; undetermined if source/encoding cannot be inspected.

**claims not established:** Neither correct roles nor accessible interaction follows.

**existing synthetic application:** Original authored JSON/worksheet only, not a parsed PDF. Unicode and blanks retained (T05–T06); actual PDF/OCR recovery undetermined.

**comparator:** Exact source code points + ordered region/line ledger; visual transcription if PDF stream is defective.

**normalization policy:** No normalization for preserved content. NFC/NFD, NBSP/space, CRLF/LF, ligature, hyphen and missing/duplicate characters remain distinct. A separately logged alignment copy may normalize only for matching; never write it over source.

**pass fail undetermined:** PASS: all protected sequences and order equal reference; FAIL: adjudicated mismatch; UNDETERMINED: source stream/visual reference disagree without adjudication.

**evidence retained:** Input/visual reference identifiers, raw strings or permitted hashes, code-point diff, ordered region IDs, modality and authorized matching policy.

**uncertainty resolution:** Acquire the original stream and rendered page; establish an ordered source transcription, adjudicating encoding/reading-order disagreements before comparing the candidate.

**what PASS supports:** Exact protected-character/order preservation against that identified comparator; not correct inferred roles or generated pedagogy.

**general versus implementation-specific:** Source-to-target content checks are general. PyMuPDF/PDFMiner choices and named fixture assertions describe particular implementations.

## D2 Instructional roles

**source evidence:** Instruction, statement, hint, example, references and page evidence.

**input condition:** Role-bearing fields or regions can be associated with a source exercise.

**candidate mechanism:** Activity model and explicit role mapping rather than generic text labels.

**required transformation:** Map role to named target field, preserve missing/null distinctions and unsupported-field policy.

**verification:** Compare each reconstructed field and key presence against source envelope.

**failure or undetermined:** Reject unknown roles/fields; undetermined if source role assignment is ambiguous.

**claims not established:** Exact field copying does not establish correct pedagogical role assignment.

**existing synthetic application:** Explicit mapping and exact envelope equality (T07); null (T21) and absence (R37) are separate assertions. Roles are author-specified, not inferred.

**comparator:** Source role tree, part IDs, table row/column coordinates/spans, math strings and expert task specification.

**normalization policy:** Exact structure/key presence and role identity; no scalar flattening of multipart/table/math structures. Role changes require explicit authority.

**pass fail undetermined:** PASS: mapped role/part/cell/formula correspondence and authorized operation recorded; FAIL: lost/merged/reordered required unit, disclosed solution or changed task without authorization; UNDETERMINED: absent source/expert comparator.

**evidence retained:** Role/part/cell map; source objective, protected information, intended learner operation, permitted reformulation and expert reasons. D2 owns pedagogical authorization; D7 verifies its rendered realization.

**uncertainty resolution:** Obtain a qualified task specification and explicit role/part map; resolve ambiguities against the source and authorized educational objective.

**what PASS supports:** Correspondence of required roles and an explicitly justified retention of the learner operation within the assessed scope; not learner effectiveness.

**general versus implementation-specific:** French field names and flat-field mappings are Patty-specific. Pedagogical authorization and role/part preservation are general.

## D3 Word banks and intentional errors

**source evidence:** Ordered source labels and original punctuation, blanks and intentional errors.

**input condition:** Bank consists of strings; embedded image syntax in labels is outside this prototype subset.

**candidate mechanism:** Structured sidecar plus native text, with explicit consistency invariant.

**required transformation:** Join labels with newline into native autre; retain original list; perform no spelling correction.

**verification:** Require native autre == newline(sidecar.labels); reconstruct and compare fixed source digest.

**failure or undetermined:** Reject bank/sidecar mismatch or unsupported image markup; newline collision prevents native-only inversion.

**claims not established:** Self-stored digest provides no authentication against coordinated alteration.

**existing synthetic application:** T04/T24 show retention and collision; R25/R26/R40 reject inconsistencies; R27/R28 reject image syntax in labels.

**comparator:** Original ordered label list and protected blanks, punctuation and intentionally incorrect spelling.

**normalization policy:** Exact code points/order/list boundaries; empty and whitespace-only entries preserved as supplied, not trimmed; newline join is a derived Patty text field only.

**pass fail undetermined:** PASS: native text equals explicit join, list reconstructed exactly with fixed record digest; FAIL: mismatch/unsupported marker; UNDETERMINED: missing reference/sidecar.

**evidence retained:** Original/list hash, target text hash, sidecar and comparison outcome. No claim that the supplied words are pedagogically correct.

**uncertainty resolution:** Recover the original ordered bank and boundaries; if conversion flattens them, obtain retained metadata or reject recovery claims.

**what PASS supports:** Exact bank-list and declared target-join consistency; not correctness of words, prediction quality or source authenticity.

**general versus implementation-specific:** Newline joining into autre and an external sidecar are prototype/Patty-specific, not a universal required serialization.

## D4 Visual identity and ownership

**source evidence:** Crop ID, bytes/hash, source document/page and owning exercise.

**input condition:** Image syntax appears in one of five supported scalar text fields; other accepted channels are typed or rejected.

**candidate mechanism:** Explicit crop-to-target mapping and file/digest/owner checks.

**required transformation:** Translate supported references; retain reverse mapping and document/page/owner context.

**verification:** Resolve every accepted reference to actual bytes; compare digest/declared ownership; inspect semantic association separately.

**failure or undetermined:** Reject missing, malformed, wrong-owner/digest references; semantic relevance undetermined without source adjudication.

**claims not established:** Manifest consistency is neither independent provenance authentication nor visual accessibility.

**existing synthetic application:** Original SVG supplied; existing asset tests and R29–R39 cover scoped rejection/metadata checks. No semantic-image or browser test.

**comparator:** Asset bytes, map, source/page/owner ledger and task-aware image comparator.

**normalization policy:** No silent image substitution, crop remapping or descriptive answer disclosure. Only declared marker grammar is transformed.

**pass fail undetermined:** PASS: bytes/hash/IDs and independently adjudicated source ownership agree; FAIL: unresolved/wrong bytes/owner or answer-giving alternative; UNDETERMINED: missing source adjudication.

**evidence retained:** Crop and destination IDs, bytes digest, geometric/source evidence and expert alternative-description decision. Manifest checks alone pass only technical subchecks.

**uncertainty resolution:** Acquire source page/crop references and an independently assessable ownership/task comparator; obtain a qualified visual-alternative decision where required.

**what PASS supports:** Technical reference integrity only for passed Level A subchecks; a complete D4 PASS additionally needs task-aware evidence when applicable.

**general versus implementation-specific:** Marker grammar, crop stores and target URLs are implementation-specific. Identity, association and task-relevance evidence are general.

## D5 Classification provenance

**source evidence:** Class label, vocabulary/version and manual/imported/predicted origin with run record if predicted.

**input condition:** A supplied class belongs to fixed vocabulary; its origin is recorded.

**candidate mechanism:** Versioned category routing and explicit provenance retention.

**required transformation:** Retain source class and origin separately from classifier input strings.

**verification:** Check membership/origin; inspect actual consumer input construction and compare versions.

**failure or undetermined:** Reject unknown/unattributed class; prediction quality undetermined without predictions and labels.

**claims not established:** Retaining an imported label does not validate a prediction or strategy suitability.

**existing synthetic application:** CliqueEcrire is synthetic-manual; T13/T16–T18/T22 (vocabulary, provenance and actual consumer inputs). No classifier inference or strategy execution.

**comparator:** Vocabulary/version, supplied label, manual/imported/predicted origin and prediction/override record.

**normalization policy:** No silent relabelling or vocabulary migration. Number strings retain leading zeros.

**pass fail undetermined:** PASS: identity/vocabulary/origin match recorded decision; FAIL: unsupported or unattributed label; UNDETERMINED: missing checkpoint/label map for performance attribution.

**evidence retained:** Derived consumer inputs, checkpoint/vocabulary hashes where available, prediction vs override and explicit manual fixture origin.

**uncertainty resolution:** Recover vocabulary/checkpoint/run or documented manual/import origin; obtain the override event and category/strategy justification when required.

**what PASS supports:** Traceable retention of a decision under a known vocabulary; not classifier accuracy or a clinically personalized adaptation.

**general versus implementation-specific:** The fixed routing names and two input-string constructions belong to the examined implementations.

## D6 Structured output

**source evidence:** Exact schema/model bytes, JSON body, version and validation environment.

**input condition:** Output type/version and validator identity are known.

**candidate mechanism:** Grammar constraints during generation or independent post-generation strict/model checks.

**required transformation:** Parse without repairing, validate strict schema and model separately; compare before/after serialization if claimed.

**verification:** Recompute per-body verdicts from authorized ZIP inputs; retain content identity and duplicate filenames.

**failure or undetermined:** Fail unsupported version or invalid structure; unknown generating release remains undetermined.

**claims not established:** Parser acceptance does not establish retained fields, correct content or renderability.

**existing synthetic application:** Actual extraction model validates mapped native payload; separate original schema fixtures pass seven expectations. No adapted body is generated from this synthetic source.

**comparator:** Original JSON bytes, declared version, exact schema/model and dependency environment.

**normalization policy:** Reject duplicate object keys/nonstandard numbers; no repair/coercion of source record. Canonical JSON sorts keys, keeps string code points/order, UTF-8 without ASCII escaping; this is serialization, not text normalization.

**pass fail undetermined:** PASS separately for parse/strict/model/preserved fields; FAIL per actual validator; UNDETERMINED for intended generating schema when release unknown.

**evidence retained:** Raw/canonical hashes, exact validators, per-body verdicts, active cause sets and full content-free error-tree metadata.

**uncertainty resolution:** Obtain the intended exact schema/model/version and raw body; compare strict/model/serialization outcomes under their separate purposes.

**what PASS supports:** Only the explicitly passed syntax, schema, model or field-preservation checks; not rendering or pedagogical correctness.

**general versus implementation-specific:** Historical strict JSON Schema, permissive Pydantic and v1/v2 belong to specific reference contracts.

## D7 Interactive rendering

**source evidence:** Adapted JSON, asset URLs, exact renderer/browser and interaction/access configuration.

**input condition:** A complete renderable output and assets are available.

**candidate mechanism:** Typed controls and rendering; WCAG2.2 criteria 1.1.1, 2.1.1, 2.4.3, 4.1.2.

**required transformation:** Resolve assets, construct controls and preserve authorized learner operation.

**verification:** Exercise keyboard/focus/state behavior and inspect pedagogical equivalence against source.

**failure or undetermined:** Fail missing/broken controls; undetermined without renderer/assets or expert task judgment.

**claims not established:** JSON acceptance does not establish WCAG conformance, usability or learning benefit.

**existing synthetic application:** Undetermined: isolated converter does not produce adapted JSON/HTML or execute a browser.

**comparator:** Source task specification from D2, output controls/options/instructions/alternatives, assets and renderer/browser.

**normalization policy:** Only expert-authorized changes; compare required response action and available information before/after, not only text similarity.

**pass fail undetermined:** PASS: functional controls/focus/state and expert-authorized task retained without solution leakage; FAIL: exposed answer, reduced recall to recognition without permission, broken controls or lost context; UNDETERMINED: no renderer/source task/expert decision.

**evidence retained:** Browser/config, action/focus log, before/after response-information inventory and adjudication. This is a proposed rubric, not established inter-rater reliability.

**uncertainty resolution:** Supply actual output/assets, renderer/browser and the D2 task authorization; record interactions and obtain qualified judgments for educational equivalence.

**what PASS supports:** The tested interaction/access properties and authorized operation in the recorded configuration; not general WCAG conformance or learning benefit.

**general versus implementation-specific:** Patty component names and renderer APIs are local details; response behavior and meaningful task access are general obligations.

## D8 Approval and release

**source evidence:** Review events, reviewer identity/authority, exact approved output hash and export event.

**input condition:** Release policy and responsible reviewer are identified.

**candidate mechanism:** Version-linked authorization record, manual or enforced according to the declared policy; distinguish observed UI controls from enforced release.

**required transformation:** Bind approval to exact corrected version; retain omissions and rejection reasons in release ledger.

**verification:** Compare exported and approved versions and review events under the declared policy; gate enforcement is required evidence only if that policy requires it. No unapproved release is attempted here.

**failure or undetermined:** Fail a policy-defined release/approval mismatch; undetermined without policy/event evidence. A software gate is required only under an enforcement policy.

**claims not established:** Approval records do not establish expert reliability, accessibility or learning effects.

**existing synthetic application:** Not executed. Historical source records approval without enforcing export gate; synthetic context supplies no approval event.

**comparator:** Exact selected output/version, review event with authorized identity, omissions and release policy.

**normalization policy:** No approval inheritance after content mutation; approval tied to exact output.

**pass fail undetermined:** PASS: authorized review version equals release and omission ledger complete; FAIL: stale/missing approval under declared policy; UNDETERMINED: absent events or enforceable policy evidence.

**evidence retained:** Approval/output hashes, correction and release events, reviewer authority and omission reasons. Not authentication unless a separately specified trusted mechanism exists.

**uncertainty resolution:** Recover the applicable policy, qualified reviewer event, exact approved/exported revisions and complete omission ledger.

**what PASS supports:** Release matches its recorded authorization and declared policy; not validity of every earlier judgment or educational effectiveness.

**general versus implementation-specific:** Historical Patty does not gate reference exports on approval. A manual release ledger is proposed, not retrofitted as an implemented gate.

## Detailed application of task, visual, interaction and release checks

### D2: task-preservation decision procedure
1. Identify the original instruction, statement, examples, hints, references, word banks and required images in a source-to-role ledger. Retain intentional blanks/errors, required ordering and any multipart/table/math relations. Unknown role assignments stay unresolved rather than silently becoming text.
2. A qualified educational assessor records the learning objective, the action the learner must perform, information available before answering, expected response form and what must remain inferential. Distinguish educational reasoning from a motor or perceptual barrier; do not infer this specification from a category label alone.
3. Before judging the candidate, record the permitted presentation/response changes and why they retain the specified operation. Identify protected fields/characters and changes that need individual authorization. Content equality is a deterministic property; pedagogical equivalence requires source/task judgment.
4. Compare the candidate's instructions, operands, examples, hints, intentional errors/blanks and response information with this record. Record exact mismatches and authorized reformulations separately. Check that a hint, image alternative or answer option does not disclose what the learner must supply.
5. Inspect the realized response through D7. Retained roles/authorized operation with the required evidence supports PASS; a lost unit, unauthorized operation change or solution disclosure establishes FAIL. Missing source/task authorization or unresolved equivalence yields UNDETERMINED. An assessor's approval without the source/objective/operation comparison is insufficient.

Hypothetical illustration only: changing a spelling-recall response into a menu containing the required spelling changes available information. Compare the task record before deciding; this is not an observed production defect or a completed expert judgment.

### D4: two levels of visual verification
Level A is deterministic reference verification. Enumerate expected assets and all supported references by field/occurrence; retain an explicit policy for legitimate repeated uses. Check IDs, existence, bytes/digests, reverse maps, source document/page and declared exercise owner. Flag conflicting duplicate IDs, missing references/files, unexpected substitutions and inconsistent declared owners. Reusing an asset intentionally is not inherently an error. These checks verify the supplied manifest; correct association with the actual source must also be supported by source evidence/adjudication, not inferred from matching filenames.

Level B is task-aware verification. With the source and D2 task record, a qualified assessor decides which visual information is necessary, whether a replacement/description retains it, whether any information disappeared and whether the alternative supplies the solution. Record role, source evidence, replacement decision and reasons. A missing or contradictory asset is a FAIL for the affected required check; absent source evidence or unassessed alternatives leave the affected judgment UNDETERMINED. File existence alone never supports visual accessibility. The original prototype executes scoped Level A manifest checks only, not Level B or independent ownership adjudication.

### D7: keep five evidence questions separate
JSON validity is assessed under D6. Successful HTML rendering requires actual renderer/output/assets and a recorded rendered result; it is not established by accepted JSON. Functional interaction additionally requires a reproducible action sequence, expected state/response behavior, observed result and configuration. Inspect all expected response controls and required text/visual context against the D2 task record; test entry, selection, editing or other applicable actions rather than just widget presence.

When actually tested, record keyboard reachability/operation, focus order/visibility, discernible labels, programmatic identification and relevant state transitions, with browser/assistive-technology versions and failures. These scoped access checks do not constitute a complete accessibility-conformance assessment. Pedagogical equivalence is a further qualified comparison of the required learner operation and information available before response: a technically working menu may still introduce unauthorized recognition or answer leakage. Missing browser/assets leave rendering/function questions UNDETERMINED; missing expert task evidence leaves equivalence UNDETERMINED. No new browser or expert checks were executed here.

### D8: authorization and release record
Record source identity, selected candidate version/hash, applicable policy/version, reviewer role/authority, educational decision and evidence references, approval/correction event, exact export version/hash and expected/selected/omitted/rejected exercise ledger. Bind approval to the output reviewed; mutation invalidates affected authorization until reassessed. Check source/selected/approved/exported correspondence and reasons for omissions. A policy-defined authorization/version violation is FAIL; missing events, authority or policy is UNDETERMINED. A manual audit can establish a policy-compliant release when that policy permits it; an automatic gate is required evidence only if the declared policy requires enforcement. Historical approval flags alone neither enforce export nor establish this complete record. No unapproved release is attempted in this revision.

### Generation-stage protected-field comparison and provenance
Before generation, bind the source/task comparator to an allowlist of protected field paths and allowed transformations. Record source values/order/key presence, intended output paths and authorization references. Compare protected characters/intentional blanks/errors exactly after generation (D1/D3), and compare instructional-role/part correspondence and authorized restructuring (D2). Use an explicitly recorded mapping rather than assume flat source and typed output have identical paths. Log omissions, extra content and substitutions; an approved reformulation needs its D2 rationale and must retain the required operation. Answer leakage requires task-aware D2/D4/D7 judgment; exact-character matching cannot prove its absence.

For the generation event retain provider/model identifier, request time, prompt/settings revision or permitted digest, selected category/vocabulary and its prediction/import/override origin, request/response identifiers where available, raw response, parsed body and any correction/review revision. D5 retains routing provenance; D6 identifies representation/validation and generation settings; D8 binds the selected revision to review/release. Missing event provenance limits reproduction even when a body passes a structural check. This is a prospective comparison concept: no LLM-generated output was compared with the synthetic source during this extension, and no model/generation/HTML trace has been fabricated.

## D-rule → failure → comparator → evidence → decision → conclusion
The existing per-rule records above supply the complete mapping. The examples below are explicitly conditional, not new observed production failures:
- D1: an altered protected accent, established by source/output code-point diff, is FAIL for that protected sequence; absent source encoding evidence is UNDETERMINED, not an OCR-accuracy result.
- D2: a missing required example or unauthorized change of response demand needs a role/task comparison; an established violation is FAIL, while a missing qualified comparator is UNDETERMINED.
- D3: the already documented synthetic word-bank collision shows why flattened text is insufficient; compare original list and target join before claiming list preservation.
- D4: the original synthetic asset manifest supports scoped ID/digest/declared-owner checks, leaving task-aware judgment UNDETERMINED.
- D5: the synthetic manual label supports decision retention only; no prediction was made.
- D6: the existing strict/model disagreement in real exports supports separate structural verdicts, not adaptation failure or correct rendering.
- D7: without actual HTML/assets/browser evidence the original fixture has no functional-access PASS.
- D8: historical non-gating export is an implementation finding; it is not proof that every real export was unapproved. A release verdict requires events and policy.
