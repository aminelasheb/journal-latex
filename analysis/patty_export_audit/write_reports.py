from pathlib import Path
import json,csv,collections,hashlib,statistics
O=Path(__file__).resolve().parent;R=O.parents[1];d=json.loads((O/'audit_results.json').read_text(encoding='utf-8'));u=d['unique_records'];N=len(u)
def wr(n,s):(R/n).write_text(s,encoding='utf-8')
def table(headers,rows):return '| '+' | '.join(headers)+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+'\n'.join('| '+' | '.join(map(str,row))+' |'for row in rows)+'\n'
common='\n\nAudit performed locally, 16 November 2026. No manuscript/source-repository modification, compilation, rendering, model inference or external data upload. Rights to publish underlying textbook content remain unverified. Machine evidence and reproducible scripts: `analysis/patty_export_audit/`.\n'
tops=[a for a in d['archives']if a['depth']==0]
inv=[]
for a in d['archives']:
 dup='Same SHA-256 as supplied '+('CE2 ZIP'if a['group']=='CE2_2019'else 'Fantastic ZIP')if a['depth']else 'CM1 records duplicate other CM1 archive'if a['group']=='CM1_2019'else 'Nested copy also supplied'if a['group']in ['CE2_2019','Fantastic']else ''
 inv.append([a['label'],a['sha256'],a['group'],a['members'],a['json'],a['html'],a['assets'],dup])
