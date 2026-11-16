# Preservation decision procedure

This is a normative decision record, not a validated production method. For each exercise and boundary, record source identity/version, condition, chosen mechanism, transformation, check and evidence, status (pass/fail/undetermined) and remaining claim limits. A pass authorizes only the scoped downstream use; fail blocks that use; undetermined requires missing evidence or explicit review. Independent responsibilities cannot compensate for one another. Source inspection, executed synthetic results and proposed operations remain distinct.

## D1 Native characters

**Source evidence:** Source PDF bytes/native stream and rendered page; frozen parser version.

**Input condition:** Usable native characters exist; otherwise scan/OCR branch.

**Candidate mechanism:** Native extraction and visual grouping (Docling §3.1–3.3); recognition for scans (MinerU §3.2); anchoring (olmOCR §2).

**Required transformation:** Retain source characters with role/page offsets; record recognized text separately.

**Verification:** Compare protected characters and reading order against source; record modality and disagreements.

**Failure or undetermined:** Fail on a protected-character change; undetermined if source/encoding cannot be inspected.

**Claims not established:** Neither correct roles nor accessible interaction follows.

**Existing synthetic application:** Original authored JSON/worksheet only, not a parsed PDF. Unicode and blanks retained (T05–T06); actual PDF/OCR recovery undetermined.

## D2 Instructional roles

**Source evidence:** Instruction, statement, hint, example, references and page evidence.

**Input condition:** Role-bearing fields or regions can be associated with a source exercise.

**Candidate mechanism:** Activity model and explicit role mapping rather than generic text labels.

**Required transformation:** Map role to named target field, preserve missing/null distinctions and unsupported-field policy.

**Verification:** Compare each reconstructed field and key presence against source envelope.

**Failure or undetermined:** Reject unknown roles/fields; undetermined if source role assignment is ambiguous.

**Claims not established:** Exact field copying does not establish correct pedagogical role assignment.

**Existing synthetic application:** Explicit mapping and exact envelope equality (T07); null (T21) and absence (R37) are separate assertions. Roles are author-specified, not inferred.

## D3 Word banks and intentional errors

**Source evidence:** Ordered source labels and original punctuation, blanks and intentional errors.

**Input condition:** Bank consists of strings; embedded image syntax in labels is outside this prototype subset.

**Candidate mechanism:** Structured sidecar plus native text, with explicit consistency invariant.

**Required transformation:** Join labels with newline into native autre; retain original list; perform no spelling correction.

**Verification:** Require native autre == newline(sidecar.labels); reconstruct and compare fixed source digest.

**Failure or undetermined:** Reject bank/sidecar mismatch or unsupported image markup; newline collision prevents native-only inversion.

**Claims not established:** Self-stored digest provides no authentication against coordinated alteration.

**Existing synthetic application:** T04/T24 show retention and collision; R25/R26/R40 reject inconsistencies; R27/R28 reject image syntax in labels.

## D4 Visual identity and ownership

**Source evidence:** Crop ID, bytes/hash, source document/page and owning exercise.

**Input condition:** Image syntax appears in one of five supported scalar text fields; other accepted channels are typed or rejected.

**Candidate mechanism:** Explicit crop-to-target mapping and file/digest/owner checks.

**Required transformation:** Translate supported references; retain reverse mapping and document/page/owner context.

**Verification:** Resolve every accepted reference to actual bytes; compare digest/declared ownership; inspect semantic association separately.

**Failure or undetermined:** Reject missing, malformed, wrong-owner/digest references; semantic relevance undetermined without source adjudication.

**Claims not established:** Manifest consistency is neither independent provenance authentication nor visual accessibility.

**Existing synthetic application:** Original SVG supplied; existing asset tests and R29–R39 cover scoped rejection/metadata checks. No semantic-image or browser test.

## D5 Classification provenance

**Source evidence:** Class label, vocabulary/version and manual/imported/predicted origin with run record if predicted.

**Input condition:** A supplied class belongs to fixed vocabulary; its origin is recorded.

**Candidate mechanism:** Versioned category routing and explicit provenance retention.

**Required transformation:** Retain source class and origin separately from classifier input strings.

**Verification:** Check membership/origin; inspect actual consumer input construction and compare versions.

**Failure or undetermined:** Reject unknown/unattributed class; prediction quality undetermined without predictions and labels.

**Claims not established:** Retaining an imported label does not validate a prediction or strategy suitability.

**Existing synthetic application:** CliqueEcrire is synthetic-manual; T13/T16–T18/T22 (vocabulary, provenance and actual consumer inputs). No classifier inference or strategy execution.

## D6 Structured output

**Source evidence:** Exact schema/model bytes, JSON body, version and validation environment.

**Input condition:** Output type/version and validator identity are known.

**Candidate mechanism:** Grammar constraints during generation or independent post-generation strict/model checks.

**Required transformation:** Parse without repairing, validate strict schema and model separately; compare before/after serialization if claimed.

**Verification:** Recompute per-body verdicts from authorized ZIP inputs; retain content identity and duplicate filenames.

**Failure or undetermined:** Fail unsupported version or invalid structure; unknown generating release remains undetermined.

**Claims not established:** Parser acceptance does not establish retained fields, correct content or renderability.

**Existing synthetic application:** Actual extraction model validates mapped native payload; separate original schema fixtures pass seven expectations. No adapted body is generated from this synthetic source.

## D7 Interactive rendering

**Source evidence:** Adapted JSON, asset URLs, exact renderer/browser and interaction/access configuration.

**Input condition:** A complete renderable output and assets are available.

**Candidate mechanism:** Typed controls and rendering; WCAG2.2 criteria 1.1.1, 2.1.1, 2.4.3, 4.1.2.

**Required transformation:** Resolve assets, construct controls and preserve authorized learner operation.

**Verification:** Exercise keyboard/focus/state behavior and inspect pedagogical equivalence against source.

**Failure or undetermined:** Fail missing/broken controls; undetermined without renderer/assets or expert task judgment.

**Claims not established:** JSON acceptance does not establish WCAG conformance, usability or learning benefit.

**Existing synthetic application:** Undetermined: isolated converter does not produce adapted JSON/HTML or execute a browser.

## D8 Approval and release

**Source evidence:** Review events, reviewer identity/authority, exact approved output hash and export event.

**Input condition:** Release policy and responsible reviewer are identified.

**Candidate mechanism:** Version-linked approval gate; distinguish observed UI controls from enforced release.

**Required transformation:** Bind approval to exact corrected version; retain omissions and rejection reasons in release ledger.

**Verification:** Check exported version against approved version and attempt policy-defined unapproved release.

**Failure or undetermined:** Fail release/approval mismatch; undetermined without ledger or executable gate.

**Claims not established:** Approval records do not establish expert reliability, accessibility or learning effects.

**Existing synthetic application:** Not executed. Historical source records approval without enforcing export gate; synthetic context supplies no approval event.

## Worked decision

For the original synthetic exercise, D2–D5 provide scoped representation checks; D1 checks character copying only after authoring, not PDF recovery; D6 checks the mapped extraction model, not generated adaptation. D7 and D8 are undetermined/not executed. Therefore release as an accessible exercise is not authorized by this example. Forty assertions are overlapping checks on one exercise and controlled mutations, not forty independent exercises. The document digest identifies original worksheet text, not PDF bytes. The sidecar is supplied metadata, not authenticated provenance.
