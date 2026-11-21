from pathlib import Path
from collections import Counter
import json,re,hashlib,difflib,zipfile
R=Path(__file__).resolve().parent.parent; Q=Path(__file__).resolve().parent; B=Q/'baseline'
read=lambda p:p.read_text(encoding='utf-8')
write=lambda name,t:(Q/name).write_text(t.strip()+'\n',encoding='utf-8')
changes=json.loads(read(Q/'changes.json')); qa=json.loads(read(Q/'final_qa.json')); v=json.loads(read(Q/'verification.json'))
modified={x['file'] for x in changes}
for p in (B/'sections').glob('*.tex'):
 name='sections/'+p.name; expected=read(p)
 for x in changes:
  if x['file']==name:
   assert expected.count(x['old'])==1,(name,x['old'][:50]); expected=expected.replace(x['old'],x['new'],1)
 assert expected==read(R/name),name
for name in ['main.tex','references.bib','sections/frontmatter.tex','sections/background.tex','sections/literature.tex','sections/preparation.tex','sections/evaluation.tex','sections/workflow.tex','sections/discussion.tex','sections/conclusion.tex','sections/declarations.tex']:
 assert (R/name).read_bytes()==(B/name).read_bytes(),name
old='\n'.join(read(p) for p in sorted((B/'sections').glob('*.tex')))
new='\n'.join(read(R/'sections'/p.name) for p in sorted((B/'sections').glob('*.tex')))
for kind in ['table','figure','equation']:
 pat=rf'\\begin\{{{kind}\}}.*?\\end\{{{kind}\}}'
 assert re.findall(pat,old,re.S)==re.findall(pat,new,re.S),kind
for p in (B/'figures').rglob('*'):
 if p.is_file(): assert p.read_bytes()==(R/'figures'/p.relative_to(B/'figures')).read_bytes()
for command in ['ref','autoref','cref','Cref','label']:
 assert Counter(re.findall(r'\\'+command+r'\{[^}]+\}',old))==Counter(re.findall(r'\\'+command+r'\{[^}]+\}',new)),command
keys=lambda s:set(k for group in re.findall(r'\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}',s) for k in group.split(','))
assert keys(old)==keys(new)
for key,need in [('CocheMot','word selection'),('CochePhrase','sentence selection'),('EditPhrase','prefilled sentence'),('Echange','reordering'),('Associe','matching')]: assert key in new
for pin in ['gemini-2.5-flash','gemini-2.0-flash','PyMuPDF','PDFMiner']:
 assert pin in read(R/'supplementary/MALIN_implementation_and_verification_details.md')
assert 'gemini-2.5-flash' not in read(R/'sections/latest_implementation.tex') and 'gemini-2.0-flash' not in read(R/'sections/latest_implementation.tex')
assert not qa['log_issues'] and not v['rendered_link_errors']
assert (R/'MALIN_Journal.pdf').read_bytes()==(Q/'MALIN_Journal_Extraction_Pedagogy.pdf').read_bytes()
with zipfile.ZipFile(Q/'baseline/MALIN_S1_S2_Rebalanced_Candidate.zip') as z: before={n:z.read(n) for n in z.namelist()}
with zipfile.ZipFile(Q/'MALIN_S1_S2_Extraction_Pedagogy_Candidate.zip') as z:
 after={n:z.read(n) for n in z.namelist()}
 manifest=json.loads(after['release_manifest.json'])
 for n,h in manifest['files'].items(): assert hashlib.sha256(after[n]).hexdigest()==h,n
 permitted={'release_manifest.json','S1/MALIN_reproduction_specification.md','S2/MALIN_implementation_and_verification_details.md'}
 assert all(before[n]==after[n] for n in before if n not in permitted)
