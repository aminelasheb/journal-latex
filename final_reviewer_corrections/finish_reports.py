from pathlib import Path
import json,re,csv,hashlib,shutil,difflib,subprocess
O=Path(__file__).resolve().parent;R=O.parent;B=O/'baseline'
def put(n,t):(O/n).write_text(t.strip()+'\n',encoding='utf-8')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
causes=json.loads((O/'strict_schema_failure_causes.json').read_text(encoding='utf-8'))
v=json.loads((O/'verification.json').read_text(encoding='utf-8'));q=json.loads((R/'analysis/quality_checks.json').read_text(encoding='utf-8'))
assert not v['rendered_link_errors'] and not q['overfull_boxes'] and not q['boundary_issues'] and not q['unresolved_citations']
assert causes['counts']=={'json_member_occurrences':556,'distinct_artifacts':278,'parsing_passes':278,'strict_schema_passes':225,'pydantic_passes':278}
assert sorted(x['bodies'] for x in causes['exclusive_combinations'])==[1,4,6,42] and not causes['unexplained_failures']
assert sum(not x['diagnostic_only_remove_four_pass'] for x in causes['records'])==1
assert all(x['diagnostic_only_remove_four_and_alias_pass'] for x in causes['records'])
def table(t,key):
 return next(x for x in re.findall(r'\\begin\{table\}.*?\\end\{table\}',t,re.S) if '\\label{'+key+'}' in x)
old=(B/'sections/evaluation.tex').read_text(encoding='utf-8');new=(R/'sections/evaluation.tex').read_text(encoding='utf-8')
assert all(table(old,k)==table(new,k) for k in ['tab:evidence','tab:hybrid'])
assert re.findall(r'\\begin\{equation\}.*?\\end\{equation\}',old,re.S)==re.findall(r'\\begin\{equation\}.*?\\end\{equation\}',new,re.S)
oldbib=(B/'references.bib').read_text(encoding='utf-8-sig');bib=(R/'references.bib').read_text(encoding='utf-8-sig');assert bib.startswith(oldbib)
keys=re.findall(r'@\w+\{([^,]+),',bib);assert len(keys)==len(set(keys))==35
active=[]
def walk(p):
 if p in active:return
 active.append(p)
 for ref in re.findall(r'\\input\{([^}]+)\}',p.read_text(encoding='utf-8')):
  q=R/ref
  if not q.suffix:q=q.with_suffix('.tex')
  walk(q)