wr('PATTY_ARCHIVE_INVENTORY.md','# Archive forensics and deduplication\n\n'+table(['Archive/path (! = nesting)','SHA-256','Namespace inferred from archive name','Members','JSON','HTML','Assets','Duplicates'],inv)+'''
All four supplied ZIPs were inspected. The CM1 container has 38 direct members: 36 JSONs plus CE2 and Fantastic ZIPs. Those nested ZIPs are byte-identical to the separately supplied CE2/Fantastic archives. The second CM1 ZIP has the same 36 JSON contents without those nested containers. Fantastic is a structurally valid empty ZIP (22 bytes), not evidence that all attempts failed or that the platform has no adaptations.

Across recursive inspection there are **556 JSON member occurrences**, **278 distinct binary JSON hashes**, **278 canonical-content hashes**, and **278 namespace/content observations**. There are only **277 namespace/filename identities**: CE2 `P52Ex1.json` occurs twice with different contents. Both variants are preserved by member/hash identity. A naive extract-to-directory or `read(name)` would select/overwrite one variant. No contents were extracted to disk. Cross-textbook filenames are never used to deduplicate observations.

ZIPs have no archive comments. Direct compressed/uncompressed sizes, member timestamps and every member digest are in PATTY_ARCHIVE_MANIFEST.csv and audit_results.json. ZIP member timestamps are filesystem/export metadata, not adaptation-generation timestamps. No generator version, authenticated execution log or source-PDF digest is established by the container metadata.

Safety checks precede reads: no absolute/drive/traversal/control-character paths or symbolic links; recursion depth <=3; ancestor-hash loop guard; <=10,000 entries per container; <=32 MiB/member; <=256 MiB cumulative declared decompression; compression ratio <=1000; bounded member reads and CRC checked by complete read. No unsafe member was encountered. Bytes/CRC and duplicate paths were inspected using ZipInfo objects, so duplicate filenames were not collapsed. No embedded file was executed. Nested archives use their own textbook namespace, not their outer CM1 container's identity.

Apparent book identities are CM1 2019 and CE2 2019 from supplied filenames. ISBN/import identity is absent; these names are not substituted for the separately observed Magnard 2025 textbook 2. Asset counts mean standalone image/font members; none exist. There are no HTML members at any level.
'''+common)
schema_valid=sum(r['schema_valid']for r in u);runtime=d['runtime_check'];issues=runtime['json_schema_branch_diagnostics']
counts=collections.Counter(x['path'].split('/')[-1]for x in issues)
wr('PATTY_JSON_SCHEMA_AUDIT.md',f'''# JSON syntax, versions and compatibility

All {N}/{N} unique artifacts parse as standard JSON; no repair or normalization was applied to inputs. Canonical serialization was used only for deduplication hashes. Duplicate object keys: {sum(bool(r['duplicate_object_keys'])for r in u)}/{N} records. Every exported object is an adapted-exercise body, not a database-provenance wrapper.

Version counts: **275 v1 and 3 v2**, denominator {N} distinct namespace/content artifacts. CM1: 36/36 v1. CE2: 239/242 v1 and 3/242 v2. No other version was found. v1 top-level structure is format/instruction/example/hint/statement/reference; v2 is format/phases/reference. v1 gives one instruction/example/hint with statement pages; v2 groups these fields by phase and can use a generated statement. This is structural variation, not evidence of improved pedagogy.

## Two actual compatibility checks

- Syntactic validity: {N}/{N}.
- Strict generated JSON Schema: **{schema_valid}/{N}** compatible ({schema_valid/N:.2%}); **{N-schema_valid}/{N}** incompatible. CM1 31/36 pass; CE2 194/242 pass. v1: {sum(r['schema_valid']for r in u if r['format']=='v1')}/275 pass; v2: {sum(r['schema_valid']for r in u if r['format']=='v2')}/3 pass. These are compliance measurements for this finite exported cohort and named schema, not adaptation success rates.
- Actual isolated Pydantic models: **{runtime['valid']}/{N}** accepted by `Exercise.model_validate`. This model permits extra fields and aliases; acceptance does not establish lossless preservation or equality to the stricter published schema. No renderer or backend was started.

Schema: `{d['schema_file']}`, SHA-256 `{d['schema_sha256']}`, pinned Patty `{d['patty_commit']}`. Validator: {d['validator']}, Python {d['python']}. JSON-schema validation uses the real generated schema's dialect selected by jsonschema; no replacement schema was invented. Pydantic {runtime['pydantic_version']} loaded only the exact model block between the source's patty_json_to_html.py markers; SHA-256 `{runtime['source_sha256']}`. This validator environment differs from pinned production dependencies and does not reproduce a deployed service. Model imports were isolated from application/provider/database code.

## Why checks differ

Generated schema branches restrict additional properties. The observed unrecognized component fields include **reducedLineSpacing**, **editable**, **align** and **height**. The historical Pydantic BaseModel ignores extras: accepting those objects does not demonstrate preservation of these requested display/interaction settings. The v2 generator also uses camelCase `itemsPerPage`/`colorIndex` where the generated schema declares snake_case; the runtime model accepts aliases. Thus a strict-schema failure is not automatically invalid application data, and runtime acceptance is not proof of faithful rendering.

All failing JSON pointers/validators are retained per member/hash in audit_results.json. Focused branch diagnostics (format/kind selected before examining required/additional properties) count: {dict(counts)}. Counts describe offending field occurrences, not independent errors or invalid-exercise counts; union validators generate many alternative-branch messages. No malformed file was silently fixed. The schema/runtime discrepancy is evidence of version/validator-management requirements, not a correction to any published experiment.

Unknown `kind` values were not found. Descriptor `selectableInput` inside a generator's items configuration is not counted as a concrete response control. Unexpected properties are recorded independently of permissive model acceptance. Exact deployed source version and export route remain unknown. Full per-record top keys, field presence, phases/pages, flags, image references and outcomes are persisted, including both P52Ex1 variants.
'''+common)
stats=[]
def st(group,metric,value,denom,unit):stats.append({'cohort':group,'metric':metric,'value':value,'denominator':denom,'unit':unit})
kindtot=sum((collections.Counter(r['kinds'])for r in u),collections.Counter());controltot=sum((collections.Counter(r['interactive'])for r in u),collections.Counter())
ctable=[]
for k in sorted(kindtot):
 cm=sum(r['interactive'].get(k,0)for r in u if r['group']=='CM1_2019') if k in controltot else sum(r['kinds'].get(k,0)for r in u if r['group']=='CM1_2019')
 ce=sum(r['interactive'].get(k,0)for r in u if r['group']=='CE2_2019') if k in controltot else sum(r['kinds'].get(k,0)for r in u if r['group']=='CE2_2019')
 occ=controltot.get(k,kindtot[k]);contain=sum(k in (r['interactive']if k in controltot else r['kinds'])for r in u)
 ctable.append([k,occ,contain,cm,ce,'response control'if k in controltot else 'passive/structural/template'])
 for g in ['ALL','CM1_2019','CE2_2019']:
  rr=u if g=='ALL'else[r for r in u if r['group']==g]
  st(g,'kind_node_occurrences:'+k,sum(r['kinds'].get(k,0)for r in rr),sum(sum(r['kinds'].values())for r in rr),'JSON kind nodes')
  st(g,'records_with_control:'+k,sum(k in r['interactive']for r in rr),len(rr),'unique exported JSON artifacts')
