from pathlib import Path
from collections import Counter
import json,re,hashlib,difflib,zipfile
R=Path(__file__).resolve().parent.parent; Q=Path(__file__).resolve().parent; B=Q/'baseline'
read=lambda p:p.read_text(encoding='utf-8')
write=lambda name,t:(Q/name).write_text(t.strip()+'\n',encoding='utf-8')
changes=json.loads(read(Q/'paragraph_and_phrase_changes.json'))
qa=json.loads(read(Q/'final_qa.json')); v=json.loads(read(Q/'verification.json'))
assert not qa['log_issues'] and not v['rendered_link_errors']
unchanged=['main.tex','references.bib','sections/frontmatter.tex','sections/literature.tex']
for name in unchanged: assert (R/name).read_bytes()==(B/name).read_bytes(),name
old='\n'.join(read(p) for p in sorted((B/'sections').glob('*.tex')))
new='\n'.join(read(R/'sections'/p.name) for p in sorted((B/'sections').glob('*.tex')))
commands=r'\\(?:cite\w*|ref|autoref|cref|Cref|label)\*?(?:\[[^\]]*\])*\{[^}]+\}'
assert Counter(re.findall(commands,old))==Counter(re.findall(commands,new))
for env in ['table','equation']:
 pat=rf'\\begin\{{{env}\}}.*?\\end\{{{env}\}}'
 assert re.findall(pat,old,re.S)==re.findall(pat,new,re.S),env
for name in ['components','preparation','evaluation','discussion','conclusion']:
 assert Counter(re.findall(r'\d+(?:\.\d+)?',read(B/f'sections/{name}.tex')))==Counter(re.findall(r'\d+(?:\.\d+)?',read(R/f'sections/{name}.tex'))),name
for p in (B/'figures').rglob('*'):
 if p.is_file(): assert p.read_bytes()==(R/'figures'/p.relative_to(B/'figures')).read_bytes()
for heading in ['Ethics statements','Declaration of generative AI','Acknowledgments','Supplementary material']:
 def section(t):
  a=t.index('\\section*{'+heading); b=t.find('\\section*{',a+10)
  return t[a:b if b>=0 else None]
 assert section(read(B/'sections/declarations.tex'))==section(read(R/'sections/declarations.tex')),heading
write('NOTES_1_TO_4_RESOLUTION.md',r'''
# Resolution of Notes 1–4

Page references below identify the final canonical 30-page PDF.

1. **Patty presented directly — Background, p.2.** The exact requested sentence now describes extraction, classification, interactive adaptation, human review and export, retaining `lincker2025thesis,pattyaudit,malinplatform`. Duplicate introductory descriptions were consolidated. The separate service and its unverified production handoff remain explicit in §2.1.1 p.3, §2.2.2 pp.10–12, and the conclusion p.25.
2. **Scientific scope replaces document-volume narrative — §2.1.1, p.3.** The opening now states the four research domains and interprets overlapping reports. The 28 inventory items/556 physical pages are retained in supplementary version/selection documentation, explicitly distinguished from independent studies. Eligibility, source types, non-systematic limitations and score comparability remain.
3. **Hybrid architecture replaces chronological emphasis — Background p.2, §2.2.2 pp.8–12.** Visual localization, VLM structuring and native PDF text/typography provide the opening scientific explanation, supported by `lasheb2026hybrid`. Within-study ranking is placed with hybrid results (§2.3.1 pp.17–18). Isolated conversion and missing integration are explained in their technical contexts. Captions on pp.10 and16 clarify published architecture versus examined implementations; figure assets are unchanged.
4. **Version/search metadata relocated — §2.1.1 p.3; Data/code pp.25–26; S1/S2.** Main text retains the actual recorded complementary cutoff of 18 November2026 and selection methodology. Exact session dates, source-file counts, extraction base commit, runtime pins and source concordance are preserved in `supplementary/MALIN_review_and_software_versions.md`, the selection protocol and existing manifests. Patty release/commit remain in Data/code and its software reference. No continuous search interval or screening count was invented.

Exact old/new wording and reasons: `paragraph_and_phrase_changes.json`; baseline-relative source patch: `MANUSCRIPT_SOURCE_DIFF.patch`. No literature search, source audit or model execution was performed.
''')
parts=['# Global narrative changes','',f'{len(changes)} scoped changes in 10 active section files, including two final line-layout adjustments. This ledger covers the complete focused revision, not changes inherited from earlier sessions.','', 'The complete state-of-the-art subsection, frontmatter and numerical tables remain unchanged. Page ranges are final PDF pages.','']
pages={'background':'2–3','review_design':'3','preparation':'7–8','components':'8–15','latest_implementation':'10–12','workflow':'15–17','evaluation':'17–22','discussion':'22–24','conclusion':'24–25','declarations':'25–26'}
for file in dict.fromkeys(c['file'] for c in changes):
 parts+=['## '+file+' — pp.'+pages[Path(file).stem],'']
 parts += ['- '+c['reason'] for c in changes if c['file']==file]
 parts+=['']
