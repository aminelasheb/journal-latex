from pathlib import Path
from collections import Counter
import json,re,hashlib,difflib,zipfile
R=Path(__file__).resolve().parent.parent; Q=Path(__file__).resolve().parent; B=Q/'baseline'
read=lambda p:p.read_text(encoding='utf-8')
write=lambda n,t:(Q/n).write_text(t.strip()+'\n',encoding='utf-8')
plan=json.loads(read(Q/'revision_plan.json')); qa=json.loads(read(Q/'final_qa.json')); verification=json.loads(read(Q/'verification.json'))
changed=set(x['file'] for x in plan); supplement=read(R/'supplementary/MALIN_implementation_and_verification_details.md')
for f in ['main.tex','references.bib',*[str(p.relative_to(B)).replace('\\','/') for p in (B/'sections').glob('*.tex')]]:
 expected=read(B/f)
 if f in changed:
  for x in plan:
   if x['file']==f:
    assert expected.count(x['old'])==1,x['id']; expected=expected.replace(x['old'],x['new'],1)
    assert x['old'] in supplement,x['id']
 assert expected==read(R/f),f
for p in (B/'figures').rglob('*'):
 if p.is_file(): assert p.read_bytes()==(R/'figures'/p.relative_to(B/'figures')).read_bytes()
old='\n'.join(read(p) for p in sorted((B/'sections').glob('*.tex')))
new='\n'.join(read(R/'sections'/p.name) for p in sorted((B/'sections').glob('*.tex')))
for kind in ['table','figure','equation']:
 pattern=rf'\\begin\{{{kind}\}}.*?\\end\{{{kind}\}}'
 assert re.findall(pattern,old,re.S)==re.findall(pattern,new,re.S),kind
commands=r'\\(?:cite\w*|ref|autoref|cref|Cref|label)\*?(?:\[[^\]]*\])*\{[^}]+\}'
assert Counter(re.findall(commands,old))==Counter(re.findall(commands,new))
assert re.findall(r'\\(?:subsubsection|paragraph)\{[^}]+\}',old)==re.findall(r'\\(?:subsubsection|paragraph)\{[^}]+\}',new)
assert qa['pages']==29 and not qa['log_issues'] and not verification['rendered_link_errors']
assert (Q/'MALIN_Journal_Rebalanced.pdf').read_bytes()==(R/'MALIN_Journal.pdf').read_bytes()
# Every original numerical token in a condensed paragraph is retained in its exact S2 specification.
numeric=[]
for x in plan:
 nums=Counter(re.findall(r'\d+(?:\.\d+)*',x['old']))
 newnums=Counter(re.findall(r'\d+(?:\.\d+)*',x['new']))
 numeric.append({'id':x['id'],'tokens_relocated_or_less_repeated_in_main':dict(nums-newnums),'original_paragraph_retained_exactly_in_S2':True})
