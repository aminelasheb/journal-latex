from pathlib import Path
import json,csv,re,hashlib
O=Path(__file__).resolve().parent;R=O.parent
def put(n,t):(O/n).write_text(t.strip()+'\n',encoding='utf-8')
inventory=json.loads((O/'recursive_source_inventory.json').read_text(encoding='utf-8'))
matrix=list(csv.DictReader((R/'analysis/literature_matrix.csv').open(encoding='utf-8-sig')))
direct=[x for x in matrix if x['relationship'].startswith('Direct')]
byname={x['source']:x for x in inventory['abstracts'] if '/' not in x['source'].replace('\\','/')}
def clean(t):
 # Stop at document-specific material the generic first pass could include.
 t=re.split(r'(?im)^\s*(?:Index Terms\b|I\.\s*INTRODUCTION|ENCADREMENT\b)',t)[0]
 return t.strip()
contrib={
'P09':'Doctoral comparison of candidate extraction/structuring approaches; overlaps later visual-extraction evidence.',
'P10':'Visual localization/annotation study for textbook components; no demonstrated learner adaptation benefit.',
'P12':'Computer-vision extraction/structuring stages; do not transfer its inconsistent F1 figures to the hybrid experiment.',
'P13':'Hybrid native text/style, illustration detection/crops and model-dependent VLM structuring; extraction only.',
'P14':'Constraints and preliminary generation/evaluation of alternative text; contextual role and answer-leakage limitations.',
'P15':'French report of the noisy/imbalanced adaptation-classification task and fusion study; same evidence family as P19.',
'P16':'Activity/layout textbook modeling, XML representation and preliminary token classification; collection generalization matters.',
'P17':'Interdisciplinary project poster/requirements; not an independent quantitative study.',
'P18':'Project-level extraction→classification→adaptation and co-design account; no unified performance denominator.',
'P19':'Primary international experiment on32 adaptation classes with CamemBERT/LayoutLMv2/LiLT fusion.',
'P20':'Thesis synthesis of semantic structuring, adaptation/operation classification, incremental learning, alternative-text work and implemented platform; no completed global evaluation.',
'P21':'Qualitative model of expert transcription/review work; not automated-system efficacy.',
'P22':'Accessibility/end-user study design, rather than a completed learning-effect result.',
'P23':'Initial funded project scope and structural/semantic transposition plan; not implementation performance.',
'P26':'Illustration-role classification, different target from adaptation categories; text-only best in this experiment.',
'P27':'French illustration-role paper in same652-pair family as P26.',
'P28':'Poster of the illustration-role study; not a new experiment.'}
t='''# Abstract source synthesis — private working report,18November2026

## Search and deduplication
Recursively inventoried374 PDF/DOCX/LaTeX files under the documentary parent directory:191PDF,4DOCX,179LaTeX,177 byte-distinct objects. Git internals, vendored dependencies and installation caches were excluded; archival manuscript/review/recovery/build versions were included. Exact duplicate files were hashed before extraction.56 abstract-bearing objects were detected (including unrelated literature/templates and PDF/LaTeX renditions); these are not56 MALIN publications. All paths/hashes, extraction scope and errors(0) are in recursive_source_inventory.json. PDF first4 pages were inspected,12 for the thesis; the English thesis abstract is additionally recorded below. Source/results verification uses original full-text pages, not abstracts alone.

The existing28-document inventory identifies17 directly related records. French/international reports and posters of the same experiment remain separate texts for comparison but one evidence family for claims. Templates, external literature, implementation figure PDFs and PaperOrchestra example articles are not original MALIN evidence. The4DOCX files yielded no additional original MALIN research abstract. No formal abstract is invented for image-only posters. The provided original PDFs remain untouched.

## Scientific reconstruction
The project first specifies source activities and accessibility requirements, then studies extraction/structuring and adaptation-category prediction. Later hybrid extraction combines native text/typography with YOLOv11x crops and VLM organization. Gemini uses one request; Llama/Qwen use sequential text/visual association and merging, so results compare complete configurations rather than identical orchestration. The published classifier evaluates32 classes and model fusion; the inspected historical Patty runtime instead has29 routing names and a textual CamemBERT route. Patty documents category-specific language-model generation, typed output validation, deterministic interactive rendering and operator correction/export. The review's contribution is to analyze preservation across those transformations, not merge separate scores into whole-system validation.

## Discrepancies and evidence exclusions
- P12 precision/recall and F1 disagree under a shared-population/aggregation interpretation. Its93/98% abstract claims are not imported into the new Abstract.
- The P20 thesis's2578/2579 counts and detector-version differences are not silently reconciled with the CBMI2566 corpus or hybrid791 test set.
- P26's majority-baseline discrepancy does not license replacing its result with a pipeline score. Illustration-role prediction is complementary and not established as an automatically invoked adaptation stage.
- P18 broadly says adaptations are evaluated with children; P20 reports four-child sessions whose analysis is pending and a planned918-exercise evaluation. No accessible-system or learning-benefit effect is inferred.
- P13's original abstract contains strong language about cost reduction and OCR distortions; this Review does not adopt a measured cost-saving claim or universal fidelity guarantee.
- The independent278-body export checks (225 strict /278 isolated-model passes) concern a restricted convenience cohort with unknown generating release. They are not adaptation-quality or learner metrics. They remain in the paper but are omitted from the selected Abstract to prioritize AI methods, quantitative published evidence and Patty.
- DigiCPA/P11 is explicitly adjacent and outside the MALIN pipeline, per the user's correction. Its SAM/CPA methods and worksheet numbers are excluded.

## Publication-by-publication evidence and original abstracts
Original abstract wording below is extracted from user-provided PDFs and retained privately. Line-break hyphenation/extraction artifacts are not treated as authorial scientific differences. Metadata/protocol/limitations reuse the existing source-specific literature matrix and are checked against the relevant original full texts for every selected claim. No new experiment is implied.
'''
for x in direct:
 a=byname.get(x['file']);abstract=clean(a['abstract']) if a else 'No separately labelled textual abstract recovered. Poster/project panel is not relabelled as a scientific abstract.'
 t+=f"\n### {x['id']} — {x['title']}\n\nYear/venue: {x['year']}; {x['venue_and_pages']}.\n\nOriginal abstract:\n\n{abstract}\n\nObjective: {x['objective']}.\n\nModels, data and protocol: {x['method_data']}.\n\nSource-reported numerical/results evidence: {x['results']}.\n\nContribution: {contrib[x['id']]}\n\nPipeline relation: {x['pipeline_role']}.\n\nLimits: {x['limitations']}.\n\nOriginal full-text locators: {x['evidence_pdf_pages']}. Source file: {x['file']}.\n"
