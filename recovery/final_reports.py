from pathlib import Path
import json,re,hashlib,collections,shutil,ast,difflib
R=Path(__file__).resolve().parents[1];O=R/'recovery';C=R/'peer_review_cycles/cycle1';B=R/'peer_review_cycles/baseline/baseline_snapshot'
v=json.loads((C/'verification.json').read_text());q=json.loads((R/'analysis/quality_checks.json').read_text());t=json.loads((O/'interface_validation/tests/results.json').read_text());d=json.loads((O/'deep_schema_results.json').read_text());sn=json.loads((O/'reproducibility/source_manifest.json').read_text());S=Path((O/'reproducibility/snapshot-path.txt').read_text().strip())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(f,s):p=R/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
assert t['passed']==t['total']==24 and d['accepted']==278
assert not v['rendered_link_errors'] and not q['overfull_boxes'] and not q['boundary_issues']
assert sha(R/'MALIN_Journal.pdf')==v['pdf_sha256']==sha(C/'MALIN_Journal_R1.pdf')
for row in sn['files']:assert sha(S/row['repository']/row['file'])==row['sha256']
# Frozen crop source supplements the existing precise claim register without new repository audit.
src=S/'latest/cropImages.py';tree=ast.parse(src.read_text(encoding='utf-8-sig'));loc='; '.join(f'{n.name}:{n.lineno}–{n.end_lineno}' for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.ClassDef)))
p=O/'reproducibility/CLAIM_TO_CODE_EVIDENCE.md';s=p.read_text();s+=f'\n| Crop file and identifier handling | latest | cropImages.py | {loc} | `{sha(src)}` | Frozen-source inspection; synthetic asset-manifest checks exercise a separate explicitly named prototype, not YOLO. |\n';p.write_text(s,encoding='utf-8')
shutil.copy2(p,O/'release_candidate/CLAIM_TO_CODE_EVIDENCE.md')
# No protected content or source code is published. These files are only local preparation.
for p in (O/'release_candidate').rglob('*'):
 if p.is_file() and p.suffix in ['.json','.py','.md','.txt','.csv']:
  assert not re.search(rb'C:[\\/]+Users[\\/]+lasheb',p.read_bytes()),p