wr('PATTY_INTERACTIVE_COMPONENT_ANALYSIS.md','# Interactive components and structures\n\n'+table(['Kind','Occurrences (configured nodes)','Artifacts containing kind','CM1 occurrences','CE2 occurrences','Interpretation'],ctable)+f'''
Five of the six known response-control kinds occur: freeTextInput, multipleChoicesInput, selectableInput, swappableInput and editableTextInput. **splitWordInput is absent (0/{N})**, although supported by the inspected source. All observed kinds are represented in the source schema/renderer. itemPlaceholder and generator-items selectableInput are structural/template descriptors; the latter occurs once and is excluded from concrete selectable-control counts (raw selectableInput kind count {kindtot['selectableInput']}; control/template-node count {controltot['selectableInput']}). Configured template nodes do not determine how many controls appear after runtime generation.

Frequency measures describe the exports, not classifier-label distribution, quality or accessibility. They count repeated component nodes, including nested nodes, not independent learner response opportunities. V1/V2 and namespace distributions are in the statistics CSV. Numeric/bool parameter distributions and observed parameter-key sets are retained in audit_results.json.

Runtime correspondence: backend adapted.py defines the six input models; frontend AdaptedExerciseRenderer.vue maps types and resolves images via imagesUrls[identifier] (around lines 241–388), and handles generated pages around lines 441–480. Component renderers exist for multiple choice, selection, swapping, text entry, split words and images. Static compatibility indicates potential renderability; no browser execution, keyboard behavior, response persistence or assistive-technology test was performed on these exact files.

The exported cohort has {sum(r['controls']==0 for r in u)}/{N} artifacts without configured controls and {sum(len(r['interactive'])>1 for r in u)}/{N} with multiple response-control kinds. There are {sum(r['phase_count']>1 for r in u)}/{N} multi-phase artifacts, {sum(r['statement_pages']>1 for r in u)}/{N} with multiple explicit statement pages and {sum(r['generator_count']>0 for r in u)}/{N} generated-statement artifacts. Explicit pages and dynamic generated pages are separate counts. Maximum configured control nodes in one artifact: {max(r['controls']for r in u)}; this is not a measure of complexity experienced by a learner.

Six image-bearing artifacts contain 15 image-node occurrences. No image payloads, image files or image-URL mappings accompany them, so all 15 references are unresolved **within these supplied ZIPs**. This is not proof the assets are absent from the live system. Apparent page offsets (e.g. filename P23Ex11 with p25c1) require source mapping, not automatic error labeling. Navigation coherence depends on phase/page ordering and generated templates; no explicit successful navigation is established statically.
'''+common)
for g in ['ALL','CM1_2019','CE2_2019']:
 rr=u if g=='ALL'else[r for r in u if r['group']==g];n=len(rr)
 for metric,value in [('artifacts',n),('strict_schema_valid',sum(r['schema_valid']for r in rr)),('runtime_model_accepted',sum(r['pydantic_valid']for r in rr)),('image_bearing',sum(bool(r['image_identifiers'])for r in rr)),('multiphase',sum(r['phase_count']>1 for r in rr)),('multiple_explicit_statement_pages',sum(r['statement_pages']>1 for r in rr)),('no_configured_controls',sum(r['controls']==0 for r in rr)),('flags',sum(bool(r['flags'])for r in rr)),('empty_instruction_text_direct',sum(r['instruction_text_empty']>0 for r in rr))]:st(g,metric,value,n,'unique exported JSON artifacts')
 for v in ['v1','v2']:st(g,'format:'+v,sum(r['format']==v for r in rr),n,'unique exported JSON artifacts')
 for kind in controltot:
  for v in ['v1','v2']:
   vr=[r for r in rr if r['format']==v];st(g,'configured_control_nodes:'+kind+':'+v,sum(r['interactive'].get(kind,0)for r in vr),len(vr),'nodes per indicated version cohort; not a percentage')
 for page in sorted(set(r['filename_page']for r in rr)):
  st(g,'filename_page:'+str(page),sum(r['filename_page']==page for r in rr),n,'artifacts; page is filename-inferred, not source-PDF index')
