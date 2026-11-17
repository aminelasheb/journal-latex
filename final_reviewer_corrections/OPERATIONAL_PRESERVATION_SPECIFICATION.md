# Operational preservation specification

Eight responsibilities are retained; D2 owns authorization of pedagogical transformations and structured task representation, and D7 checks their rendered realization. The matrix gives input evidence, preconditions, representation/mechanism/transformation, comparator, exact normalization, outcomes and retained evidence. It distinguishes normative obligations from inspected mechanisms and executed subchecks.

Default preservation is exact Unicode code-point equality and exact list/key/structure identity. NFC and NFD are different; ordinary/nonbreaking spaces, line breaks, French punctuation, intentional blanks/errors, ligatures and hyphenation are not silently normalized. PDF text-layer defects (including ToUnicode problems), missing/duplicated characters and ambiguous reading order require a visual/source comparator and adjudication. An alignment-only copy may have an explicitly declared matching normalization, but it cannot authorize changing learner-visible content. No tolerance threshold is validated or proposed as an acceptance score.

Source exercise record means the pre-conversion JSON object. Patty model payload means the French-field target consumed by the inspected model, not text embedded in a PDF. Sidecar means separately retained list structure/context. Envelope means target payload plus sidecar and record digest. Record digest is SHA256(json.dumps(record,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')); it preserves string code points and distinguishes missing/null. It identifies that record, not the textbook PDF, the legitimacy of the supplied context, or an authenticated sender. A separate document digest is supplied context and in the synthetic fixture identifies authored worksheet text, not PDF bytes.

Structured multipart items, table coordinates/spans, math notation, typography/font/color/local style overrides and reading-order recovery require their own reference maps under D1/D2. The isolated flat-field converter implements none of those channels and rejects unknown fields. No typed schema can certify an image description does not reveal an answer; that is an expert judgment about the source objective, protected information, learner operation, authorized change, response requirements and essential context.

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

## D8 Approval and release

**source evidence:** Review events, reviewer identity/authority, exact approved output hash and export event.

**input condition:** Release policy and responsible reviewer are identified.

**candidate mechanism:** Version-linked approval gate; distinguish observed UI controls from enforced release.

**required transformation:** Bind approval to exact corrected version; retain omissions and rejection reasons in release ledger.

**verification:** Check exported version against approved version and attempt policy-defined unapproved release.

**failure or undetermined:** Fail release/approval mismatch; undetermined without ledger or executable gate.

**claims not established:** Approval records do not establish expert reliability, accessibility or learning effects.

**existing synthetic application:** Not executed. Historical source records approval without enforcing export gate; synthetic context supplies no approval event.

**comparator:** Exact selected output/version, review event with authorized identity, omissions and release policy.

**normalization policy:** No approval inheritance after content mutation; approval tied to exact output.

**pass fail undetermined:** PASS: authorized review version equals release and omission ledger complete; FAIL: stale/missing approval under declared policy; UNDETERMINED: absent events or enforceable policy evidence.

**evidence retained:** Approval/output hashes, correction and release events, reviewer authority and omission reasons. Not authentication unless a separately specified trusted mechanism exists.
