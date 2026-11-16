from pathlib import Path
import hashlib,json,shutil,difflib,re,subprocess,zipfile
R=Path(__file__).resolve().parents[1];O=R/'r2_corrections';B=O/'baseline';(O/'deliverables').mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.strip()+'\n',encoding='utf-8')
snapshot=Path((R/'recovery/reproducibility/snapshot-path.txt').read_text(encoding='utf-8').strip())
m=json.loads((R/'recovery/reproducibility/source_manifest.json').read_text(encoding='utf-8'))
sourcecheck=[{'path':x['repository']+'/'+x['file'],'hash_match':sha(snapshot/x['repository']/x['file'])==x['sha256']} for x in m['files']]
assert len(sourcecheck)==33 and all(x['hash_match'] for x in sourcecheck)
old=(B/'sections/evaluation.tex').read_text(encoding='utf-8');new=(R/'sections/evaluation.tex').read_text(encoding='utf-8')
eq=lambda t:re.findall(r'\\begin\{equation\}.*?\\end\{equation\}',t,re.S)
assert eq(old)==eq(new)
tables=lambda t:re.findall(r'\\begin\{table\}.*?\\end\{table\}',t,re.S)
assert tables(old)==tables(new),'Published evidence and export table content must remain unchanged'
assert (R/'references.bib').read_bytes()==(B/'references.bib').read_bytes()
assert (R/'main.tex').read_bytes()==(B/'main.tex').read_bytes()
quality=json.loads((R/'analysis/quality_checks.json').read_text(encoding='utf-8'))
cit=json.loads((O/'verification.json').read_text(encoding='utf-8'))
assert not quality['boundary_issues'] and not quality['overfull_boxes'] and not quality['unresolved_citations'] and not cit['rendered_link_errors']
assert sha(R/'MALIN_Journal.pdf')==cit['pdf_sha256']
shutil.copy2(R/'MALIN_Journal.pdf',O/'deliverables/MALIN_Journal_R2.pdf')
assert sha(R/'build/main.pdf')==sha(O/'deliverables/MALIN_Journal_R2.pdf')
final={'baseline_pdf_sha256':sha(B/'MALIN_Journal.pdf'),'final_pdf_sha256':sha(O/'deliverables/MALIN_Journal_R2.pdf'),'pages':quality['pdf_pages'],'frozen_source_files_verified':sourcecheck,'published_tables_unchanged':True,'evaluation_equations_unchanged':True,'references_bib_unchanged':True,'main_tex_unchanged':True,'all_28_original_pdfs_unchanged':all(x['unchanged'] for x in quality['source_hashes']),'rendered_links_checked':cit['rendered_links_checked'],'rendered_link_errors':cit['rendered_link_errors'],'overfull_boxes':quality['overfull_boxes'],'unresolved_citations':quality['unresolved_citations'],'visual_review':'All27 rendered pages viewed via five contact sheets; all PDF text including captions/equations/references read in complete page batches.','build':'Established build/compile.ps1, clean intermediate archive, BibTeX then stable LaTeX passes','stopped_after_focused_R2':True}
put('r2_corrections/final_verification.json',json.dumps(final,indent=2))
put('R2_CORRECTION_REPORT.md',f'''# Focused R2 scientific corrections

## Outcome
The two demonstrated prototype counterexamples are corrected in a separate version2; all24 original assertions and16 focused regressions pass (40/40). An actual independent reconstruction from authorized ZIP bytes reproduces278 distinct artifacts,225 strict-schema passes and278 pinned-model passes. Seven original structural-checker expectations pass. The manuscript now supplies an eight-responsibility preservation decision procedure and a worked application with explicit unexecuted stages. It remains a targeted methodological **Review**, not a production Method Article.

This is a focused correction, not a fresh peer review or an editorial acceptance decision. No additional reviewer agent, R3, PaperOrchestra, external inference, production edit or publication was run.

## Recoverable baseline
Before changes,101 files were copied to r2_corrections/baseline, with baseline_manifest.json and the pre-existing Git state/diff recorded. The original26-page PDF SHA256 is `{final['baseline_pdf_sha256']}`. Prior recovery, independent-review and release-candidate materials remain in place. New prototype/source evidence is under r2_corrections; neither production repository was modified.

## Technical corrections and executed evidence
1. **Native bank consistency:** original reverse mapping recovered sidecar labels despite native autre='WRONG WORD BANK'. Reproduced before edits in pre_fix_counterexamples.json. Version2 requires native autre == newline-joined sidecar labels before reconstruction and fixed source-content digest comparison. R25/R26/R40 reject the specified native/list mutations. Legitimate serialization-collision cases remain accepted and separately recoverable (T24).
2. **Complete accepted-channel policy:** unsupported image syntax in labels is explicitly rejected even for an existing mapped ID (R27/R28); identifiers/numbers reject it too. Each of five supported scalar fields is scanned and unresolved markers rejected (R29–R33). Malformed syntax, missing reverse coverage and inconsistent declared ownership are checked. This is bounded reference/metadata validation, not semantic image ownership or accessibility validation.
3. **Coverage precision:** T23 concerns changed native statement text; T21 concerns explicit null; R37 separately tests absence. Original24 + new16 are overlapping assertions on one authored exercise and mutations, not40 replications. Results are grouped by source recovery, native consistency, sidecar consistency, asset validity and retained provenance in R2_PRESERVATION_REGRESSION_RESULTS.json. The self-stored digest is no signature or external trust anchor. Source/page/class context is retained, not authenticated.
4. **Independent structural route:** reproduce.py reads four ZIPs and nested members directly, retains duplicate filename/content variants, canonicalizes parsed JSON, validates the actual frozen historical schema and isolated model under Python3.12.14/jsonschema4.26.0/Pydantic2.10.6. No cached member list or verdict enters computation. Expected totals and the old identity/verdict cache are compared only afterward. Results:556 occurrences→278 distinct, CM1 36/31/36 and CE2 242/194/242 for parse/strict/model;275v1/3v2. Seven literal checker expectations on original bodies/nested duplicate-name fixtures and path rejection pass. No protected exports are redistributed.
5. **Reproduction packaging:** versioned data-free S1/S2 candidate, dependency requirements, original fixtures/scripts/results, source/hash locators, config template and CONTROLLED_ACCESS.md. A local replay from the candidate with an explicit source path reproduces interface40/40 and fixture7/7; this is portability verification, not independent external replication. The former deep_schema_check.py remains preserved as an earlier cached-verdict serializer follow-up, not advertised as independent schema recomputation.

## Manuscript changes and evidence boundaries
- Abstract (p1), procedure (§2.3, pp5–7), converter description (§2.4.3, p10), synthetic checks (§2.8.4, pp17–18), structural recomputation (§2.8.5, pp18–19), discussion (§2.9.5, p23), conclusion (pp23–24) and availability (pp24–25) updated only for the changed evidence.
- S1 compares the selected method families through conditional responsibilities and gives primary locators/inspection depth. NR continues to mean not reported for the examined target, not technical impossibility.
- D1–D8 cover native/OCR input, semantic roles, word banks/intentional errors, assets, class provenance, structured output, interaction and approval/release. Each has source, condition, mechanism, transformation, check, fail/undetermined outcome and claim limits. The synthetic case does not execute PDF extraction, class inference, adaptation generation, HTML rendering or approval.
- Published evaluation tables and equation bodies are byte-identical to the baseline. The bibliography and main.tex are unchanged. Previously reported property-removal/control-count observations remain explicitly earlier analysis rather than newly remeasured rendering results. S2 includes exact composite-score arithmetic from displayed cells, not underlying-prediction validation.

## Build and final verification
Established build/compile.ps1 rebuilt clean intermediates through BibTeX and stable LaTeX passes. Current MALIN_Journal.pdf, build/main.pdf and MALIN_Journal_R2.pdf have identical hashes. The final PDF has27 pages, seven tables, two numbered figures plus the graphical abstract; no new visual element was added.

SHA256: `{final['final_pdf_sha256']}`.

All27 pages were rendered and viewed, with complete extracted text read including figures/captions/equations/references. No clipped/overlapping content or overfull boxes detected. Citation checks inspect actual rendered link labels against BibTeX identities/LaTeX labels:28 references,83 citation commands,18 cross-reference commands,118 rendered links checked,0 link errors and0 unresolved citations. All33 frozen selected source files and all28 original PDF hashes remain unchanged. Evidence: r2_corrections/verification.json and final_verification.json, analysis/quality_checks.json, build/qa.

## Remaining human decisions and limits
External reproducibility is conditional: rights-holder approvals, an appointed custodian/durable contact and the eventual authorized deposit/submission location are still required. No DOI, public release or permission is invented. Author names/affiliations/contact, CRediT, interests and human verification of AI-assisted interpretations need author approval; these are not fabricated. Original predictions and generation/review provenance remain unavailable. No production end-to-end trace, general losslessness, authenticated provenance, pedagogical fidelity, accessibility or learning benefit has been established. The corrections are implemented and tested; submission readiness is not asserted.
''')
put('R2_REVIEWER_RESPONSE_MATRIX.md','''# Focused R2 response matrix

Current PDF pagination:27 pages. Reviewer refers to the frozen26-page baseline. No new review panel was executed.

| Reviewer finding | Response and verification | Current manuscript | Status / remaining work |
|---|---|---|---|
| Major1: make framework operational | D1–D8 give all seven decision fields, concrete checks, pass/fail/undetermined and claim ceilings; original example applied without inventing downstream execution. S1 CSV/MD and primary-source locators/inspection depth added. | §2.3 pp5–7; §2.8.4 pp17–18 | Implemented; procedure remains normative, not externally validated. |
| Major2A: autre corruption survives reverse | Reproduced on original code before edits. Native-bank/list consistency plus fixed source reconstruction check; R25/R26/R40 reject mutations; T24 collision retained. | §2.4.3 p10; §2.8.4 p18 | Corrected in isolated prototype2; no general integrity/authentication guarantee. |
| Major2B: missing image in labels accepted | Reproduced before edits. Reject label image syntax including known IDs; scan all five scalar text fields; reject metadata/malformed forms; validate manifest/reverse coverage and declared ownership. R27–R39. | §2.4.3 p10; §2.8.4 p18 | Corrected within explicitly supported syntax. Semantic association untested. |
| Major3: cached verdicts and unattainable support | New ZIP→cohort→actual schema/pinned-model route, independent278/225/278 calculation; expectations/cache only posthoc. Original valid/invalid/nested/unsafe fixtures7/7. Candidate replay40/40+7/7. Exact minimal source/hash requests and controlled access steps prepared. | §2.8.5 pp18–19; availability pp24–25 | Executable recomputation complete; actual external release/contact and rights approval pending authors. No public availability claimed. |
| Minor4: missing metadata/declarations | Explicit author/submission checklist retained in correction report and controlled-access candidate. | Article information p1 and end matter pp24–25 unchanged where facts unconfirmed | Author-dependent: names/affiliations/correspondence, CRediT, interests, human verification. No fabricated declarations. |
| Minor5:24 checks are not independent examples | Report40 overlapping assertions,24 original+16 targeted; coverage by obligation. T23 statement-only, T21 null, R37 absence. | Abstract p1; §2.8.4 pp17–18; conclusion pp23–24 | Corrected; one authored exercise plus mutations. |
| Minor6: preserve attribution/arithmetic | Original published tables/equations/bibliography unchanged; arithmetic inputs/expression in S2 published_composite_arithmetic.json; old cached analysis and fresh recomputation identified separately. | §§2.8.1–2.8.2 pp16–17; §2.8.5 pp18–19; §2.8.6 pp19–20 | Addressed within available evidence; unresolved published prediction/definition issues remain clearly bounded. |

No new learner study, production benchmark or general parser ranking is claimed or required for these bounded Review corrections. A production trace remains necessary only for claims about that stronger integrated chain.
''')
# Full focused patch against the saved current-state baseline, preserving pre-existing Git changes.
patch=[]
for p in sorted(B.rglob('*')):
 if not p.is_file() or p.suffix not in {'.tex','.tikz','.bib','.py','.md','.csv','.json','.ps1'}:continue
 rel=p.relative_to(B);q=R/rel
 if not q.is_file():continue
 a=p.read_text(encoding='utf-8-sig',errors='replace');b=q.read_text(encoding='utf-8-sig',errors='replace')
 if a!=b:patch.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='a/'+rel.as_posix(),tofile='b/'+rel.as_posix()))