# Actual finite suite counts, not duplicated across packaging reruns.
findings={
'R1-F1':('CRITICAL','PARTIALLY RESOLVED','Verified Review fields/heading structure restored; separate graphical abstract exported; author/type/LaTeX approval still required.','sections/frontmatter.tex; main.tex; PRIVATE_SUBMISSION_BLOCKERS.md'),
'R1-F2':('MAJOR','RESOLVED','S1 lists all 28 items and actual searches/overlap/exclusion/stopping rationale; no fabricated screening counts.','sections/review_design.tex; supplementary/MALIN_documentary_inventory.csv; MALIN_review_selection_protocol.md'),
'R1-F3':('MAJOR','RESOLVED','Framework gains executable selected-subset converter, actual model counterexample, sidecar collision/round trip and explicit proposed pedagogical/release criteria.','latest_implementation.tex; evaluation.tex sec:interfacevalidation; recovery/interface_validation/'),
'R1-F4':('MAJOR','PARTIALLY RESOLVED','Exact rules/loader/digests, code and content-free identity ledger prepared and portable checker executed. Original input/source access and public release remain permission-dependent.','supplementary/MALIN_reproduction_specification.md; recovery/release_candidate/'),
'R1-F5':('MAJOR','PARTIALLY RESOLVED','33 relevant source files frozen with hashes, Git state, dependencies/prompts and prior-manifest concordance; public/controlled external access not approved.','recovery/reproducibility/'),
'R1-F6':('MINOR','RESOLVED','Specifications name review questions and resources without generic documented-integration claim; historical/latest separation retained.','sections/frontmatter.tex'),
'R2-F1':('MAJOR','RESOLVED','Single multimodal Gemini versus sequential local model requests/merge stated; table comparison identified as complete configurations.','sections/components.tex; evaluation.tex'),
'R2-F2':('MAJOR','RESOLVED','Exact latest word-bank-prefixed input and historical pair distinguished; real latest consumer tested, mismatch retained.','sections/components.tex; tests T17/T18'),
'R2-F3':('MAJOR','PARTIALLY RESOLVED','Private byte identity and relevant working files recovered; no fabricated public release or DOI.','recovery/reproducibility/source_manifest.json'),
'R2-F4':('MAJOR','PARTIALLY RESOLVED','Executable checker/package, exact model-block recovery and content-free cohort manifest supplied locally; protected archive access remains external.','recovery/release_candidate/; deep_schema_results.json'),
'R2-F5':('MINOR','RESOLVED','Source-defined F1, spatial image recall, crop existence and ownership separated; missing scoring details stated adjacent to original scores.','sections/evaluation.tex Hybrid extraction results'),
'R3-F1':('MAJOR','RESOLVED','Proposed pass/fail/undetermined record, critical failures, adjudication and denominator treatment specified; no reliability validation claimed.','sections/evaluation.tex Proposed end-to-end evaluation'),
'R3-F2':('MAJOR','RESOLVED','Original recall-versus-menu and construction-versus-reordering examples show limits on widget substitution; expert judgment retained.','sections/discussion.tex Pedagogical fidelity'),
'R3-F3':('MAJOR','RESOLVED','Proposed reviewer-owned release ledger reconciles expected/selected/rejected/omitted/undetermined records; distinguished from reference export implementation.','sections/workflow.tex Execution/failures/export'),
'R3-F4':('MINOR','RESOLVED','Task/control functional inspection scope and environment recorded; WCAG2.2 cited without conformance claim.','sections/evaluation.tex final prospective paragraph'),
'R3-F5':('MINOR','PARTIALLY RESOLVED','Verified Review structure/fields aligned; current full Guide and acceptable LaTeX equivalence remain unconfirmed.','frontmatter.tex; policy/VERIFIED_METHODSX_CRITERIA.md'),
'R4-F1':('MAJOR','RESOLVED','Incorrect block-hash label corrected to full-module identity; distinct normalized block hash and exact extraction/import recipe verified.','supplementary/MALIN_reproduction_specification.md; deep_schema_results.json'),
'R4-F2':('MAJOR','RESOLVED','Reported versus unrecovered 791-exercise scoring, modality, overlap and configuration information explicitly distinguished; no controlled superiority invented.','sections/evaluation.tex Hybrid extraction results'),
'R4-F3':('MAJOR','PARTIALLY RESOLVED','Exact bounds/JSON identity/loader specified, content-free manifests and runnable checks packaged/tested; input permission/release still open.','recovery/release_candidate/; supplementary/MALIN_reproduction_specification.md'),
'R4-F4':('MINOR','RESOLVED','All composite differences quantified as below.0006 and rounding-compatible; heuristic-weight warning retained.','sections/evaluation.tex; recovery/numerical_checks.json')}
headers=[]
for p in (C/'reviews').glob('*.md'):headers+=re.findall(r'### (R[1-4]-F\d+)\s*[—–-]\s*(CRITICAL|MAJOR|MINOR)',p.read_text(encoding='utf-8'))
assert len(headers)==20 and {x[0] for x in headers}==set(findings)
for k,sev in headers:assert sev==findings[k][0]
status=collections.Counter(x[1] for x in findings.values());severities=collections.Counter(x[0] for x in findings.values())
lines=['# R1 point-by-point responses — completed revision','','Four independent AI reports were completed before any manuscript revision. This matrix uses actual numbered findings; no R2 was executed. RESOLVED refers to the scoped correction, not new empirical validation or author approval. PARTIALLY RESOLVED retains the original severity and missing evidence.','','| Finding | Severity | Status | Evidence-based response and remaining condition | Actual location |','|---|---|---|---|---|']
for k,(sev,st,resp,loc) in findings.items():lines.append(f'| {k} | {sev} | {st} | {resp} | {loc} |')
lines+=['',f'Actual counts: {dict(severities)}; {dict(status)}. No finding removed or merged away. Evidence scope expanded with user-authorized recovery work, not a second review panel.']
put('peer_review_cycles/cycle1/REVIEWER_RESPONSES_CYCLE1.md','\n'.join(lines))
claude=[
('M1','RESOLVED WITHIN TARGETED REVIEW SCOPE','Truthful original/update searches, 28-item inventory, criterion matrix across parsing/constraints/access responsibilities; no exhaustive review claim.','2.1–2.2; Table2; S1','Selection is targeted; broad utility/coverage not empirically established.'),
('M2','PARTIALLY RESOLVED','33-file private content-addressed source snapshot, exact hashes/Git state/dependencies/prompts, claim/function locators; prior11-file identity matches.','2.1,2.4.3, availability; reproducibility/','No public deposit/DOI, verified license release or accessible complete production release.'),
('M3','RESOLVED FOR REQUESTED MINIMUM; BROADER VALIDATION OPEN','24/24 finite checks: actual model type rejection, type-only defaults, explicit mapping/sidecar, native word-bank collision, exact round trips and negative asset/version/class tests.','2.4.3; Fig2(b); 2.8.4; interface_validation/','One exercise with mutations; not all contracts, production interchange, real-exercise fidelity or accessibility.'),
('M4','PARTIALLY RESOLVED','Pinned2.10.6 accepts278/278; property records/occurrences and serialization absence measured; P52 variants separated; only3v2; abstract no longer headlines225/278.','2.6.2,2.8.5; Table7; EXPORT_SCHEMA_DEEP_VALIDATION.md','Generating release/source/review provenance, assets and renderer execution remain unavailable.'),
('M5','RESOLVED AS A CLAIM-BOUNDARY CORRECTION','Title now Review-Enabled Adaptation; real controls retained, non-gating export explicit, prospective manual release ledger not described as production behavior.','Title/abstract;2.7;Fig2;Discussion','No evidence every export was reviewed; no mandatory software gate or measured supervision benefit.'),
('M6','PARTIALLY RESOLVED','Common-weight harmonic concavity and rounding checked; hybrid exact arithmetic compatible with rounding; no raw predictions recovered; detector versions distinguished.','2.8.2,2.8.6; NUMERICAL_EVIDENCE_RECONCILIATION.md','ICALT tuple, majority population and thesis one-example difference need source data/author investigation.'),
('M7','PARTIALLY RESOLVED','Code, literal assertions, exact source locators, machine outputs and prepared content-free package support repeatable checking; AI use remains disclosed.','Availability/AI statement; S2; tests/results.json','Human verification/signoff is not established; AI reviewers do not substitute for it.'),
('M8','PARTIALLY RESOLVED','Review direction retained; alternative-method comparison/prototype foregrounded; operational prose condensed; verified Review fields and element/word limits respected.','Front matter/Method details/Conclusion; REVIEW_SCOPE_AND_ARTICLE_TYPE.md','Current full Guide/LaTeX equivalence and editorial suitability require confirmation; no verified page cap.')]
lines=['# Response to the author-transmitted Claude review','','The complete report was read from the author message on 16 November2026. It is an external AI-assisted diagnostic, not official peer review. Its subjective acceptance probabilities are not adopted. Each scientific objection was checked against evidence; the triage precedes implementation.','','| Issue | Status | New verified evidence/response | Manuscript or evidence location | Remaining risk |','|---|---|---|---|---|']
for row in claude:lines.append('| '+' | '.join(row)+' |')
minor=[('1','Previously published versus new evidence explicitly separated in abstract; new deterministic result foregrounded.'),('2','Retained precise source-version PDF locators as a traceability choice; no local analysis path presented as public data. Section/table locators used when known. Not a scientific error.'),('3','2019 clarified as edition labels; platform adaptation identifier removed; working-source identity retained where scientifically necessary.'),('4','Crop predicate retained for source consistency; endpoint now handles dependence/undetermined cases and has proposed rubric; no metric validation claimed.'),('5','Composite recomputation and multiplicative ID-recall penalty stated.'),('6','No unverifiable29-to32 mapping invented; exact two input constructions and missing checkpoint/vocabulary correspondence stated.'),('7','Added cached record-level control counts; splitWordInput remains absent. No occurrence/success denominator confusion.'),('8','Comparative spatial/structural architectures named/cited; categorical unsupported claim removed.'),('9','New24-case suite has every literal assertion/output. Older dummy check remains separately attributed; not counted as part of new suite.'),('10','Prospective protocol tightened and given pass/fail/undetermined/release rules; retained necessary endpoint/effort/access distinctions.'),('11','Fig1 remains explicitly published-method reconstruction; Fig2 now includes isolated converter panel. Exact working-source differences remain adjacent, without adding an eleventh element.'),('12','Access restrictions remain; exact private identity improves reviewability without pretending references are openly recoverable. Selection matrix explains representativeness limits.'),('13','Operational prose condensed; scope qualifications retained where removal would change claim meaning. No internal task/audit narration reintroduced.'),('14','Data/code availability and ethics-related private checklist retain third-party export/source permission limits.')]
lines+=['','## Minor comments, individually addressed','','| Comment | Disposition |','|---|---|']+[f'| {a} | {b} |' for a,b in minor]
put('recovery/CLAUDE_REVIEW_RESPONSE_MATRIX.md','\n'.join(lines))
blockers='''# Private final submission blockers

This package is not administratively ready for submission and is not certified accepted by MethodsX.

1. Human authors must confirm authorship/order/affiliations/correspondence, CRediT, interests, manuscript-specific funding/funder role, ethics/reuse wording, scientific review and final responsibility. No statement of approval or absence of interests has been invented.
2. Confirm the current MethodsX Review route and acceptance of the LaTeX-equivalent package. Official Guide returned403; accessible official templates inform the alignment but do not guarantee eligibility. The23-page objection is not a verified rule. Current paper has26pages/tenelements.
3. Approve any public/controlled release and rights/licenses for source, prompts, schemas, snapshots, original archives and derived manifests. Local release_candidate excludes third-party source/textbook bodies. No public deposit or DOI exists. Original input access remains required for exact cohort repetition.
4. Recover original ICALT predictions/metric definitions, the image-majority evaluation population and thesis filtering/version ledger. Investigate possible errata without silently correcting original published values. Arithmetic alone does not identify the replacement values.
5. Do not claim a production latest-extraction-to-Patty trace: the new prototype is isolated, requires a sidecar, and does not import classes into the production classifier or resolve real asset storage. A matched frozen source→class→strategy→body→correction/approval→HTML record is still absent.
6. Do not claim general contract correctness from24finite checks. Broader schema/style/asset cases, real-exercise utility, classifier behavior, rendering, pedagogical fidelity, review effort, functional accessibility and learner outcomes need their own appropriately scoped evidence before stronger claims.
7. The 278-body cohort remains convenience artifacts with unknown generation provenance. Only3v2 records preclude broad version comparisons. Model serialization absence is measured; browser rendering loss and benefit are not.
8. Review the AI declaration and explanatory-vector/graphical-abstract policy, recover tool versions where possible and complete actual human oversight. Neither the four AI R1 reports nor the final self-diagnostic is human scientific signoff.

Essential author actions: approve the scoped Review and verify all scientific text/code; complete declarations and permissions; establish usable artifact access; resolve or formally explain prior numerical reporting conflicts; seek editorial format confirmation. New learner experiments are required only if learner-effectiveness claims are added. No acceptance probability is assigned.
'''
put('recovery/FINAL_SUBMISSION_BLOCKERS.md',blockers)
report=f'''# Evidence-driven manuscript revision report — R1 only

## Completed work
The current23-page baseline was preserved, then four genuinely separate AI reviewer contexts completed R1 reports before manuscript editing. The author subsequently cancelled R2 and provided the full Claude review plus recovery instructions. No R2 reviewers or second review–revision cycle were run. This recovery supplies the scientific revision of R1.

New evidence comprises a33-file private source snapshot (ID `{sn['snapshot_id']}`), actual isolated source models/functions,24/24 deterministic synthetic assertions including a native serialization collision, pinned Pydantic2.10.6 validation of278cached identities, per-property serializer effects and duplicate-filename investigation. These results are saved in exact machine outputs; earlier archive/corpus inventories were not regenerated. No external inference, database write, untrusted HTML execution, model training, new learner experiment or publication occurred.

The revised title is “MALIN: Preserving Textbook Exercises across Extraction, Classification and Review-Enabled Adaptation”. Review direction remains unchanged. The abstract explicitly separates prior component performance from new finite interface tests; the278analysis is supporting descriptive evidence. The main paper adds criterion-based method comparison, exact classifier input distinctions, single-versus-two-step VLM prompting, the isolated conversion procedure/results, a prospective educational rubric and delivery ledger, source/numeric qualifications and real S1/S2 content-free supporting materials. Figure2(b) depicts the prototype, not deployment. The three original equations and original experimental table bodies are unchanged.

Five newly cited primary sources are verified: Donut ECCV2022 (Springer/ECVA), Nougat ICLR2024 (official proceedings), olmOCR v1 (arXiv preprint), grammar-constrained decoding EMNLP2023 (ACL/DOI), and WCAG2.2 2024 (W3C Recommendation). No DOI was guessed. Marker/EPUB documentation is examined in the supporting matrix without inventing peer-reviewed status or performance claims.

## Limits and adjudication
The raw English object is rejected by the historical literal type. The silent-loss counterexample is specifically the type-only translation; the revision corrects the broader wording. A native-payload collision demonstrates why the sidecar is necessary for structured labels. Imported class/source context are retained in the envelope but are not imported into production records. These distinctions prevent treating the prototype as a deployed full-chain converter.

The full-module hash was previously mislabeled as the isolated block hash; it is now corrected with both exact objects and loader recipe. ICALT common-weight averaging cannot explain the reported F1 excess, but replacement scores remain unknown. Hybrid composite differences below.0006 are rounding-compatible. The majority baseline and thesis count remain unresolved without data; coauthorship was not treated as access evidence.

## Technical verification
Final PDF:26pages, {q['pdf_bytes']}bytes, SHA-256 `{v['pdf_sha256']}`.28bibliographic identities,83citation commands,14source cross-reference commands and114actual internal links checked with zero errors. No undefined references/citations or overfull boxes. All26pages rendered; entire text and all five contact sheets reviewed. Abstract181words, Background386words, Conclusion189words; ten article elements including the graphical abstract. Final small wording/control-count changes were checked again in their rendered pages. The installed TeX update notice is not a build failure.

Recoverable baseline, exact source diff, source snapshot, bibliography, build artifacts, reading text and renderings are under peer_review_cycles/cycle1 and baseline. MALIN_Journal.pdf, cycle1/MALIN_Journal_R1.pdf and recovery/MALIN_Journal_Recovery.pdf are identical final content. Source repositories and original28PDFs remain unchanged. No manuscript TODO/status/reviewer dialogue introduced.

## Issue outcomes
R1:20issues (1critical,14major,5minor);13resolved within their scoped requirements and7partially resolved;0ignored. The response matrix preserves original severity. Claude M1/M3/M5 are addressed within the explicitly bounded requested minimum/claim scope; M2/M4/M6/M7/M8 retain access, provenance, original-data, human-approval or journal-confirmation limits. See the detailed matrix rather than interpreting these labels as approval.

Remaining blockers are in FINAL_SUBMISSION_BLOCKERS.md. This is a stronger candidate for external human evaluation, not a submission-ready or accepted article.
'''
put('recovery/MANUSCRIPT_REVISION_REPORT.md',report);put('peer_review_cycles/cycle1/REVISION_REPORT.md',report)
adversarial='''# Final focused adversarial diagnostic — recovery/R1

This single final check was performed by the coordinating/revising assistant after the evidence work. It is NOT a fresh independent panel, human peer review or R2. No extra reviewer agent was launched.

## Diagnostic findings and corrections
- Checked raw discriminator behavior against the actual model: unmodified English rejects; only a type-only partial conversion silently defaults fields. Corrected the generic direct-handoff sentence accordingly.
- Challenged the claim that the sidecar is necessary: added a pre-specified counterexample before execution, with two distinct allowed word-bank lists yielding identical native text. T24 passes with distinct sidecars and exact round trips. This tests non-injectivity rather than assuming it from a missing field name.
- Checked stage claims after adding the prototype: production integration/class import/real image storage are still unverified. Explicitly differentiated selected-subset experiment, proposed release policy and historical source mechanisms.
- Verified full-module versus model-block objects and the source loader, pinned dependency version and serialization versus rendering boundary. Portable checker runs agree with recorded finite-cohort outcomes.
- Checked new literature attribution: primary source versions/statuses named; NR never means system inability. No cross-system leaderboard or universal novelty inferred.
- Checked numbers: original experimental table bodies/equations preserved; new counts derive from executed outputs/cached records; rounding-compatible composite differences no longer framed as a substantive contradiction.
- Checked review scope/template/length: ten elements and verified word limits; no invented23-page rule, accepted LaTeX equivalence, authorship or declarations.

## M1–M8 disposition
The issue-by-issue original concern, new evidence, actual manuscript location and remaining risks are in CLAUDE_REVIEW_RESPONSE_MATRIX.md. Resolution is not inferred from rewriting alone: M3 has executable model/consumer evidence; M2 has frozen bytes; M4 has a pinned-version/serialization check; M6 has explicit arithmetic/conditional bounds. Public release, generating provenance, original-prediction reconciliation and human signoff remain open.

## Conclusion of the diagnostic
No fatal contradiction was found in the scoped methodological Review after these corrections. This is not a statistical proof, comprehensive source audit or independent replication of prior model experiments.24synthetic checks do not establish general correctness, pedagogical fidelity or accessibility. The remaining blockers prevent a submission-readiness claim. R2 remains cancelled.
'''
put('recovery/FINAL_ADVERSARIAL_REVIEW.md',adversarial)
assessment=f'''# Final scientific assessment — R1 plus authorized recovery only

The original two-cycle request was superseded by the author's explicit “ne fait pas r2”. Only R1 was executed; there is no R2 report/PDF or second-round acceptance claim.

## Contribution and suitability
The transferable contribution is a targeted critical preservation framework, now supported by an original tested interface example and serializer analysis. Already published MALIN algorithms/scores remain prior work. The new example is an isolated selected-subset converter with necessary sidecar and explicit rejection policy, not a production integration or validated accessibility intervention. Review is the defensible direction; implementing a small converter does not automatically justify a Method Article. Current complete Guide/format acceptance remains unverified.

## Reproducibility and validation
Exact selected source bytes, dependencies, prompts, schema/model hashes and function locators are privately frozen. Original synthetic fixture/tests and a content-free portable checker are prepared and executed locally; protected inputs/source permissions still govern external reproduction.24/24 finite assertions pass. The original225/278 strict result remains descriptive;278/278acceptance agrees across2.14.3 and pinned2.10.6. Specific extra fields disappear during serialization; no browser result is claimed. Full-chain provenance, pedagogical reliability, correction effort, accessibility and learner benefit remain unvalidated.

## Actual review outcomes
Four independent AI contexts produced reports with20substantive numbered issues: {dict(severities)}. Actual response status: {dict(status)}. Each report and response is preserved. All four independently chose ACCEPT WITH TEXT REVISION under requested legacy categories, conditional on the narrow Review scope. This is simulated AI-assisted evaluation, not MethodsX or human peer review. Claude's external author-transmitted report recommended major revision; its subjective acceptance probabilities are not adopted. Final coordinating diagnostic found no basis to manufacture stronger claims or certify submission readiness.

## Final simulated coordinating recommendation
ACCEPT WITH TEXT REVISION for the bounded Review claim, subject to the unresolved publication/administrative requirements. This is not acceptance of the current submission package or a forecast of editorial acceptance. The remaining critical format/approval item remains partially resolved; neither prose nor the deterministic demo closes it.

## Essential author actions
Complete real human scientific review/declarations; approve rights and usable artifact access; obtain editorial confirmation of Review format/LaTeX equivalence; investigate original metric/count inconsistencies; retain the absence of production and learner-effectiveness claims unless new evidence is supplied. See recovery/FINAL_SUBMISSION_BLOCKERS.md.
'''
put('peer_review_cycles/FINAL_SCIENTIFIC_ASSESSMENT.md',assessment)
shutil.copy2(R/'MALIN_Journal.pdf',O/'MALIN_Journal_Recovery.pdf')
shutil.copy2(C/'source_changes.diff',O/'source_changes.diff')
# Refresh exact release manifest after final packaging checks, excluding its own hash.
D=O/'release_candidate';release=[{'path':str(p.relative_to(D)),'sha256':sha(p)} for p in sorted(D.rglob('*')) if p.is_file() and p.name!='release_manifest.json' and '__pycache__' not in p.parts]
(D/'release_manifest.json').write_text(json.dumps(release,indent=2),encoding='utf-8')
# Remove incidental bytecode from sharing scope by documenting the manifest as allowlist, not wildcard publication.
put('recovery/release_candidate/RELEASE_APPROVAL_CHECKLIST.md','''# Local release approval checklist

Do not publish this directory automatically. The release_manifest.json is the content allowlist; exclude incidental bytecode/cache files. Author-review original code/tests/documentation, third-party source licensing/access, cohort-manifest permission and archive access route. No third-party source, protected exercise body, model weights or credentials is intentionally distributed here. Review the original fixture's educational wording; it is a technical counterexample, not a learner-validated task. Confirm final scientific/AI declarations and choose an actual permitted deposit/link if releasing. No DOI or public access is represented as already existing.
''')
verification={'pdf_sha256':v['pdf_sha256'],'pages':v['pages'],'pdf_bytes':q['pdf_bytes'],'baseline_pdf_sha256':sha(B/'MALIN_Journal.pdf'),'r1_only':True,'r2_cancelled':True,'independent_r1_reviewers':4,'r1_issue_counts':dict(severities),'r1_response_counts':dict(status),'synthetic_tests_passed':t['passed'],'synthetic_tests_total':t['total'],'snapshot_id':sn['snapshot_id'],'snapshot_files_verified':len(sn['files']),'pinned_pydantic':d['pydantic_version'],'pinned_acceptance':{'numerator':d['accepted'],'denominator':d['total']},'reference_count':v['reference_count'],'rendered_links_checked':v['rendered_links_checked'],'rendered_link_errors':v['rendered_link_errors'],'overfull_boxes':q['overfull_boxes'],'boundary_issues':q['boundary_issues'],'published_equations_and_result_tables_preserved':json.loads((C/'preservation.json').read_text()),'all_original_pdf_hashes_unchanged':all(x['unchanged'] for x in q['source_hashes']),'full_pdf_pages_read_and_visually_checked':list(range(1,v['pages']+1)),'public_release_performed':False,'human_author_approval_confirmed':False,'administratively_submittable':False}
(O/'FINAL_VERIFICATION.json').write_text(json.dumps(verification,indent=2),encoding='utf-8')
put('recovery/CHECKPOINT.md','''# Recovery/R1 final checkpoint — 16 November2026

Stages A–E completed within the explicitly bounded scientific scope. Four independent R1 reports, editorial synthesis, point responses, revised sources, clean build, verified final PDF, deterministic interface example, targeted schema/numerical checks, selection/comparison and one coordinating final adversarial diagnostic exist. R2 was explicitly cancelled and was not run.

Final authoritative artifacts: recovery/MALIN_Journal_Recovery.pdf, MANUSCRIPT_REVISION_REPORT.md, CLAUDE_REVIEW_RESPONSE_MATRIX.md, FINAL_ADVERSARIAL_REVIEW.md, FINAL_SUBMISSION_BLOCKERS.md and FINAL_VERIFICATION.json. R1 PDF/source snapshot/response matrix retained under peer_review_cycles/cycle1. Original baseline retained. No ongoing task remains except author-dependent publication decisions/evidence identified in the blockers. Do not restart tests/audits or create a second review panel on resumption without a new request.
''')
put('peer_review_cycles/CHECKPOINT.md','''# R1 completed; R2 cancelled by author

Baseline preserved. Four independent R1 reviews completed before editing. Editorial synthesis,20issue responses, evidence-driven revision, source snapshot/diff, verification and MALIN_Journal_R1.pdf completed. Additional Claude-directed recovery supplies actual deterministic evidence. No R2 reviewers/reports/PDF were produced. See recovery/FINAL_VERIFICATION.json and FINAL_SCIENTIFIC_ASSESSMENT.md. Do not resume the superseded two-cycle mission.
''')
for name in ['MANUSCRIPT_STATUS.md','TODO_SCIENTIFIC.md','README.md']:
 p=R/name;old=p.read_text(encoding='utf-8-sig');prefix='''> Mise à jour du 16 novembre 2026 : R1 et la récupération scientifique sont terminés ; R2 a été annulé à votre demande. Le PDF courant contient26pages. Les nouveaux résultats sont24contrôles synthétiques déterministes et la vérification ciblée des278artefacts avec Pydantic2.10.6. Il ne s’agit pas d’une validation de la chaîne de production. Voir recovery/MANUSCRIPT_REVISION_REPORT.md, FINAL_VERIFICATION.json et FINAL_SUBMISSION_BLOCKERS.md pour l’état actuel ; les notes suivantes conservent l’historique antérieur.

''';p.write_text(prefix+old,encoding='utf-8')
# Preserve source snapshots as read-only evidence objects after all verification.
for base in [S,R/'peer_review_cycles/baseline/baseline_snapshot',C/'source_snapshot']:
 for p in base.rglob('*'):
  if p.is_file():p.chmod(p.stat().st_mode & ~0o222)
print(json.dumps({'final_pdf_sha256':v['pdf_sha256'],'r1_issues':len(findings),'response_status':dict(status),'claude_major_issues':len(claude),'r2':'not run'},indent=2))