with (R/'PATTY_EXPORT_STATISTICS.csv').open('w',newline='',encoding='utf-8-sig')as f:w=csv.DictWriter(f,fieldnames=stats[0]);w.writeheader();w.writerows(stats)
with (O/'unique_record_manifest.csv').open('w',newline='',encoding='utf-8-sig')as f:
 fields=['group','member','sha256','canonical_sha256','format','filename_page','filename_exercise','schema_valid','pydantic_valid','phase_count','statement_pages','controls','generator_count'];w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(u)
flags=[(r['group'],r['member'],len(r['flags']),'; '.join(sorted(set(x['kind']for x in r['flags']))))for r in u if r['flags']]
wr('PATTY_PEDAGOGICAL_REVIEW_PROTOCOL.md','# Pedagogical integrity: performed screening and proposed expert review\n\n'+table(['Namespace','Artifact','Flag occurrences','Static flags'],flags)+f'''
Performed: exhaustive structural inspection, not expert scoring. {sum(r['empty_text_nodes']for r in u)} empty/whitespace-only text nodes were found in the {N}-artifact cohort; empty text is not necessarily a defect. CE2 P121Ex17 has an empty instruction.lines array and three configured controls. The separate CE2 P18Ex8 has no configured control nodes. Empty content containers in other flagged records may be intentional blank editable targets. No empty phase/page/line list is repaired or automatically declared erroneous. No explicit answer/value/selected/correct/defaultValue-style fields were found by the specified key screen ({sum(len(r['possible_prefill_fields'])for r in u)} occurrences); answer leakage through ordinary text/options/examples remains unassessed. Showing supplied choices or editable original text can be intentional. The exported collection alone cannot establish instruction or operand preservation.

## Reproducible human protocol (not performed)

Freeze a rights-cleared source→adapted JSON→HTML case bundle with versions and hashes. Two qualified reviewers should independently assess cases using explicit criteria; retain their judgments and adjudicate disagreements. Record each criterion as preserved / specific defect / uncertain / not applicable, with source/output pointers and severity justified by the learning task. These are proposed coding categories, not scores already assigned. Do not compute fidelity percentages until reference scope, denominator and adjudication are established.

| Criterion | Static evidence | Additional evidence and judgment |
|---|---|---|
| Instruction completeness | Nonempty fields, phase-specific directives | Original instruction and all phases; expert checks retained subquestions and reformulation |
| Statement/operands | Text/control structure and empty containers | Original operands/word banks; expert maps each required item without correcting intentional errors |
| Intentional errors/blanks | Literal strings preserved for comparison | Original source and pedagogical objective; distinguish target error from extraction failure |
| Images | Identifier syntax, repeated references, asset availability | Original page and crop ownership; expert decides essential/informative/decorative role |
| Response action | Configured control types/options | Task objective plus rendered HTML; suitable motor/visual demands require expert/user context |
| Answer leakage | Prefill markers, examples, hints and choices can be located | Expert checks whether any shown information supplies the required inference; source comparison essential |
| Semantics | Internal contradictions can be flagged | Full task/source; meaningful equivalence cannot be inferred from schema validity |
| Navigation | Explicit phase/page order; generator settings | Full HTML/browser exercise; confirm every item and follow-up reachable and stable |
| Functional accessibility | Static control names establish no conformance | Browser keyboard/focus/assistive technology tests for declared requirements |
| Review/approval | No event metadata in these exports | Attributed correction/approval history and release/omission reconciliation |

Prioritize all flagged records, schema/runtime discrepancies, both P52Ex1 variants and all image-bearing/multiphase cases, then a prospectively defined sample of ordinary cases. This risk-based selection is not a representative population estimate. Do not infer that an empty optional example/hint/reference is an omission. No actual expert ratings, learner experiment or pedagogical-fidelity rate was produced.
'''+common)
prov=[['Format, typed components, phases','PRESENT IN EXPORT','Literal JSON fields; independently parsed'],['Page/exercise number','DERIVABLE WITH VERIFIED EVIDENCE','P<number>Ex<id>.json convention only; not independently confirmed source mapping'],['Textbook/year','KNOWN ONLY FROM OTHER SOURCES','Archive filename; not embedded ISBN or source digest'],['Source PDF/import/extraction batch','NOT AVAILABLE','No matching identity/provenance wrapper'],['Classifier category/checkpoint/prediction/override','NOT AVAILABLE','Component kind is not adaptation class'],['Strategy ID/prompt/settings/model/provider','NOT AVAILABLE','No generation provenance'],['Generation timestamp/adaptation response ID','NOT AVAILABLE','ZIP timestamps are not generation events'],['Manual edits/approval person/status','NOT AVAILABLE','Current JSON might be initial or corrected; history not distinguishable'],['HTML and image mappings','NOT AVAILABLE','No HTML, imagesUrls or assets in supplied members'],['2025 textbook 2 / adaptation1798','KNOWN ONLY FROM OTHER SOURCES','Prior screenshot/saved-page observation; cannot attach approval to 2019 exports']]
wr('PATTY_EXPORT_PROVENANCE.md','# Export provenance and source matching\n\n'+table(['Information','Evidence class','Boundary'],prov)+'''
Pinned export.py:336–366 resolves manual_edit before last adjustment before initial response and can omit an unsuccessful selected result. Its book export path skips removed exercises and does not enforce approval. Those code findings explain possible selection/history loss; they do not identify the actual newer ZIP export implementation, which is absent from the pinned snapshot. The supplied ZIPs contain only adapted bodies and nested archives. They provide neither an expected-source-exercise manifest nor omission denominator. Consequently no coverage, success rate or approved-resource count is inferable.

The 2019 CM1/CE2 namespaces were kept separate from Magnard 2025. CE2 P7Ex10 exists, but its adapted instruction is not equal to the known upstream p7_ex10 instruction under whitespace/case normalization. Adaptation may legitimately rephrase, so this is not a conclusive mismatch test; absent PDF/import/asset/class linkage, it remains **unmatched**. No p7c0 image reference exists in these exports. No source-PDF digest, document import or adaptation1798 ID occurs as provenance. No P6Ex1 candidate was located. The appropriate 2025 export remains missing.

No original structured-source equality can be tested from an adapted body alone, and a filename collision is insufficient. Component grammar and text similarities cannot join 2019 outputs to the 2025 source candidate. The prior same-job source→classified JSON evidence and the 2025 UI candidate remain independent evidence strands. Schema acceptance cannot supply missing provenance.

Exact deployed generator, branch, prompts and export time are not identified. Current source describes potential mechanisms, not a certified history for these bodies. The set may be filtered or curated; Fantastic's empty archive says nothing about system success without an expected manifest.
'''+common)
# Deterministic informative cases, preserving namespace/hash identity, including duplicate variants.
ordered=sorted(u,key=lambda r:(r['group'],r['filename_page']or 0,r['member'],r['canonical_sha256']))
cases=[]
def choose(reason,pred,key=None):
 rr=[r for r in ordered if pred(r)]
 if rr:cases.append((reason,sorted(rr,key=key)[0]if key else rr[0]))
