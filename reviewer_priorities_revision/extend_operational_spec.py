from pathlib import Path
import csv, io, json
R=Path(__file__).resolve().parents[1];O=R/'reviewer_priorities_revision'
P=R/'supplementary/MALIN_method_decision_procedure.md'
old=P.read_text(encoding='utf-8')
assert old==(O/'baseline/supplementary/MALIN_method_decision_procedure.md').read_text(encoding='utf-8')

protocol='''## Application record and declared scope

Before assessment, identify the source document/exercise and candidate output revision by permitted stable identifiers and digests. Freeze the relevant parser, schema, classifier vocabulary, generator/provider, prompt/settings revision and renderer configuration; unavailable values stay unknown. Record the source modality, permitted processing/reuse and the intended learner operation. Establish the applicable review/release policy and mandatory checks before inspecting whether the candidate passes. A declared scope cannot omit a required educational check merely because its evidence is unavailable.

For each rule, retain: input representation; comparator identity/version; required evidence and its location; verification operation; subcheck outcomes; reason; assessor role/competence and authority; timestamp; exercise/output revision; unresolved evidence request; supported conclusion and excluded claims. A blank record template accompanies this specification. Raw protected content need not be published: use authorized local references, permitted hashes and an access procedure. A hash identifies supplied bytes, not their legitimacy or an authenticated author.

## PASS / FAIL / UNDETERMINED aggregation and adjudication

Apply the outcome policy to mandatory subchecks first, then to rules, then to the declared exercise/release scope. An established FAIL prevents a global PASS; report FAIL with its comparator and the exact violation even if other checks are unknown. If no required check fails but mandatory evidence is missing or unresolved, return UNDETERMINED. PASS requires every applicable mandatory check to pass. Truly non-applicable subchecks require a source-specific reason and an authorized scope decision; they remain listed and are not converted into technical passes. Missing images, missing review or an unavailable browser are evidence gaps, not automatic non-applicability. If applicability itself is unresolved, the affected decision is UNDETERMINED.

An expert can resolve an unknown when adequate source/task evidence and relevant competence are available; record the evidence, role, authority, scope, exercise/version, judgment and reasons. Adjudication retains initial disagreements, the adjudicator's decision and the resulting comparator. It cannot replace missing evidence with confidence, override a known protected-content violation without a legitimately revised task authorization, or retrospectively redefine the learning objective to fit the output. Corrections create a new candidate revision and require affected checks to be repeated; untouched checks may be carried forward only with explicit dependency/version evidence. No expert assessments have been executed for this extension.

Report a verdict with its scope: a model/field subcheck PASS does not imply a complete-rule PASS or an authorized accessible release. The original worked fixture remains globally UNDETERMINED for complete exercise adaptation because PDF recovery, pedagogical authorization, rendered interaction and release evidence are absent. This is an operational decision policy, not a validated pedagogical score, assessor-reliability estimate or learning-effect measure. It introduces no numerical tolerance or compensating average.

'''
old=old.replace('## D1 Native characters',protocol+'## D1 Native characters',1)
extra={
'D1':('Acquire the original stream and rendered page; establish an ordered source transcription, adjudicating encoding/reading-order disagreements before comparing the candidate.','Exact protected-character/order preservation against that identified comparator; not correct inferred roles or generated pedagogy.','Source-to-target content checks are general. PyMuPDF/PDFMiner choices and named fixture assertions describe particular implementations.'),
'D2':('Obtain a qualified task specification and explicit role/part map; resolve ambiguities against the source and authorized educational objective.','Correspondence of required roles and an explicitly justified retention of the learner operation within the assessed scope; not learner effectiveness.','French field names and flat-field mappings are Patty-specific. Pedagogical authorization and role/part preservation are general.'),
'D3':('Recover the original ordered bank and boundaries; if conversion flattens them, obtain retained metadata or reject recovery claims.','Exact bank-list and declared target-join consistency; not correctness of words, prediction quality or source authenticity.','Newline joining into autre and an external sidecar are prototype/Patty-specific, not a universal required serialization.'),
'D4':('Acquire source page/crop references and an independently assessable ownership/task comparator; obtain a qualified visual-alternative decision where required.','Technical reference integrity only for passed Level A subchecks; a complete D4 PASS additionally needs task-aware evidence when applicable.','Marker grammar, crop stores and target URLs are implementation-specific. Identity, association and task-relevance evidence are general.'),
'D5':('Recover vocabulary/checkpoint/run or documented manual/import origin; obtain the override event and category/strategy justification when required.','Traceable retention of a decision under a known vocabulary; not classifier accuracy or a clinically personalized adaptation.','The fixed routing names and two input-string constructions belong to the examined implementations.'),
'D6':('Obtain the intended exact schema/model/version and raw body; compare strict/model/serialization outcomes under their separate purposes.','Only the explicitly passed syntax, schema, model or field-preservation checks; not rendering or pedagogical correctness.','Historical strict JSON Schema, permissive Pydantic and v1/v2 belong to specific reference contracts.'),
'D7':('Supply actual output/assets, renderer/browser and the D2 task authorization; record interactions and obtain qualified judgments for educational equivalence.','The tested interaction/access properties and authorized operation in the recorded configuration; not general WCAG conformance or learning benefit.','Patty component names and renderer APIs are local details; response behavior and meaningful task access are general obligations.'),
'D8':('Recover the applicable policy, qualified reviewer event, exact approved/exported revisions and complete omission ledger.','Release matches its recorded authorization and declared policy; not validity of every earlier judgment or educational effectiveness.','Historical Patty does not gate reference exports on approval. A manual release ledger is proposed, not retrofitted as an implemented gate.')}
for rule,values in extra.items():
 start=old.index('## '+rule+' ')
 nextpos=old.find('\n## D',start+1)
 if nextpos<0:nextpos=len(old)
 add='\n**uncertainty resolution:** '+values[0]+'\n\n**what PASS supports:** '+values[1]+'\n\n**general versus implementation-specific:** '+values[2]+'\n'
 old=old[:nextpos]+add+old[nextpos:]