newfiles=[p for folder in [O/'interface_validation',O/'structural_validation'] for p in folder.rglob('*') if p.is_file() and p.suffix in {'.py','.json'} and '__pycache__' not in p.parts and p.name!='archives.private.json']
newfiles += [R/x for x in ['supplementary/MALIN_method_decision_procedure.md','supplementary/MALIN_preservation_decisions.csv','R2_METHOD_DECISION_PROCEDURE.md','R2_INDEPENDENT_SCHEMA_REPRODUCTION.md','R2_PRESERVATION_REGRESSION_RESULTS.json','R2_CORRECTION_REPORT.md','R2_REVIEWER_RESPONSE_MATRIX.md']]
for p in sorted(set(newfiles)):
 rel=p.relative_to(R);patch.extend(difflib.unified_diff([],p.read_text(encoding='utf-8-sig').splitlines(True),fromfile='/dev/null',tofile='b/'+rel.as_posix()))
put('R2_SOURCE_DIFF.patch',''.join(patch))
# A short mechanism diff makes v1→v2 inspection easy without modifying the old implementation.
for rel in ['converter_prototype/converter.py','tests/run_tests.py']:
 a=(R/'recovery/interface_validation'/rel).read_text(encoding='utf-8-sig');b=(O/'interface_validation'/rel).read_text(encoding='utf-8-sig')
 put('r2_corrections/'+Path(rel).name+'.v1-v2.patch',''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='v1/'+rel,tofile='v2/'+rel)))
status=subprocess.run(['git','status','--short'],cwd=R,capture_output=True,text=True).stdout
put('r2_corrections/git_status_after.txt',status)
print(json.dumps({'pages':final['pages'],'pdf_sha256':final['final_pdf_sha256'],'source_files_verified':len(sourcecheck),'published_tables_unchanged':True,'deliverables_created':True},indent=2))