walk(R/'main.tex')
texts='\n'.join(p.read_text(encoding='utf-8') for p in active)
assert not any(x.lower() in texts.lower() for x in ['The revised prototype','before correction','original 24','added regressions','earlier cached analysis','T21','T23','TODO:'])
front=(R/'sections/frontmatter.tex').read_text(encoding='utf-8');abstract=front.split('\\section*{Abstract}')[1].split('\\noindent')[0];abstract_words=len(abstract.split());assert abstract_words<=200
high=re.findall(r'\\item ([^\n]+)',front);assert len(high)==3 and all(len(x)<=85 for x in high)
assert texts.count('\\begin{table}')==7 and texts.count('\\begin{figure}')==2
with (R/'supplementary/MALIN_preservation_decisions.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));assert len(rows)==8 and all(None not in x for x in rows)
snap=Path((R/'recovery/reproducibility/snapshot-path.txt').read_text().strip());manifest=json.loads((R/'recovery/reproducibility/source_manifest.json').read_text(encoding='utf-8'));assert all(h(snap/x['repository']/x['file'])==x['sha256'] for x in manifest['files'])
assert all(x['unchanged'] for x in q['source_hashes'])
assert h(R/'MALIN_Journal.pdf')==v['pdf_sha256']==h(R/'build/main.pdf')
shutil.copy2(R/'MALIN_Journal.pdf',O/'MALIN_Journal_Final_Reviewer_Corrections.pdf')
put('REMAINING_HUMAN_ACTIONS.md','''# Remaining human actions — not simulated by the agent

## Required before any submission/release claim
1. Confirm authorship/order, affiliations and a genuine corresponding-author institutional email; provide CRediT by person. Do not infer authorship from repository commits.
2. Provide conflicts/competing-interest facts, including any role as a developer/maintainer of reviewed MALIN/Patty methods. A no-conflict statement cannot be invented.
3. Confirm grant ANR-21-CE38-0014, funding attribution and funder role. Verify ethics statements apply to the no-new-participants analysis and accurately distinguish cited studies.
4. Appoint an artifact custodian and durable contact, identify a real institutional transfer mechanism, approve scope/terms and record access decisions for the exact four required source files and four protected ZIPs. No functioning request service or repository is invented.
5. Review code/fixture/document authorship and choose licenses. MIT/CC BY4.0 are proposals, not assigned licenses; do not relicense third-party code or textbook content. Review content-free hash/verdict metadata and source locators before release.
6. Decide whether to upload the original-data-free S1/S2 candidate as journal supplements or to an approved persistent archive; perform/authorize that action and replace local availability wording only after the actual accession exists. No DOI is fabricated.
7. Inspect the final candidate and reproduce the exact assertions personally or through a designated competent independent team. Confirm source/function locators, inventory interpretations, error-cause accounting and AI-assisted literature statements. Current technical checks are agent-executed; no human validation is asserted.
8. Resolve the graphical-abstract policy issue: Elsevier's current official policy separately restricts general-purpose generative-AI creation of graphical abstracts. The retained abstract has disclosed Codex-assisted TikZ history. Obtain editor clarification or have an author recreate it with an appropriate scientific/professional illustration tool without general-purpose generative-AI creation. Do not erase the history or claim approval. Retained explanatory figures also need author verification; exact historical model version is unknown.
9. Check the current official MethodsX Guide/template manually if access remains403; confirm submission fields, declarations and source packaging. Retained official Review templatev6 supports Method details. No invented page limit or template waiver is claimed.

## Scientific evidence still unavailable
- Original predictions/populations/aggregation definitions for the published ICALT F1 and illustration-majority-baseline discrepancies; dataset-version/checkpoint counts in the thesis. No speculative erratum is made.
- Generating release/settings/prompts, classification/correction/approval lineage and source assets of the278 exported bodies. The historical strict schema is a selected comparator only.
- A matched production trace from latest extraction through Patty adaptation/HTML; rendered accessibility, pedagogical equivalence, human-review reliability and learner outcomes. These require separate evidence only if such stronger claims are to be made.
- Independently evaluated cross-project actionability of D1–D8; no synthetic extra assertions substitute for expert agreement or population generalization.
- Content-free dated UI captures were not newly created; historical observation provenance cannot be manufactured. Choose and clear existing captures or provide authorized access if reviewers require that evidence.

The manuscript remains a provisional targeted Review. Completion of deterministic corrections is not editorial acceptance or unconditional submission readiness.
''')
tri=(O/'REVIEWER_TRIAGE.md').read_text(encoding='utf-8');lines=[x for x in tri.splitlines() if x.startswith('| ')][1:]
matrix='# Reviewer correction dispositions\n\nA: supplied minor review; B: supplied major review; C: supplied minor review with arithmetic. None is a local execution of S1/S2. This is one bounded correction pass with one internal consistency audit, not a new review cycle. Current PDF has28pages.\n\n| Finding | Validity | Work/evidence | Current manuscript location | Status | Remaining limitation |\n|---|---|---|---|---|---|\n'
for line in lines:
 cells=[x.strip() for x in line.strip('|').split('|')];finding=cells[0];valid=cells[2]
 if finding=='B-M3' or finding.startswith('B-M3'):
  work='Direct ZIP/schema recomputation; all53 failures explained42+4+6+1; full errors/overlaps and diagnostic alias test in strict_schema_failure_causes.json';loc='§2.3.1, Table7 pp18–19; implications p23';status='Resolved';limit='Generating release unknown; rendering unmeasured'
 elif 'M1' in finding or 'M3' in finding and 'all' not in finding or finding=='C-MC3':
  if 'A-M1/B-M2' in finding:work='Operational specification, worked case and40+6 /8 scoped checks';loc='Abstract p1; §2.2.1/Table3 p7; §2.3.1 pp17–18';status='Resolved for bounded claim';limit='No empirical cross-project/assessor validation'
  elif 'C-MC3' in finding:work='Explicit flat-field/style/multipart scope in table caption, mechanism and evidence';loc='Table3 p7; pp10,18';status='Resolved';limit='Styles and structure remain untested'
  else:work='Local60+ file candidate, source-access tiers, exact inputs/dependencies, per-body verdicts and fresh replay';loc='Availability pp24–25; supporting_materials';status='Partial';limit='Actual release, licensing, custodian/contact and author verification remain open'
 elif 'A-M2' in finding:work='Common scope statement; conceptual workflow remains distinct from actual handoff';loc='§2.1.1 p3; pp10,18,24';status='Resolved for Review scope';limit='No production bridge demonstrated'
 elif 'B-M2/C-MC2' in finding:work='D2 task/part/table/math authorization and D7 rendered answer-leakage checks; exact comparators/P-F-U matrix';loc='§2.2.1/Table3 pp6–7; S1 worked record';status='Resolved specification';limit='Expert judgments and reliability not executed'
 elif 'B-M4' in finding or 'C-minor3' in finding:work='Seven verified primary references, standard/task scope distinction and deliberate version freezes';loc='§2.1.2/Table2 pp4–6; S1 concordance';status='Resolved targeted synthesis';limit='No comprehensive current-tool benchmark claimed'
 elif 'MC4' in finding:work='Official retained Review template explicitly requires Method details; three thematic internal groups replace nine flat subsections';loc='§2.1–2.3, pp3–23';status='Resolved with reasoned alternative';limit='Current Guide/template endpoints403; no mandatory new top-level headings invented'
 elif 'all-authors' in finding:work='Exact private author checklist prepared; facts not fabricated';loc='REMAINING_HUMAN_ACTIONS.md';status='Open — author action';limit='Metadata, interests, human verification and release facts unavailable'
 elif 'minor13' in finding:work='Current Elsevier AI policy checked; caption disclosure retained because required';loc='Captions pp1,9,15; disclosure p24; JOURNAL_POLICY_CHECK.md';status='Partial / policy blocker';limit='Graphical abstract recreation/editor clarification and human verification required'
 elif 'optional' in finding:work='No extra parser probe or invented assessors; proposal retained as optional';loc='Scope p3; S1';status='Not adopted — optional';limit='Not required by bounded Review claims'
 elif 'minor7' in finding and 'C-' in finding:work='Current URL already contains author/title prefix; live fetch403';loc='Reference19 p26';status='Omission allegation rejected';limit='External page availability unverified'
 elif 'minor7' in finding:work='Per-body kind presence recomputed:one mixed-kind body and one generator-only body';loc='§2.2.4 p13; failure report';status='Resolved';limit='Counts do not measure widget quality or renderer behavior'
 elif 'minor6' in finding:work='Added simple F1 bound, kept original scores/discrepancy; rejected unsupported most-likely explanation';loc='§2.3.1 pp19–20';status='Partial — bounded honestly';limit='Original predictions needed to determine historical cause'
 elif 'minor7' in finding and 'C-' in finding:work='Current URL already contains author/title prefix; live fetch403';loc='Reference19 p26';status='Omission allegation rejected';limit='External page availability unverified'
 else:
  specific={
   'B-minor1/A-minor':('184-word abstract now centers bounded one-case evidence; published component score remains in evidence table','Abstract p1','Resolved','No cross-project empirical validation'),
   'B-minor2':('Identical keyword lists in abstract and specifications','pp1–2','Resolved','No extra scope inferred'),
   'B-minor3':('Defined pi as crop-identifier-to-file mapping','Eq1 p8','Resolved','File existence is not ownership'),
   'B-minor4':('Explicit row/symbol mapping and conservative propagated bound; exact per-model arithmetic in S2','Eq2/Table6 pp16–17','Resolved','Underlying predictions unavailable'),
   'B-minor5':('Changed substantially to numerically; no invented paired CI/significance','p16 component evidence','Resolved','69-exercise published protocol retained'),
   'B-minor8–10':('Source record/Patty payload/envelope/sidecar/digest defined; internal correction chronology and test IDs removed','pp10–11,17–19','Resolved','Self-stored digest remains unauthenticated'),
   'B-minor11/C-minor4,6':('Source already spells gpt-4o and multipleChoicesInput correctly; alleged empty math group absent; actual render checked','pp1,10–13,20,23','Rejected where absent / rendering checked','PDF text extraction can introduce apparent artifacts'),
   'B-minor12':('Retained verified section/table locators and version-qualified PDF offsets; new primary locators in S1','Tables5–6 and references','Partial','Cover-offset notation retained where replacing it would require unverified locators'),
   'B-minor15':('Title retained; review-enabled denotes documented controls, and absent mandatory gate is explicit','Title p1; scope p3; p15','Optional suggestion not adopted','Final title approval belongs to authors'),
   'B-minor16':('Table1 explicitly identifies local candidate and authorized inputs, no public deposit','Table1 p2; availability p24','Resolved wording','Actual external release still open'),
   'B-minor17/A-density':('Common scope, compact operational table, thematic groups and removal of correction-history paragraphs; retained distinct technical limits','§2.1–2.3','Resolved targeted presentation','No claim that every repeated caution or implementation detail was removed'),
   'C-minor1':('Highlight lengths now76/74/79 characters; conservative85-character check','p1','Resolved','Specific current Guide remains403'),
   'C-minor2,5':('Table1 wider first column/row spacing; historical stage table moved to S2 and operational table rendered cleanly','Tables1/3 pp2,7','Resolved rendering','No content-row overlap observed')}
  if finding in specific:work,loc,status,limit=specific[finding]
  else:work=cells[4];loc=cells[1];status='See evidence-qualified triage';limit='No unexecuted check claimed'
 matrix+='| '+' | '.join([finding,valid,work,loc,status,limit])+' |\n'
matrix+='\nSpecific rejected preferences: no arbitrary additional-exercise quota or obligatory learner/production trial; no claim that micro/macro mixing is the most likely explanation without original predictions; no erasure of required AI caption disclosures; no unsupported journal page limit. Current source already spells gpt-4o and multipleChoicesInput correctly and contains the full CVF author/title URL prefix; alleged typos are not blindly substituted. ReviewB exact85.25%=208/244 equality is rounded, not exact.\n'
put('REVIEWER_CORRECTION_MATRIX.md',matrix)
report=f'''# Scientific revision report —17November2026

One evidence-driven correction pass on the verified27-page R2 baseline, SHA2560c746fdc75559dab950753bb0677c95a928b33cb3cab22fea2ec1773c3fcd75d. Three substantive supplied review texts (two minor, one major) were triaged into29 overlapping concern groups. No new reviewers, PaperOrchestra, provider inference, ML training, learner study or production repository modification was run.

## Corrected scientific content
- Direct authorized ZIP→cohort→actual schema/pinned-model recomputation confirms556 member occurrences,278 distinct bodies,225 strict passes and278 model acceptances. Failure causes are completely accounted for:42 reducedLineSpacing,4 editable,6 align+height and1 snake_case generator naming mismatch. These four groups are disjoint. All53 top-level errors, active causes, property occurrences/overlaps and content-free per-body verdicts are retained. No protected body was repaired or redistributed.
- The previous four-property narrative was incomplete. The missing cause is now explicit. Prior blanket wording about overlapping display groups is corrected; the actual groups are disjoint except align/height sharing the same6 bodies. Control counts denote per-body kind presence; one mixed-kind body and one generator-only body explain the accidental sum278.
- D1–D8 now specify comparator/reference, strict normalization policy, P/F/U criteria and retained evidence. D2 owns authorized pedagogical changes, answer non-leakage and multipart/table/math identity; D7 checks rendered realization. A complete worked record labels unexecuted stages. Flat-field prototype scope explicitly excludes typographic overrides and structured-item mappings.
- Exact Unicode, NFC/NFD, NBSP/space, CRLF/LF, leading-zero number strings and empty/whitespace labels are covered by targeted tests or strict policy; no normalization silently overwrites a learner-visible source. Duplicate-key decoding is supplied as an original utility. General HTML/Markdown image parsing remains outside the declared marker grammar.
- Seven genuine primary-source bibliography additions position the synthesis against QTI/APIP, H5P, PROV-O, EPUB/DAISY, olmOCR2 and structural validation vocabulary. Historical comparator versions are justified and distinguished from current software; no new parser ranking/performance claims are made.
- Publication prose no longer recounts correction chronology or undefined test IDs. A common evidence boundary, three thematic groups within the required Method details heading, operational Table3 and Table7 cause panel replace repetitive internal narration. Mandatory template headings are retained on evidence, rather than following an unverified reviewer requirement. Keywords/highlights, equation symbols and digest scope are clarified. Original published Tables5/6 and equation bodies are unchanged.

## Executed tests and reproducibility
Fresh local-directory replay passes40/40 existing actual model/consumer assertions and6/6 targeted character/type assertions,8/8 fully original standard-library helper assertions,7/7 historical schema-fixture expectations. The old two counterexamples are separately reproduced against the retained original illustrative converter. No enlarged experiment population or external independent team replication is claimed.

The S1/S2 local candidate includes original scripts/fixtures/results, exact dependency pins, source/hash locators, failure checker, content-free per-body table, worked decision/specification and explicit access-tier commands. Historical-source-dependent tests are not called entirely self-contained merely because the test fixture is copyright-free. No third-party source or protected ZIP content is included; proposed licenses require approval. Actual public release/contact/custodian remain unresolved, so reviewer reproducibility concerns are only partially closed.

## Final technical checks
Final PDF:{v['pages']}pages;35 cited references;{v['rendered_links_checked']} rendered citation/reference links checked with0 errors;0 unresolved citations and0 overfull boxes/boundary violations. All pages rendered and inspected in five contact sheets; changed scientific pages also read in extracted text and full-resolution checks. Existing numeric tables/equations and prior bibliography entries are preserved; all28 original source PDFs and33 frozen selected source files retain their hashes. Source changes are recoverable from baseline/ and MANUSCRIPT_SOURCE_DIFF.patch.

SHA256 of current root PDF and named delivery: `{v['pdf_sha256']}`.

## Remaining limits
No production end-to-end trace, rendering/accessibility outcome, expert agreement or pedagogy/learning validation is invented. Historical metric causes still require original predictions. Author metadata/CRediT/interests/funder-role and human verification require confirmation. Current Elsevier policy introduces an explicit graphical-abstract issue: the retained Codex-assisted TikZ history cannot be erased or declared compliant. Author recreation without general-purpose generative-AI creation or editor clarification is needed, together with the actual release/contact decisions. See REMAINING_HUMAN_ACTIONS.md and JOURNAL_POLICY_CHECK.md. This is a stronger provisional Review, not a claim of acceptance or unconditional submission readiness.
'''
put('SCIENTIFIC_REVISION_REPORT.md',report)
final={'audit_kind':'One internal consistency audit after the bounded correction pass; not peer review','pdf_sha256':v['pdf_sha256'],'pages':v['pages'],'reference_count':35,'rendered_links_checked':v['rendered_links_checked'],'link_errors':v['rendered_link_errors'],'overfull_boxes':q['overfull_boxes'],'boundary_issues':q['boundary_issues'],'unresolved_citations':q['unresolved_citations'],'abstract_words':abstract_words,'highlight_characters':[len(x) for x in high],'visual_elements':10,'published_tables_5_6_unchanged':True,'equation_bodies_unchanged':True,'original_bib_entries_unchanged':True,'frozen_sources_hash_matches':33,'original_pdfs_hash_matches':28,'schema_counts':causes['counts'],'strict_failure_exclusive_groups':[42,4,6,1],'unexplained_failures':0,'existing_interface_assertions':40,'targeted_exact_content_type_assertions':6,'standalone_helper_assertions':8,'structural_fixture_expectations':7,'all_assertions_pass':True,'production_execution':False,'independent_external_replication':False,'human_approval_invented':False,'public_deposit':False,'ready_to_submit_unconditionally':False,'remaining_blocks':['author metadata/declarations/human verification','actual rights/licensing/release and custodian/contact','graphical abstract policy confirmation or author recreation']}
put('FINAL_VERIFICATION.json',json.dumps(final,indent=2))
patch=[]
for p in sorted(B.rglob('*')):
 if p.is_file() and p.suffix in ['.tex','.bib','.md','.csv','.tikz']:
  q=R/p.relative_to(B)
  if q.is_file():patch+=difflib.unified_diff(p.read_text(encoding='utf-8-sig').splitlines(True),q.read_text(encoding='utf-8-sig').splitlines(True),fromfile='a/'+p.relative_to(B).as_posix(),tofile='b/'+p.relative_to(B).as_posix())
put('MANUSCRIPT_SOURCE_DIFF.patch',''.join(patch))
# Keep the tidied root convention: one principal PDF and pointers, all new reports here.
p=R/'README.md';t=p.read_text(encoding='utf-8');t=t.replace('version R2 corrigée, 27 pages','version corrigée après les reviews, 28 pages');t+='\n\nDernière correction du17novembre2026 : voir `final_reviewer_corrections/SCIENTIFIC_REVISION_REPORT.md` et `REMAINING_HUMAN_ACTIONS.md`. Les53 échecs sont expliqués, les tests ciblés passent et S1/S2 sont préparés localement. La diffusion, les déclarations et le résumé graphique restent à valider par les auteurs.\n';p.write_text(t,encoding='utf-8')
p=R/'MANUSCRIPT_STATUS.md';p.write_text('> État courant17novembre2026 : `MALIN_Journal.pdf`,28pages. Rapport et vérification dans `final_reviewer_corrections/`. Les notes R2 ci-dessous sont historiques ; la disponibilité publique et la conformité finale du résumé graphique ne sont pas établies.\n\n'+p.read_text(encoding='utf-8'),encoding='utf-8')
p=R/'TODO_SCIENTIFIC.md';p.write_text('> Liste courante des décisions humaines : `final_reviewer_corrections/REMAINING_HUMAN_ACTIONS.md`. Les listes suivantes conservent les demandes des versions antérieures.\n\n'+p.read_text(encoding='utf-8'),encoding='utf-8')
print(json.dumps(final,indent=2))