detail='''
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
'''
old+=detail
P.write_text(old,encoding='utf-8')
(O/'D1_D8_OPERATIONAL_SPECIFICATION.md').write_text(old,encoding='utf-8')
(O/'PASS_FAIL_UNDETERMINED_POLICY.md').write_text('# Decision and adjudication policy\n\n'+protocol.split('## PASS / FAIL / UNDETERMINED aggregation and adjudication\n\n',1)[1],encoding='utf-8')

C=R/'supplementary/MALIN_preservation_decisions.csv'
rows=list(csv.DictReader(io.StringIO(C.read_text(encoding='utf-8'))));fields=list(rows[0])+['required_evidence_record','uncertainty_resolution','pass_support','implementation_scope']
for row in rows:
 key=row['id_and_responsibility'][:2];v=extra[key]
 row.update(required_evidence_record='Source/candidate identities and revisions; comparator; evidence locations; operations; subcheck verdicts; assessor role/authority; reasons; unresolved requests and claim scope. '+row['evidence_retained'],uncertainty_resolution=v[0],pass_support=v[1],implementation_scope=v[2])
buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=fields);w.writeheader();w.writerows(rows);C.write_text(buf.getvalue(),encoding='utf-8')

record={'status':'BLANK TEMPLATE — no assessment executed','source_document_id':None,'source_exercise_id':None,'source_revision_or_digest':None,'candidate_revision_or_digest':None,'policy_id_version':None,'task_record':{'objective':None,'learner_operation':None,'available_response_information':None,'protected_features':[],'authorized_transformations':[],'qualified_assessor_role':None,'evidence_references':[]},'generation_record':{'model_provider_identifier':None,'prompt_settings_revision_or_digest':None,'request_response_reference':None,'classification_origin_and_vocabulary':None},'decisions':[{'rule':f'D{i}','applicability':'UNRESOLVED','mandatory_subchecks':[],'comparator':None,'evidence':[],'operation':None,'outcome':'UNDETERMINED','reason':'Not assessed','assessor_role_authority':None,'uncertainty_resolution':None,'supported_conclusion':None} for i in range(1,9)],'release_record':{'approved_revision':None,'exported_revision':None,'review_event':None,'omitted_or_rejected_exercises':[]},'overall_outcome':'UNDETERMINED'}
(R/'supplementary/MALIN_preservation_record.template.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
W=R/'supplementary/MALIN_worked_decision.md'
with W.open('a',encoding='utf-8') as f:f.write('\n## Aggregate interpretation under the operational policy\n\nFor complete adapted-exercise delivery the fixture remains UNDETERMINED: technical subcheck passes cannot substitute for source-PDF recovery, qualified pedagogical authorization, actual rendered interaction or release events. No expert decision or new execution is supplied by the operational extension. NOT EXECUTED in the historical record is an evidence-status description, not a fourth decision outcome; an applicable mandatory unexecuted check is UNDETERMINED.\n')
print('S1 operational specification, structured decision records and policy extended; rule numbering and historical outcomes retained.')