thesis=(R/'analysis/fulltext/P20.txt').read_text(encoding='utf-8',errors='replace')
eng=thesis.split('===== P20 PDF PAGE 10 =====')[1].split('===== P20 PDF PAGE 11 =====')[0];eng=re.split(r'Keywords\s*:',eng)[0].strip();t+='\n### P20 — English abstract, physical PDF p10\n\n'+eng+'\n\nThis is a second-language abstract of the same thesis, not another scientific result.\n'
history=[x for x in inventory['abstracts'] if x['malin_context'] and 'journal-latex' in x['source'] and 'PaperOrchestra' not in x['source']]
groups={}
for x in history:
 # Matching only: join line-wrap hyphenation; retain original extracted text for inspection.
 normalized=re.sub(r'-\s*\n\s*','',x['abstract']);normalized=re.sub(r'\s+',' ',normalized).strip()
 key=hashlib.sha256(normalized.encode('utf-8')).hexdigest();g=groups.setdefault(key,{'text':x['abstract'],'sources':[]});g['sources'].append(x['source'])
t+='\n## Archived MethodsX manuscript abstract comparison\n\nThese are derived drafting histories, not additional publications. Byte-level copies were deduplicated first; normalization here only joins PDF line-wrap hyphens/whitespace for comparison. Some PDF/LaTeX presentations still differ typographically and are retained separately. Earlier variants emphasize pipeline claims; later variants overemphasize executable assertions and schema errors. The preceding173-word draft restores AI results but omits Patty by name, explaining its inadequate destination visibility. These historical texts are compared rather than adopted as primary evidence.\n'
for i,g in enumerate(groups.values(),1):t+=f"\n### Historical abstract group{i}\n\nLocations: "+'; '.join(g['sources'])+'\n\n'+g['text']+'\n'
t+='\n## Excluded contextual/adjacent records\n\n'+ '\n'.join('- '+x['id']+': '+x['title']+' — '+x['relationship'] for x in matrix if x not in direct)+'\n'
put('ABSTRACT_SOURCE_SYNTHESIS.md',t)
d=json.loads((O/'candidates.json').read_text())
cand='# Internally developed alternatives\n\nAll versions are based on source evidence, not paraphrases of the preceding Abstract. Whitespace-delimited word counts treat hyphenated compounds as single words.\n'
for k,label in [('A','AI pipeline/models emphasis'),('B','Methods/quantitative evidence emphasis'),('C','Balanced MethodsX Review emphasis'),('Selected','Selected refinement of C')]:cand+=f"\n## Candidate{k} — {label} ({len(d[k].split())} words)\n\n{d[k]}\n"
put('ABSTRACT_CANDIDATES.md',cand)
put('ABSTRACT_SELECTION_RATIONALE.md','''# Selection rationale

Selected a194-word refinement of candidateC. It opens with the concrete adaptation problem and motor/visual needs, introduces MALIN immediately, follows PDF→exercise→category→interactive delivery and names Patty as the tangible web-platform destination. Model names have roles: YOLOv11x crops, Gemini/Llama/Qwen configuration-dependent structuring, CamemBERT/LayoutLMv2/LiLT adaptation classification and language-model generation in Patty.

| Criterion | A | B | C / selected |
|---|---|---|---|
| First-reader clarity | Clear but reads like sequential component summary | Metrics/validation more dominant | Problem→AI mechanisms→separate evidence→Patty→Review value |
| Model specificity | Strong, most models named | Some names compressed | Selected restores all relevant model families without parameter lists |
| Workflow and Patty | Present | Present | Platform role explicit: prompts, typed validation, HTML, human review/correction/export |
| Quantitative evidence | Published studies separated | Adds278/225/278, consumes platform/method space | Keeps primary extraction/classification populations and metrics |
| Review fidelity | Preservation value is brief | Stronger validation framing than needed | Critical preservation methodology, no new-system experiment claim |
| Caution | Bridge and outcome limits explicit | Many separate caveats | One closing sentence distinguishes unverified latest handoff and unvalidated outcomes |
| Readability/economy | Good | More audit-like | Best balance;194 words, within200 |

The278-body audit remains important supporting evidence in the unchanged body. It is optional in the user's specification and was omitted here because the reader needs more space for models, the methodological synthesis and Patty. No new adaptation score, universal accessibility benefit, deployed fusion ensemble or single integrated experiment is implied. Typed-model validation is stated instead of asserting strict-schema compliance of every generated or exported body. Detailed32-versus29 vocabulary differences remain in the unchanged manuscript;32 explicitly belongs only to the separate published classification study.

## MethodsX editorial check and actual published examples
The current Guide for Authors returned403; the official template URL was also unavailable. The retained official Review templatev6 (September2024), peer_review_cycles/policy/MethodsX-Review-Template.txt, explicitly limits the Abstract to200 words. No new journal requirement or page limit is inferred.

Two actual published MethodsX Review abstracts were examined through publisher-indexed text and their PubMed records:
- Waqas & Humphries, A critical review of RNN and LSTM variants in hydrological time series predictions (2024), DOI10.1016/j.mex.2024.102946. Publisher record identifies Review; [PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/39324077/). It gives the application problem, concrete model families and methodological strengths/limitations. Its generic AI opening and list-like abstract are not copied.
- Goh etal., Assessing the efficacy of machine learning algorithms for syncope classification: A systematic review (2024 collection; online2023), DOI10.1016/j.mex.2023.102508. [PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/38162148/). It connects motivation, selection protocol and denominator-specific findings. MALIN is not a systematic meta-analysis, so neither its screening counts nor pooled-effect format is imitated.

The ATTAC Review search result was informative, but its old methods-x.com host now resolves to a parked domain and the publisher page was403. It is not used as the authority for new journal requirements. The2 verified Review examples guide structure and specificity only; their content and wording are not reproduced. No bibliography change is needed for this private drafting check.
''')
claims=[
('Accessibility problem: multimodal content and intended task for motor/visual needs','P13 abstract/p2 and introduction; P20 abstracts pp8/10,§7.2 pp164–167; P21 pp2–9','Project motivation/qualitative evidence','No effect size or learner benefit claimed'),
('MALIN combines document analysis, CV and generative AI; conceptual full workflow','P16 modeling; P13§3; P20§7.2.2–7.2.3/Figs7.1–7.2','Published architecture + documented implementation','The latest independent extractor-to-Patty handoff is explicitly not verified'),
('Native text/styles + YOLOv11x + VLM exercise structuring','P13§3 pp8–10; Fig4; actual original PDFp9 rechecked','Published extraction architecture','Not historical Patty Gemini2.0-Flash raster path'),
('Gemini/Llama/Qwen use model-dependent prompting','P13§3 physicalp9; Table1 p12','Source-reported model configurations','Gemini one request versus local two-step/merge; not identical orchestration'),
('100pages /791exercises /five publishers; Gemini2.5Flash .897/.998/.978','P13§4/Table1 physicalp12, original PDF reread','Source-reported experiment; source-defined content F1/JSON/image recall','Extraction only; not a new benchmark or deployed current-source score'),
('Separate2566/32 class study, fusion .802 accuracy/.714 macro-F1','P19 dataset physicalp4, Table1 p5; P15 same family','Published70/10/20 stratified exercise split, held-out test; text/layout/vision fusion','32-class research ensemble not assigned to29-name Patty runtime'),
('Patty prompts and structured JSON with language models','P20§7.2.2 physicalp165/Fig7.1; exact frozen adaptation/submission.py','Published implementation + inspected source mechanism','Documented functionality, not new generation-quality measurement'),
('Typed output validation','Frozen adaptation/submission.py line71 calls Exercise.model_validate; adapted.py model contract; current manuscript generation section','Code-inspected mechanism','Permissive model validation is not strict historical schema compliance or task correctness'),
('Deterministic interactive HTML and human review/correction/export','P20§7.2.3/Fig7.2 physicalp166; frozen api_router/export.py render/export selection; api_router/adaptations.py; previous platform_inspection.md','Source-inspected + prior interface-observed','No new UI run, mandatory approval gate, public deployment scale or learner outcome claim'),
('Review contribution: preserve content/roles/image links/decisions across stages','Current operational specification, S1 decisions and comparative synthesis; original P16 semantic model motivates responsibilities','Methodological synthesis/proposed preservation framework','No new extraction algorithm or empirically demonstrated general cross-project utility claimed'),
('Latest extraction-to-Patty integration unverified; outcomes lack experimental validation','P20§7.2.4 physicalpp166–167:918 evaluation prospective; four-child analysis pendingp164; existing interface concordance/feasibility reports','Documentary evidence ceiling and current audit scope','Does not deny historical platform functionality or component experiments')]
cm='# Claim–evidence matrix for the selected Abstract\n\nNumerical claims were checked on the original PDF pages, stored privately in primary_fulltext_checks.json, not solely on publication abstracts. No external model inference or new platform operation was performed.\n\n| Claim | Original source/location | Evidence class/population | End-to-end interpretation control |\n|---|---|---|---|\n'
for row in claims:cm+='| '+' | '.join(row)+' |\n'
cm+='\nSecondary evidence considered but not selected:278 distinct exported bodies,225 strict passes/278 historical-model acceptances (existing independent archive recomputation); no controlled pedagogical adaptation score was found. Potential learner studies and918-reference evaluation are not completed whole-pipeline outcomes.\n'
put('ABSTRACT_CLAIM_EVIDENCE_MATRIX.md',cm)
put('FINAL_ABSTRACT.txt',d['Selected'])
print('Prepared synthesis for',len(direct),'directly related publication/poster records;',len(groups),'archived abstract groups; selected',len(d['Selected'].split()),'words. Manuscript unchanged so far.')