source=next(R.parent.glob('Lincker_*TheseCNAM_Paris.pdf'))
checks={'modified_active_files':sorted(modified),'exact_change_reconstruction':True,'title_abstract_background_related_work_and_conclusion_byte_identical':True,'all_original_experimental_protocols_and_results_source_byte_identical':True,'all_tables_figures_captions_equations_assets_identical':True,'D1_D8_PFU_source_identical':True,'bibliography_identical_and_same_cited_key_set':True,'all_labels_and_cross_reference_commands_preserved':True,'new_categories_examples_verified_from_local_thesis':True,'thesis_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'original_S2_code_fixtures_results_source_manifests_unchanged':True,'rendered_links_checked':v['rendered_links_checked'],'rendered_link_errors':v['rendered_link_errors'],'pages':qa['pages'],'final_pdf_sha256':qa['pdf_sha256']}
write('preservation_checks.json',json.dumps(checks,indent=2))
write('NOTES_RESOLUTION.md',r'''
# Resolution of the two scientific-narrative notes

## Note1 — complementary extraction workflows

§2.2.2, final pp.9–11: the unchanged hybrid architecture comes first, followed by one shared-responsibility transition to Patty. Patty's examined image-based route is explained in terms of input evidence, visual localization and semantic structuring. The independent native-text service is then positioned separately. Text recovered from the PDF versus characters regenerated from pixels is the scientific distinction; exact library and Gemini versions are retained in S2 rather than alternated in the main workflow explanation.

The native-text/English-field interface variant remains explicitly separate from the examined image-based path. Missing alignment-based restoration/crop validation, valid-empty output, ignored fields and the unverified matched handoff remain visible as methodological consequences. The existing handoff/converter sections, published results and source-specific figure caption remain intact. S2's Extraction implementation details and new configuration concordance preserve all previous version/validation descriptions.

Global application: §2.2.3 now introduces the two implemented textual classifier routes through their shared responsibility before stating the consequential word-bank/input difference. Other configuration discussions were checked for the same issue; the generation provenance and v1/v2 passages already distinguish scientific purpose before representation/version detail and were retained.

## Note2 — operation, adaptation category and examples

§2.2.3, final pp.11–13: concepts precede models. The text distinguishes16 pedagogical operations in nine broad families from interaction-based adaptation categories. It presents CM/Coche/Echange/RC/Edite/Texte as six superclasses rather than six total categories. CocheMot, CochePhrase, EditPhrase, Echange and Associe illustrate their meaning. Associe is explicitly placed in CM as in Figure4.3; no intuitive but unsupported remapping is substituted.

The two completion tasks in thesis Table4.1 are explained: choose the supplied on/ont alternative versus supply a freely chosen noun phrase, optionally dictated for adult entry. The Echange example from AppendixD adds supplied-word sentence construction through rearrangement. The paper describes tasks, interaction changes and preservation requirements without reproducing textbook illustrations or reporting new adaptation outcomes.

Study boundaries are explicit: thesis36 initial/33 retained categories; separate3301/16 operation corpus; published2566/32 adaptation experiment; implemented29-name routing. Exclusion rules are source-verified. The existing2578/2579 thesis-count discrepancy and all prior reported performance values remain unmodified in the evaluation section.

§2.2.4, final p.13: the transition explains task operation→adaptation category→generation strategy→reviewed interaction as a conceptual relationship. It expressly does not establish an operation-classification stage in Patty. Category-conditioned prompts, typed output, deterministic HTML and review/correction remain. Existing Table4 continues to explain widget types rather than duplicate the category taxonomy.

Primary evidence and exact printed/PDF locators: VERIFIED_THESIS_EVIDENCE.md and S1/MALIN_pedagogical_category_concordance.md. Existing bibliography entries are reused; no new reference was added.
''')
write('SCIENTIFIC_PRESERVATION.md',f'''
# Preservation and verification

Only sections/components.tex and sections/latest_implementation.tex changed. Reconstruction from the recoverable baseline and exact change ledger matches both final files. All other source sections are byte-identical, including the180-word approved Abstract, Background, state of the art, D1–D8/P/F/U policy, evaluation, discussion, conclusion and disclosures.

All existing tables, equations, figures/captions and visual assets are identical. Every original experimental result and protocol remains in its original source text. New36/33 and3301/16 figures describe source-verified classification inventories/populations; they are not substituted for the2566/32 study,29-name implementation vocabulary or their reported performance. The unresolved2578/2579 discrepancy remains. No new score, experiment, model execution, software integration, expert decision or learner result is introduced.

Six adaptation families are described at the same interaction level as the thesis. The three example tasks are paraphrased from Table4.1/AppendixD, with their preservation obligations identified as methodological interpretation rather than observed effectiveness. Pedagogical-operation classification remains distinct from Patty's documented routing. Protected textbook illustrations are not used in the manuscript or supporting ZIP.

All prior citation keys remain cited. Bibliography bytes/style are unchanged; added citations reuse lincker2025thesis with precise source locators. Final rendered checks:39 references,102 citation commands,19 cross-reference commands,142 citation/reference links; zero link errors. No hardcoded citation numbers. All labels and reference commands are preserved.

S2 preserves exact model/library/parser configurations removed from the extraction narration. The existing scripts, fixture/input assets, assertion outputs, cohort verdicts and source manifests retain identical bytes in the updated local supporting ZIP. No protected-data redistribution or new access authorization is asserted. The source-page PNGs in the internal revision folder are analysis material, not reused publication figures or members of the supporting ZIP.

The established build/compile.ps1 passed:30 pages, no overfull boxes, undefined references/citations, duplicate labels or LaTeX errors. All pages rendered; revised pp.9–14 inspected at full-page resolution. The original source/PDF and pre-existing Git state are recoverable in baseline/ and the Git snapshots. The baseline-relative patch passes a reverse-application check.

Final canonical PDF SHA-256: `{qa['pdf_sha256']}`. The revision PDF copy is byte-identical. Machine evidence: preservation_checks.json, final_qa.json, verification.json and package_verification.json.
''')
write('REVISION_SUMMARY.md',f'''
# Extraction coherence and pedagogical category clarification

Completed the two requested notes in one focused revision.

- §2.2.2 pp.9–11 now moves from the hybrid method to Patty through their scientific responsibilities and input evidence, then positions the independent text–style service separately. Exact Gemini/library configurations are in S2; their fidelity/validation consequences and unverified handoff remain explicit.
- §2.2.3 pp.11–13 defines operation versus adaptation, explains the six adaptation superclasses and uses three verified task examples before presenting models. The thesis36/33, separate3301/16, published2566/32 and implemented29-name contexts remain distinct.
- §2.2.4 p.13 connects task operation, category, LLM strategy and reviewed interaction without inventing an executed pedagogical-operation stage. Table4 and its widget explanation are unchanged.

The thesis was checked directly using text and rendered tables/appendices. The official HAL landing-page request was inaccessible, so no fresh online access is claimed; the supplied full thesis supports the additions. Exact evidence locators and source hash are retained. No new literature or bibliography entry was required.

Unchanged: title/Abstract, Background/state of the art, all published quantitative results/protocols, D1–D8, figures/captions, tables, equations, evaluation, conclusion and disclosures. No experiments, production changes, model inference or new reviewers.

Final PDF:30 pages. Compilation and142 rendered citation/reference links pass without errors; no overfull boxes or unresolved references. Final hash: `{qa['pdf_sha256']}`.

## Deliverables

- Canonical manuscript: `../MALIN_Journal.pdf`.
- Revision copy: `MALIN_Journal_Extraction_Pedagogy.pdf`.
- Exact reversible manuscript delta: MANUSCRIPT_SOURCE_DIFF.patch and changes.json.
- Evidence: VERIFIED_THESIS_EVIDENCE.md; NOTES_RESOLUTION.md; SCIENTIFIC_PRESERVATION.md; preservation_checks.json; verification.json; layout/.
- Recoverable baseline: baseline/ with source, PDF, figures, supplements and previous package; baseline_manifest.json and prior Git snapshots.
- Supplementary documentation: new S1 pedagogical concordance and expanded S2 extraction configuration record, packaged as MALIN_S1_S2_Extraction_Pedagogy_Candidate.zip. Original code/data/result bytes and access restrictions are unchanged; no public release is asserted.

The additions explain prior scientific work and preservation requirements. They do not demonstrate the missing production trace, accessible-use effectiveness or learning benefit. The focused revision is complete.
''')
patch=[]
for name in ['MALIN_implementation_and_verification_details.md','MALIN_pedagogical_category_concordance.md','MALIN_reproduction_specification.md']:
 bp=B/'supplementary'/name; oldtext=read(bp) if bp.exists() else ''
 patch+=difflib.unified_diff(oldtext.splitlines(True),read(R/'supplementary'/name).splitlines(True),fromfile='a/supplementary/'+name if bp.exists() else '/dev/null',tofile='b/supplementary/'+name)
write('SUPPLEMENTARY_SOURCE_DIFF.patch',''.join(patch))
print('Final preservation checks and source/package integrity checks pass. Reports complete.')