choose('Simple v1: schema-pass, no flags/images; smallest configured control count',lambda r:r['format']=='v1'and r['schema_valid']and not r['flags']and not r['image_identifiers']and r['controls']>0,key=lambda r:(r['controls'],r['group'],r['member']))
choose('Complex v1: maximum configured controls; ties namespace/name/hash',lambda r:r['format']=='v1',key=lambda r:(-r['controls'],r['group'],r['member'],r['canonical_sha256']))
choose('First multi-phase v2',lambda r:r['format']=='v2'and r['phase_count']>1)
choose('First image-bearing record',lambda r:bool(r['image_identifiers']))
choose('First generated-statement v2',lambda r:r['generator_count']>0)
choose('No configured control / empty instruction',lambda r:r['controls']==0)
choose('First strict-schema incompatible v1',lambda r:r['format']=='v1'and not r['schema_valid'])
for r in ordered:
 if r['member']=='P52Ex1.json'and r['group']=='CE2_2019':cases.append(('Duplicate filename: retain distinct content variant',r))
case_rows=[]
for reason,r in cases:case_rows.append([r['group'],r['member'],r['sha256'],r['format'],r['interactive'],r['phase_count'],r['statement_pages'],reason])
wr('PATTY_REPRESENTATIVE_CASES.md','# Deterministic technical case selection\n\n'+table(['Namespace','Member','SHA-256','Format','Configured control nodes','Phases','Explicit statement pages','Selection rationale'],case_rows)+'''
Selection is deterministic as described in each rationale; sorting ties uses namespace, filename and canonical hash. These are illustrative structures, not a statistically representative sample of source books or adaptation quality. Every case has adapted JSON and archive/member identity; none has source-PDF/import linkage, actual class/settings/model provenance, correction/approval history, complete assets or tested standalone HTML. Rights are unresolved for every case. No content or screenshot has been inserted into the manuscript. Source archive locations are recoverable from the manifest by namespace/member/hash; use hash to distinguish P52Ex1 variants.
'''+common)
impact=[['C2: distinct method','Real versioned structured outputs; new exhaustive schema/component analysis','Stronger concrete evidence for representation/interface analysis','Define genuinely additional procedure and validate it; no automatic Method novelty'],['C3: full chain','278 adapted bodies; no source identity or 2025 export','No verified source-to-adaptation match recovered','Same-exercise source/import/class/settings/JSON/HTML trace still needed'],['M4: validation','225/278 strict schema; 278/278 permissive model','Narrow repeatable structural checks now performed','Not fidelity, accessibility, rendering or end-to-end performance'],['M6: reproducibility','Input/member hashes, scripts and exact validator/schema identities','Analysis can be repeated from permitted local inputs','Rendering assets, generating release, prompts/checkpoints and sharing rights absent'],['M7: human supervision','Real exports plus separate screenshots/code controls','Output artifacts do not retain event history','Per-record edits/approvals and release accounting still needed']]
wr('PATTY_METHODSX_EVIDENCE_IMPACT.md','# MethodsX scientific evidence impact\n\n'+table(['Finding/claim','Available evidence','New analysis','Remaining requirement'],impact)+'''
The earlier source-code-only account of adaptation can now be strengthened with a finite real export corpus. Versioned representations and historical strict/permissive validator differences are concrete methodological findings relevant to preservation and reproduction. The analysis is distinct from simply copying published component metrics, but whether it constitutes a sufficiently new reusable Method contribution remains an author/editorial decision requiring a defined method and matched validation.

The collection does not resolve C2 or C3 by volume. A Method submission cannot claim a validated end-to-end framework from these bodies. Provisional methodological Review framing remains unchanged; no acceptance precedent or probability is inferred. A narrowly defined representation-validation procedure could be developed as a candidate contribution, but this audit does not silently implement/validate a new conversion or complete system. Any manuscript addition must describe the finite supplied sample and validator limits, and preserve all published results separately.
'''+common)
plan=[['components.tex: adaptation generation/typed controls','Explain observed v1/v2 bodies and dynamic template distinction','278 artifacts; 275 v1/3 v2','Concrete output contract','Not evidence of generation model or quality'],['workflow.tex: provenance/reproduction','State exports lose strategy, model, overrides and approval history','All bodies lack event wrapper','Clarifies what reproduction additionally needs','Do not infer unreviewed/approved status'],['evaluation.tex: bounded technical checks','Add a separate descriptive exported-artifact cohort, 225 strict schema vs278 runtime acceptance','Real historical schema plus isolated models','Shows exactly which validation was performed','Keep separate from published benchmark results'],['discussion.tex: version preservation','Discuss ignored layout/editing fields and generator aliases','Strict/runtime discrepancy with exact identifiers','Explains lossless compatibility requirement','No new deployed source/version claim'],['supporting material','Provide hashes/manifests, validator scripts, all error pointers and deterministic case-selection rules','This audit folder','Auditable method evidence','Raw textbooks/exports require rights clearance']]
wr('PATTY_MANUSCRIPT_INTEGRATION_PLAN.md','# Proposed manuscript integration — not applied\n\n'+table(['Current active file/section','Proposed addition','Evidence','Scientific benefit','Boundary'],plan)+'''
## Candidate English passages for author consideration

“We additionally inspected 278 distinct adapted-exercise JSON artifacts from supplied CM1 and CE2 2019 export namespaces, after removing duplicate archive/member content. They comprised 275 v1 bodies and three v2 bodies. These counts describe the retained export collection and do not establish source-exercise coverage or adaptation success.”

“Against the generated schema at the pinned Patty snapshot, 225 of 278 bodies were compatible. All 278 were accepted by its isolated Pydantic model definitions, which permit additional fields and naming aliases. This distinction is relevant to reproducibility: parser acceptance does not ensure that additional display parameters survive serialization or that the corresponding interaction was rendered correctly.”

“Six bodies referenced images, but the supplied archives contained neither image assets nor the identifier-to-URL mapping used by the renderer. Classification, strategy, generation and review provenance were also absent. The artifacts therefore demonstrate structured adaptation outputs while leaving complete source-to-output traceability and pedagogical validation unresolved.”

Do not put the corpus counts automatically into the abstract. Retain one forward pipeline narrative: output grammar and compatibility belong at adaptation, provenance losses at review/export, and the finite structural analysis at bounded validation. No independent archive chapter, source-content reproduction, new benchmark ranking or metric replacement is proposed. Resolve current author/rights and provenance requirements before insertion. Manuscript sources, bibliography and PDF remain unchanged in this session.
'''+common)
wr('PATTY_EXPORT_AUDIT_SUMMARY.md',f'''# Executive summary — real Patty adaptation exports

- Four supplied ZIPs inspected, including two nested archives. Nested CE2 and Fantastic are exact copies of separately supplied archives. The two CM1 ZIPs carry the same 36 JSON contents.
- **{N} distinct exported JSON artifacts**, all binary/canonical hashes distinct globally after deduplication; **277 namespace/filename identities**, because CE2 P52Ex1 has two different contents. CM1 2019:36; CE2 2019:242; Fantastic:0. These are artifacts, not adjudicated unique source exercises.
- **275 v1, 3 v2**. Five response-control kinds occur: freeTextInput, multipleChoicesInput, selectableInput, swappableInput, editableTextInput. splitWordInput does not occur. Passive/structural kinds include text, whitespace, formatted, arrow, choice, image and itemPlaceholder.
- Syntax: **278/278 parse**. Historical generated JSON schema: **225/278 pass**, 53 fail. Actual isolated historical Pydantic models: **278/278 accept**. Extra-field ignoring and aliases explain why acceptance and strict-schema compliance differ; neither is pedagogical or accessibility validation.
- Six image-bearing artifacts, 15 image nodes; no image assets or imagesUrls mappings, and no HTML members. Two multi-phase artifacts and one generated-statement artifact demonstrate structures whose navigation/materialization requires runtime evidence.
- Four records have empty-container flags; ten empty/whitespace text nodes occur across the corpus. Empty optional fields or editable targets are not automatically errors. No expert correctness ratings were fabricated.
- No per-record source PDF/import, classification, strategy/prompt/model, corrections or approval provenance was recovered. File timestamps are not generation/approval events.
- CE2 P7Ex10 is not a verified match to the upstream candidate; its instruction differs, and source identifiers are absent. The 2025 textbook-2/adaptation1798 export is not supplied. The 2019 namespaces were never substituted for it.
- **C2:** strengthened output/representation evidence, scientific novelty remains unresolved. **C3:** no provenance-matched complete latest-extraction→Patty→HTML chain recovered. **M4/M6:** concrete structural checks and repeatable audit now available, with missing runtime/provenance artifacts explicit. **M7:** no record-level approval inferred.
- A focused manuscript addition is scientifically justified for the observed adaptation formats and bounded structural analysis, subject to author review and clear denominators. It is not justification for end-to-end accuracy, accessibility or learning-benefit claims. No manuscript change or compilation occurred.

## Deliverables and reproducibility

The ten companion reports/CSVs requested are at the project root. `analysis/patty_export_audit/audit_results.json` retains all member/record statistics, errors and hashes; `unique_record_manifest.csv` identifies the finite cohort. Run `audit_exports.py`, `finalize_cached_stats.py`, `validate_runtime_models.py`, then `write_reports.py` with the documented local Python and project-only dependencies. The aggregation stage reuses parsed records and preserves nested namespace identities. Duplicate filename reads always use content hashes/ZipInfo, not a name-only lookup. No full export content is written into reports.

Schema SHA-256: `{d['schema_sha256']}`. Runtime model source SHA-256: `{runtime['source_sha256']}`. Patty source commit: `{d['patty_commit']}`. Validator: {d['validator']}; Pydantic {runtime['pydantic_version']}; Python {d['python']}. Actual generating deployment is unknown. Rights for sharing the source exports remain unresolved; access to exact files is necessary for repetition. Dependency versions are captured in the install log, and are not represented as the production environment.

All fifteen acceptance criteria were addressed within these boundaries: archives/nesting/duplicates/namespaces/versions/components checked; real schemas used; denominators explicit; no approval, source linkage, fidelity or benefit invented; no protected content inserted into the manuscript. Remaining source linkage, browser tests, human assessment and sharing authorization are explicitly missing evidence, not performed work.
'''+common)
# Final immutability check and short machine-readable completion receipt.
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==v for p,v in d['manuscript_hashes'].items())
(O/'completion.json').write_text(json.dumps({'manuscript_unchanged':True,'reports_created':11,'records':N,'strict_schema_valid':schema_valid,'runtime_accepted':runtime['valid'],'reviewers_launched':0,'inference_calls':0,'html_executed':0},indent=2),encoding='utf-8')
print(json.dumps({'unique':N,'strict_schema_valid':schema_valid,'runtime_accepted':runtime['valid'],'cases':[(r['group'],r['member'])for _,r in cases],'flags':flags,'manuscript_unchanged':True},indent=2))