parts+=['## Deliberately retained scientific attribution','', 'Published findings, unresolved reporting discrepancies and version-specific schema/model evidence retain explicit attribution. “Historical” is retained where it identifies the actual strict-schema comparator; “latest” remains in the protected approved Abstract. Documentary operations in the structural cohort protocol remain because they define the analysis, not manuscript preparation. Inactive source sections were not rewritten. Access, security and AI-use disclosures were retained.','', 'The architecture, classification and adaptation mechanisms are described directly, while interface-only observations and source-specific implementation limits remain conditional. This is an editorial consistency check, not a new independent peer review.']
write('GLOBAL_NARRATIVE_CHANGES.md','\n'.join(parts))
write('SCIENTIFIC_CONTENT_PRESERVATION_CHECK.md',f'''
# Scientific content preservation

Verified against the recoverable baseline, with final checks repeated after the two layout fixes.

- Byte-identical: main.tex, references.bib, frontmatter (title, approved Abstract, highlights, specifications/graphical abstract), entire state-of-the-art source, and every figure asset.
- All 7 table environments and 3 equation environments are unchanged; D1–D8 decisions, PASS/FAIL/UNDETERMINED, PFU and adjudication remain intact.
- Every citation, reference and label command is retained, including those in captions and tables. Final rendered check: {v['reference_count']} references, {v['source_citation_commands']} citation commands, {v['source_cross_reference_commands']} cross-reference commands, {v['rendered_links_checked']} rendered links, zero link errors. The style remains elsarticle-num.
- Numeric-token multisets match exactly for components, preparation, evaluation, discussion and conclusion. Intentional metadata relocation changes counts/dates/runtime identifiers in review-design, implementation, workflow and Data/code prose; those values are accounted for in RELOCATED_TECHNICAL_INFORMATION.md and S2. This is not a claim that every number remained at its original location.
- Published hybrid results (100 pages/791 exercises; .931 global, .897 content, .998 JSON, .978 image recall) and classifier results (2,566 exercises; .802 accuracy/.714 macro-F1) retain their original protocols and separate study attribution.
- Cohort 278/225/278, 275v1/3v2 and 53 disjoint strict failures (42+4+6+1), occurrence accounting and diagnostic limitations remain unchanged.
- Synthetic procedure, 40 interface assertions, six targeted checks, eight helper checks and seven checker expectations are unchanged in scientific scope. No checks or models were rerun as new experiments.
- PDFMiner/published alignment versus PyMuPDF/service mechanisms; Gemini2.5 versus Patty2.0 call path; 32 study classes versus29 runtime names; manual class assignment; empty-output and approval/export boundaries remain explicit.
- Missing matched service-to-Patty trace, source/asset uncertainty, lack of browser/expert/learner validation and proposed-versus-executed distinctions remain intact.
- Ethics, AI-use declaration, acknowledgments and supplementary disclosure are byte-identical. Data/code is reorganized with its credential-removal/rotation and restricted-access conditions retained. No unrestricted reproducibility is claimed.
- Two figure captions were edited only for terminology and implementation identity. Diagrams, labels, citations, evidence boundaries and AI disclosure remain.
- The new local S1/S2 package preserves the old executable, fixture, result and source-manifest bytes. Only documentation/release manifest changed; it was not uploaded or publicly deposited.

Build: established build/compile.ps1, final PDF {qa['pages']} pages. No overfull boxes, undefined citations/references, duplicate labels or LaTeX errors in final log. All pages rendered; contact sheets and affected pages inspected. No page-boundary word clipping detected.

Final PDF SHA-256: `{qa['pdf_sha256']}`.

Evidence: prebuild_preservation_checks.json, final_qa.json, verification.json, supporting_package_verification.json, compilation_console.txt, layout/, baseline/ and the exact reversible source patch. Checks establish preservation and rendering integrity, not independent scientific validation or journal acceptance.
''')
write('REVISION_SUMMARY.md',f'''
# Professional scientific narrative revision — completed

Single focused editorial revision of the canonical 30-page MethodsX Review. Patty is presented through its role and implemented mechanisms. The hybrid extraction introduction explains visual localization, semantic structuring and native-text/typographic fidelity. Review scope and scientific evidence replace documentary-volume narration. Version/search details remain in S1/S2 and Data/code, with targeted-review limitations retained.

{len(changes)} scoped edits across10 active section files. Two final formatting edits permit a long field identifier to wrap and replace a printed long URL with a descriptive link to the identical resource. No title/Abstract, state-of-art, table, equation, reference entry or figure asset was changed. No new references, experiments, inference, production-repository changes or review agents.

The complete pipeline remains a methodological relation across distinct evidence objects. This revision does not establish production integration, pedagogical effectiveness or accessibility outcomes.

## Outputs

- Canonical manuscript: `../MALIN_Journal.pdf`.
- Requested revision copy: `MALIN_Journal_Professional_Narrative.pdf` (identical bytes).
- Baseline: `baseline/`, baseline_manifest.json and pre-existing Git-status/diff snapshots.
- Reports: NARRATIVE_DIAGNOSTIC.md; NOTES_1_TO_4_RESOLUTION.md; GLOBAL_NARRATIVE_CHANGES.md; RELOCATED_TECHNICAL_INFORMATION.md; SCIENTIFIC_CONTENT_PRESERVATION_CHECK.md.
- Exact source delta: MANUSCRIPT_SOURCE_DIFF.patch; verified reversible against current sources. It excludes all earlier Git changes.
- Updated local supporting documentation/package: `../supplementary/MALIN_review_and_software_versions.md`, updated selection/reproduction documents; MALIN_S1_S2_Narrative_Candidate.zip. External distribution/licensing conditions remain unchanged.
- Reproduction/QA evidence: final_qa.py, write_final_reports.py, verification.json, final_qa.json, compilation_console.txt, layout/ and the exact change ledger.

## Final verification

30 pages; 39 references; 136 rendered citation/reference links checked without errors. No overfull boxes or unresolved references. All pages rendered and inspected at contact-sheet level; revised Background/scope, both architecture captions, classification interface and Data/code/AI declarations additionally inspected at full-page resolution. Scientific preservation checks pass. The approved Abstract and literature review remain byte-identical.

Final PDF SHA-256: `{qa['pdf_sha256']}`.

Remaining substantive research/access limitations are unchanged and disclosed in the manuscript; they were not resolved by narrative editing. This session ends here without a new review or scientific redesign cycle.
''')
# supplementary-only exact text diff, separate from the manuscript patch
sp=[]
for name in ['MALIN_review_selection_protocol.md','MALIN_reproduction_specification.md','MALIN_review_and_software_versions.md']:
 oldp=B/'supplementary'/name; newp=R/'supplementary'/name
 oldtext=read(oldp) if oldp.exists() else ''
 sp.extend(difflib.unified_diff(oldtext.splitlines(True),read(newp).splitlines(True),fromfile='a/supplementary/'+name if oldp.exists() else '/dev/null',tofile='b/supplementary/'+name))
write('SUPPLEMENTARY_SOURCE_DIFF.patch',''.join(sp))
assert (R/'MALIN_Journal.pdf').read_bytes()==(Q/'MALIN_Journal_Professional_Narrative.pdf').read_bytes()
print('All final preservation assertions passed; required reports written.')