checks={'only_planned_15_paragraph_changes':True,'changed_section_files':sorted(changed),'other_sources_bibliography_and_frontmatter_identical':True,'D1_D8_and_PFU_source_identical':True,'tables_figures_equations_and_assets_identical':True,'headings_labels_citations_crossrefs_identical':True,'all_original_technical_details_retained_exactly_in_S2':True,'quantitative_token_relocation_ledger':numeric,'new_experimental_execution':False,'final_pdf_sha256':qa['pdf_sha256']}
write('scientific_preservation_checks.json',json.dumps(checks,indent=2))
rows=['# Relocated details and exact S1/S2 destinations','','The new S2 companion is `supplementary/MALIN_implementation_and_verification_details.md`, distributed locally as `S2/MALIN_implementation_and_verification_details.md` in MALIN_S1_S2_Rebalanced_Candidate.zip. Every original paragraph is retained verbatim with its field names, versions, commands/mechanisms and outcomes. The document defines the exact heading names used as main-text locators. No new code claim or result was inferred from a production repository.','','S1 D1–D8 rules and worked record are unchanged. S1 reproduction documentation now names the new local bundle and the S2 companion. Existing reproduction commands, source manifests, dependency requirements and authorized-input conditions are unchanged.','','| ID | Retained main-text scientific responsibility | Exact S2 location | Details relocated |','|---|---|---|---|']
for x in plan: rows.append('| '+x['id']+' | '+x['retained']+' | '+x['destination']+' | '+x['reason']+' |')
rows+=['','## Scope and integrity of the supporting package','','All existing archive members except the release manifest and the reproduction-document copy retain their exact bytes. The new technical companion and a documentation addendum are added; archive manifest hashes are recalculated. Thus scripts, fixtures, original SVG/JSON inputs, schemas/source hashes, assertion outputs and cohort verdicts are not changed or rerun. Supporting material remains local and access controlled where already specified; no public deposit, redistribution rights or credential rotation is asserted.','','The exact original paragraphs include citations by their existing manuscript keys and labels by their existing identities; their source/function locators remain in CLAIM_TO_CODE_EVIDENCE.md. This preserves literal specifications rather than supplying reconstructed or invented evidence. Extraction paragraphs share one grouped pointer; classifier paragraphs share another to avoid repetitive supplementary notices.']
write('RELOCATED_DETAILS_S1_S2.md','\n'.join(rows))
write('SCIENTIFIC_CLAIM_PRESERVATION.md',f'''
# Scientific claim preservation

Final source checks reconstruct each revised file directly from the preserved baseline and the15 authorized paragraph substitutions. The reconstruction matches the active source exactly. All other manuscript text is unchanged.

## Content kept in the main article

- Title,180-word approved Patty-defined Abstract, Background, review design, entire state of the art, discussion, conclusion and all declarations: unchanged files.
- Source preparation and Table3: unchanged. D1–D8 responsibilities, protected-source equality, P/F/U aggregation, evidence absence, qualified adjudication and proposed-versus-executed policy remain central and self-contained.
- Hybrid architecture and evaluated configurations: unchanged. Native-text/typography, YOLOv11x localization, VLM structuring, Gemini single request versus sequential Llama/Qwen configurations retain their scientific explanation. PDFMiner/PyMuPDF, missing sequence-alignment restoration/crop validator and Patty image-only Gemini2.0 versus service2.5 remain visible.
- Published extraction and classification datasets, conditions, held-out protocols and all performance values are unchanged. Every table, figure/caption, equation and figure asset is unchanged. No cross-experiment leaderboard or integrated performance claim was introduced.
- CamemBERT/LayoutLMv2/LiLT fusion,2566/32 experimental population, .802/.714/.583 and the29-name textual route remain distinct. The256-token implementation limit was intentionally retained because input coverage affects interpretation. Exact separator/null/import mechanics are retained in S2.
- Category-specific LLM generation, typed validation, deterministic rendering, v1/v2 semantics and materialized controls remain explicit. Configured provider choices moved to S2 are still capabilities, not evaluated models or new comparisons.
- Approval without an enforced export gate, version selection, omissions, proposed release ledger and missing producing-release linkage remain unchanged in substance.
- Synthetic source, manually assigned class, ignored seven English properties, six mapped scalar fields, list-collision example, target/list consistency, asset scope and unauthenticated digest are retained. The40 interface assertions, six additional targeted checks, eight helper assertions and seven separate checker expectations retain their units; they are not pooled as independent trials. Runtime pins and individual mutation cases remain verbatim in S2.
- 278-body cohort,556 occurrences,36/242 namespaces,225 strict passes/278 model acceptances,275v1/3v2 and all53 disjoint causes remain in the main article. The unchanged failure table and43-character/key accounting explanation are not replaced by an aggregate. Detailed313/328 error-node/key units and252/42/15/15 property occurrences move unchanged to S2; these are diagnostic counts, not omitted bodies. The in-memory residual-failure check remains explained as a diagnostic, never an export repair or renderer evaluation.
- Pinned Pydantic2.10.6 versus isolated2.14.3 acceptance agreement remains visible because it qualifies reproducibility of the cohort result. Python/jsonschema pins and method calls move to the exact S2 specification.
- The unverified production extraction-to-Patty trace, absence of browser/expert/learner validation, source/cohort limitations, access/security restrictions and AI disclosure remain.

## Verification evidence

All97 citation commands,19 cross-reference commands and labels match the baseline;39 references retain the original elsarticle-num style. The rendered PDF check validates136 citation/reference links against their destinations and identities, with zero errors. No citations were hardcoded or added.

There are no LaTeX errors, unresolved citations/references, duplicate labels or overfull boxes. The29-page canonical PDF and requested revision copy have identical bytes; all pages were rendered. Final SHA-256: `{qa['pdf_sha256']}`.

See scientific_preservation_checks.json for exact source invariants and numerical-token relocation ledger; supplementary_verification.json for unchanged executable/data/result bytes; verification.json for rendered link checks; final_qa.json/layout/ for rendering; MANUSCRIPT_SOURCE_DIFF.patch for the baseline-relative delta.

These are editorial preservation checks. No new scientific experiment, production-code execution, peer review or journal-acceptance claim is made.
'''.replace('and43-character/key accounting explanation','and generator-key accounting explanation'))
write('NARRATIVE_COHERENCE_CHECK.md','''
# Narrative coherence check

The revised manuscript was checked in order against the full baseline and the rendered29-page PDF. The existing section organization is unchanged. The final reading led only to consolidation of four repetitive S2 pointers within the planned paragraphs; shared extraction/classifier section pointers retain precise destinations.

1. **Problem → recovery.** The approved Abstract and Background still motivate preserving both instructional information and response demand. Their three-channel extraction explanation is unchanged.
2. **Recovery → representation.** Published hybrid architecture and image-reference constraint remain detailed. The implementation comparison explains native-source versus image-only text, restoration/checking differences and unverified interchange. Rendering commands and CSV/cropping internals no longer interrupt that distinction.
3. **Representation → classification.** The field mismatch, explicit mapping, structured word bank and sidecar remain understandable. They lead directly to why recovered roles and word banks affect classifier inputs. Multimodal fusion evidence is separated from textual routing; exact input-assembly recipes remain in S2.
4. **Classification → adaptation.** The unchanged semantic transition distinguishes a category decision from the generated interaction and learner-specific appropriateness. LLM generation still retains concrete strategy/model provenance, typed validation and deterministic rendering; API options now sit beneath that explanation in S2.
5. **Adaptation → human review/delivery.** Versioned interactions and actual control incidence remain connected to visual-task judgments. Patty architecture describes persistent responsibilities; selected revision, omission handling and non-gating approval remain explicit, followed by the proposed release procedure.
6. **Architecture → verification.** Component-task units and published protocols are unchanged. The parser fixture is distinguished from semantic-loss verification; the synthetic example shows ignored fields and the list collision before reporting bounded assertion groups. A complete task still requires the unexecuted educational/rendered checks.
7. **Results → implications.** Cohort compatibility retains denominators, duplicate identity, exact comparator,225/278 distinction, complete53-cause accounting and unmeasured rendering impact. Low-level error-tree counts are placed in S2 without replacing the pedagogical interpretation. Published reporting discrepancies, proposed evaluation, discussion and conclusion remain intact.

Visual check: all pages rendered and inspected at contact-sheet level; affected pp.10–20 inspected at full-page resolution. Tables, captions, two architecture figures, equations and section transitions remain legible and within margins. No layout change was made to force a length target. The incidental change30→29 pages results from fifteen localized refinements, not deletion of sections.

No production handoff, enforced approval gate, source authenticity, cross-corpus superiority, accessible-use validation or educational benefit is inferred from the editorial simplification.
''')
write('REVISION_SUMMARY.md',f'''
# Scientific depth and technical detail rebalancing

Completed one controlled revision:15 paragraph refinements in four active source files. The main scientific progression, section organization and research question are preserved. The canonical manuscript is29 pages, previously30; no target reduction was imposed.

## Sections modified

- §2.2.2 Extraction, pp.10–11: implementation comparison, Patty image-based route and isolated conversion. Renderer commands, delimiter/repair mechanics, exact serialization and function names moved to S2; native/visual fidelity distinctions and converter logic remain.
- §2.2.3 Classification, pp.11–13: implementation/interface details. CPU/tokenization/import/concatenation recipes and routing examples moved to S2; evaluated fusion, datasets, protocols, scores,29-versus32 vocabulary boundary,256-token limit and word-bank input difference remain.
- §2.2.4 Adaptation, p.13: one generation-configuration paragraph. Provider modes/options/fallback and settings inheritance moved to S2; category-conditioned generation, versioned provenance and typed validation remain.
- §2.2.5 Human supervision, pp.15–16: two architecture/execution paragraphs. Software stack, scheduling/commits and exception branches moved to S2; processing responsibilities, failure/completeness distinction, selected output and non-gating approval remain.
- §2.3.1 Verification, pp.18–20: five parser/interface/cohort/diagnostic paragraphs. Exact runtimes, individual mutation/checker cases, marker grammar and error-tree/property counts moved to S2; all central outcomes, separate assertion groups, word-bank collision, ignored-field demonstration and53-body failure accounting remain.

Unchanged: title/Abstract, Background, review design, entire state of the art, source preparation/D1–D8, discussion, conclusion, declarations, bibliography, all tables, figures/captions, equations and visual assets. No new references, source audits, experiments, inference, production changes or reviewer agents.

## Reproducibility and numerical integrity

Every condensed paragraph's exact original specification is retained in the new S2 companion. Existing scripts, fixtures, source hashes and results retain identical bytes in MALIN_S1_S2_Rebalanced_Candidate.zip. The reproduction document points to that local package; there is no public release or changed access authorization. Original commands and data remain unmodified.

All quantitative findings retain their values and original evidence boundaries. Published results and primary cohort/test outcomes remain in the main article; low-level diagnostic counts/runtime versions are explicitly relocated, not changed. The evidence-preservation report and machine-readable ledger identify these cases.

## Build and output

Established build/compile.ps1 passed. Final PDF:29 pages,39 references,136 rendered citation/reference links checked, zero errors; no unresolved references, duplicate labels, overfull boxes or LaTeX errors. All pages rendered; affected pp.10–20 visually inspected. Final PDF SHA-256: `{qa['pdf_sha256']}`.

- Canonical PDF: `../MALIN_Journal.pdf`.
- Requested copy: `MALIN_Journal_Rebalanced.pdf`.
- Recoverable source/PDF baseline and prior Git changes: `baseline/`, baseline_manifest.json, baseline_git_status.txt, baseline_git_diff.patch.
- Exact reversible source changes: MANUSCRIPT_SOURCE_DIFF.patch; supplementary text changes: SUPPLEMENTARY_SOURCE_DIFF.patch.
- Required reports: TECHNICAL_DENSITY_AUDIT.md, RETAIN_CONDENSE_RELOCATE_MATRIX.md, RELOCATED_DETAILS_S1_S2.md, SCIENTIFIC_CLAIM_PRESERVATION.md, NARRATIVE_COHERENCE_CHECK.md.

This revision improves the level of explanation while retaining its scientific limits. It does not establish the missing production trace, learner accessibility, pedagogical effectiveness or MethodsX acceptance. Work stops after this focused verification.
''')
diff=[]
for name in ['MALIN_reproduction_specification.md','MALIN_implementation_and_verification_details.md']:
 p=B/'supplementary'/name; oldtext=read(p) if p.exists() else ''
 diff+=difflib.unified_diff(oldtext.splitlines(True),read(R/'supplementary'/name).splitlines(True),fromfile='a/supplementary/'+name if p.exists() else '/dev/null',tofile='b/supplementary/'+name)
write('SUPPLEMENTARY_SOURCE_DIFF.patch',''.join(diff))
print('All source/scientific invariants pass. Required reports complete; results and executable artifacts unchanged.')
