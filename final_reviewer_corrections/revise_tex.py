from pathlib import Path
import re,shutil
R=Path(__file__).resolve().parents[1];O=Path(__file__).resolve().parent
def read(n):return (R/n).read_text(encoding='utf-8-sig')
def put(n,t):(R/n).write_text(t,encoding='utf-8')
def sub(n,a,b):
 t=read(n);assert a in t,(n,a[:60]);put(n,t.replace(a,b))
f=read('sections/frontmatter.tex');start=f.index('Transforming textbook');end=f.index('\\noindent',start)
f=f[:start]+'''Transforming textbook exercises into accessible interactions requires more than accurate parsing: source characters, instructional roles and the learner's task must survive successive representations. This targeted methodological Review compares MALIN's extraction, classification and adaptation methods with document parsers, educational interchange, provenance and accessibility standards. It develops eight preservation responsibilities with explicit comparators, normalization policies and pass/fail/undetermined decisions. Established interchange and provenance mechanisms are distinguished from the application-specific synthesis. Bounded executable evidence uses one original French exercise and controlled mutations, without PDF recognition, adaptation generation or browser execution. Forty interface assertions and six targeted character/type checks pass; these are overlapping checks, not independent exercises. Explicit field mapping and separately retained metadata preserve selected fields while exposing word-bank serialization collisions and differing classifier inputs. Independent structural analysis of 278 exported JSON bodies finds 225 strict-schema passes and 278 isolated-model acceptances. All 53 strict failures are accounted for by three disjoint display-property groups and one generator-key naming mismatch. These are compatibility observations against a historical comparator, with unmeasured rendering impact. The procedure is illustrated on the synthetic case; its cross-project usability, pedagogical validity and production integration remain untested.\n\n'''+f[end:]
f=f.replace('Native text, visual regions and semantic structuring address complementary extraction failures.','Source characters and instructional roles need separate preservation checks.').replace('Adaptation categories connect recovered exercises to constrained interactive generation.','Item interchange and provenance standards inform exercise-level decisions.').replace('A synthetic interface test distinguishes native model acceptance from field and provenance preservation.','One synthetic case separates model acceptance from selected-field preservation.')
f=f.replace('p{.26\\linewidth}','p{.32\\linewidth}')
f=f.replace('Keywords & Source preservation; semantic roles; interface conversion; accessible interaction.','Keywords & Textbooks; Accessibility; Multimodality; Extraction; Classification; Adaptation; Reproducibility.')
f=f.replace('Published component studies; reference Patty source; privately frozen text--style source; restricted adaptation exports. Content-free supporting protocols and examples accompany the analysis.','Published studies and a local S1/S2 candidate; exact source contracts and textbook-derived archives require authorized access. No public deposit is claimed.')
f=f.replace('\\centering\\small\n\\caption{Scope','\\centering\\small\\renewcommand{\\arraystretch}{1.15}\n\\caption{Scope')
put('sections/frontmatter.tex',f)

# Retain the official template's top-level Method details and improve thematic hierarchy within it.
m=read('main.tex')
m=m.replace('\\input{sections/review_design}','\\subsection{Review design and comparative methods}\n\\input{sections/review_design}')
m=m.replace('\\input{sections/preparation}','\\subsection{Preservation decisions and implementation evidence}\n\\input{sections/preparation}')
m=m.replace('\\input{sections/evaluation}','\\subsection{Verification and methodological implications}\n\\input{sections/evaluation}')
put('main.tex',m)
for name in ['review_design','literature','preparation','components','latest_implementation','workflow','evaluation','discussion']:
 t=read('sections/'+name+'.tex').replace('\\subsubsection{','\\paragraph{').replace('\\subsection{','\\subsubsection{')
 put('sections/'+name+'.tex',t)
sub('sections/discussion.tex','\\subsubsection{Discussion}','\\subsubsection{Methodological implications and limits}')
sub('sections/review_design.tex','A focused update on 16 November 2026 added image-to-structure parsing, constrained decoding and accessibility standards.','Focused updates on 16--17 November 2026 added image-to-structure parsing, constrained decoding, item interchange, provenance and accessibility standards.')
with (R/'sections/review_design.tex').open('a',encoding='utf-8') as f:f.write('''\n\\paragraph{Common evidence boundary.}
The preservation procedure is a normative synthesis illustrated by one authored record and controlled mutations. Executed checks concern representation and validation, not recovered PDF reading order, style metadata, multipart/table/mathematical structure, classifier inference, generated adaptation, browser behavior or expert approval. The latest extraction/classification route has no matched trace into Patty adaptation. Reported component scores retain their original populations and implementations; source manifests and self-stored digests identify supplied bytes, not authenticated provenance. These boundaries apply throughout the review.\n''')

# Replace the long enumeration and the implementation-concordance table with one operational table.
prep=read('sections/preparation.tex');prep=prep[:prep.index('\\paragraph{A preservation decision procedure.}')]+r'''\paragraph{Operational decisions.}
Each record retains source identity/version, input condition, chosen mechanism, transformation, reference comparator, normalization policy, outcome and unsupported claims. Table~\ref{tab:pattycontracts} gives the eight decision rules; S1 specifies their full evidence records and worked application. Fail blocks the affected use; missing evidence yields undetermined, rather than a presumed pass. D2 owns authorization of pedagogical changes and D7 checks their rendered realization.

The default is exact Unicode code-point, list-order and key-presence equality: NFC/NFD, spaces/nonbreaking spaces, CRLF/LF, French punctuation, intentional blanks/errors, ligatures and hyphenation remain distinct. A separately logged matching copy may normalize only for alignment; it never authorizes overwriting learner-visible content. Defective PDF text layers, ambiguous reading order and missing/duplicate characters require comparison with page evidence and adjudication. No numerical fidelity tolerance is validated here.

\begin{table}[htbp]\centering\footnotesize\renewcommand{\arraystretch}{1.16}
\caption{Operational preservation decisions. P/F/U: pass/fail/undetermined. Comparison is against an identified source or authorized task record, not plausibility. Only flat-field, word-bank and declared-asset subchecks are executed by the prototype; typography/style overrides, multipart/table/math mappings and all rendered or expert judgments remain outside it. Full rules and the historical L/H field concordance are in S1/S2.}
\label{tab:pattycontracts}
\begin{tabularx}{\linewidth}{@{}p{.14\linewidth}p{.25\linewidth}Y@{}}\toprule
Responsibility & Input and comparator & Verification, policy and outcome\\\midrule
D1 Characters & PDF text/page; ordered source transcription & Compare protected code points and region order without normalization. P: reference equality; F: adjudicated mismatch; U: unresolved source/encoding/order.\\[3pt]
D2 Roles/task & Role/part tree, cells/spans, math and task objective & Map each required unit and authorized reformulation. P: correspondence and operation retained; F: lost unit, changed demand or solution disclosure; U: missing task/expert comparator.\\[3pt]
D3 Word bank & Ordered list, target bank text, retained metadata & Require exact list recovery and target text equal to declared join. Preserve blank/error entries; reject unsupported marker syntax. U if reference metadata is absent.\\[3pt]
D4 Assets & Crop bytes/IDs and source/page/owner map & Resolve supported references and compare bytes/digests; assess ownership and task-aware alternatives separately. F: bad link/owner or answer disclosure; U: absent source adjudication.\\[3pt]
D5 Class & Vocabulary/version and decision-origin record & Separate prediction, import and override. P: identity/vocabulary/origin agree; F: unsupported/unattributed class; U: missing run or label map.\\[3pt]
D6 Structure & JSON bytes, exact schema/model/version & Reject duplicate keys; compare strict, model and serialized-field results separately. F: validator violation; U: unknown intended generating schema. Syntax is not task fidelity.\\[3pt]
D7 Interaction & Output/renderer and D2 task authorization & Test controls, focus/state and source response demands. F: broken operation, answer leakage or unauthorized recall-to-recognition change; U: missing renderer/expert evidence.\\[3pt]
D8 Release & Approved revision, reviewer authority and export & Compare exact approved and released versions; retain omissions. F: stale/unapproved release under declared policy; U: missing events/gate evidence.\\\bottomrule
\end{tabularx}\end{table}

These responsibilities guide selection of complementary mechanisms, rather than a parser ranking. QTI and publishing/provenance standards supply established representations; the decisions determine what source- and task-specific evidence a concrete transformation must retain. Their cross-project actionability and expert agreement have not been evaluated.
'''
put('sections/preparation.tex',prep)
w=read('sections/workflow.tex');a=w.index('\\begin{table}');b=w.index('\\end{table}',a)+len('\\end{table}')
(O/'supporting_materials/S2/historical_stage_contracts.tex').write_text(w[a:b],encoding='utf-8')
w=w[:a]+w[b:];put('sections/workflow.tex',w)
sub('sections/latest_implementation.tex','Table~\\ref{tab:pattycontracts} specifies preservation requirements for source/page identity, textual fields, word banks, styles and crop-to-asset links.','Table~\\ref{tab:pattycontracts} specifies operational preservation decisions; S2 retains the historical field concordance. Typography, font/color overrides and structured multipart/table/math content are requirements outside the flat-field prototype, which neither maps nor tests those channels.')
sub('sections/latest_implementation.tex','An experimental converter implements a strict numbered-exercise subset','An isolated converter implements a strict numbered-exercise subset')
sub('sections/latest_implementation.tex','Reverse mapping first requires native','Here the source exercise record is the pre-conversion JSON object, the Patty payload is the French-field target, and the envelope combines that payload with separately retained sidecar metadata. Reverse mapping first requires native')
sub('sections/latest_implementation.tex','canonical-content digest.','record digest. It hashes the pre-conversion JSON record serialized with sorted object keys, original string code points/list order, UTF-8 without ASCII escaping, and compact comma/colon separators; nonstandard numbers are rejected. This serialization does not normalize text or identify the original textbook PDF.')

e=read('sections/evaluation.tex');a=e.index('The revised prototype');b=e.index('\\paragraph{Structural verification',a)
e=e[:a]+r'''Forty deterministic interface assertions pass on one exercise and controlled mutations using Python~3.12.14/Pydantic~2.14.3. They cover source-field recovery, null and absent-key states, target/sidecar word-bank consistency, supported asset references and declared ownership, class/context retention and unsupported-input rejection. The changed-text assertion checks the target statement, not arbitrary payload integrity. Six additional targeted checks preserve NFD text, CRLF, nonbreaking spaces, empty/whitespace-only labels and leading-zero number strings, and reject integer exercise numbers rather than coercing them. Eight standard-library helper assertions separately check canonicalization and strict decoding, including duplicate-key rejection. These overlapping checks are not independent exercise trials.

Two counterexamples explain the verification boundary. Recovery from a sidecar can succeed even when target word-bank text is corrupted; therefore the target text must equal the declared list join before reconstruction. Image syntax placed in labels can evade scalar-field scanning; the supported subset consequently rejects it there, even for an existing asset. The marker grammar is the declared \texttt{\textbackslash image\{ID\}} form in five scalar text fields, not a general HTML/Markdown image parser. Other markup is not claimed as resolved image syntax. Native word-bank collisions remain possible while distinct envelopes round-trip exactly. A self-stored record digest detects specified inconsistencies, not coordinated replacement of record and digest.

S1 applies all eight decisions to the same fixture. Exact character/field copying and declared-asset/class retention have passing technical subchecks. PDF/OCR recovery, role inference, typography/style overrides, multipart/table/math structure, pedagogical authorization, adaptation generation, browser interaction and approval/release are unexecuted or undetermined. Historical classifier assembly differs from the actual latest consumer input. S2 gives executable code, literal expectations, outcomes and the precise source-access tiers; no population accuracy or inter-rater agreement is estimated.

'''+e[b:]
a=e.index('The earlier analysis used Pydantic');b=e.index('\\begin{table}',a)
e=e[:a]+r'''A separate serialization check uses Pydantic~2.10.6 to compare retained fields; acceptance agrees with the isolated 2.14.3 check. These are distinct from archive-to-schema recomputation. S2 supplies safe-inspection bounds, canonicalization, exact source hashes, commands and original checker fixtures; authorized model/schema files are still required. The cohort labels denote textbook editions, not verified generation dates.

'''+e[b:]
# Add a compact cause panel inside the existing export table, preserving visual-element count.
start=e.index('\\label{tab:exportchecks}');end=e.index('\\end{table}',start)
e=e[:end]+r'''\par\smallskip
\begin{tabularx}{\linewidth}{@{}Yrr@{}}\toprule
Exclusive strict-failure cause & Bodies & Version\\\midrule
\texttt{reducedLineSpacing} & 42 & v1\\
\texttt{editable} & 4 & v1\\
\texttt{align} and \texttt{height} together & 6 & 5 v1; 1 v2\\
Generator snake\_case keys instead of required camelCase & 1 & v2\\\midrule
All failing bodies (disjoint groups) & 53 & 51 v1; 2 v2\\\bottomrule
\end{tabularx}
'''+e[end:]
a=e.index('The cohort contains 275 v1');b=e.index('Six of the 278 bodies',a)
e=e[:a]+r'''The cohort contains 275 v1 and three v2 bodies. The failure groups in Table~\ref{tab:exportchecks} are disjoint: $42+4+6+1=53$. Within the six-body group, \texttt{align} and \texttt{height} occur together; they are not twelve failures. The remaining v2 body supplies \texttt{items\_per\_page} and \texttt{color\_index}, whereas the schema requires \texttt{itemsPerPage} and \texttt{colorIndex}: two unexpected and two missing keys describe one body. These naming forms are accepted by the isolated model. This completes the accounting without assuming the historical schema was the intended producing schema.

Full validation yields 53 root \texttt{anyOf} errors. Error trees also include deliberately nonmatching version/type branches; S2 separates these from applicable-branch diagnostics. The latter contain 313 validation-error nodes and 328 offending/missing-key occurrences, not 328 distinct bodies. For the display properties, observed occurrences are 252 for \texttt{reducedLineSpacing}, 42 for \texttt{editable}, and 15 each for \texttt{align}/\texttt{height}. An in-memory diagnostic removing only those four names leaves one failing body; additionally renaming the two generator keys leaves none. Original exported bodies are never repaired or overwritten.

The serialization check observes removal of the four additional display properties; the reference renderer consumes the generator aliases but does not identify those four names as typed display inputs. Rendering impact was not measured. The result illustrates the difference between a selected strict-schema comparator and permissive model acceptance; it does not measure pedagogical failure, interchange effectiveness or necessary visual loss. With three v2 bodies, version-specific findings remain descriptive.

'''+e[b:]
e=e.replace('The first two recover text','The first two recover text')
e=e.replace('differs substantially between methods','differs numerically between methods')
e=e.replace('The weights are explicitly described as heuristic',r'Here $R_{\mathrm{id}}$, $F_{\mathrm{text}}$, $S_{\mathrm{JSON}}$, $R_{\mathrm{img}}$ and $S_{\mathrm{labels}}$ correspond respectively to the exercise-ID recall, content-text F1, JSON-structure, image-recall and labels rows of Table~\ref{tab:hybrid}. The weights are explicitly described as heuristic')
e=e.replace('these differences are compatible with rounding.','these differences are compatible with propagated input rounding. For component uncertainty of $0.0005$, a conservative bound on the product is $0.00100025$ before rounding the displayed global score; S2 gives per-configuration arithmetic. This does not recover the unavailable underlying predictions.')
e=e.replace('If those are the same predictions, threshold and aggregation,','For a single precision/recall pair, F1 cannot exceed their maximum, already below those displayed F1 values. If those are the same predictions, threshold and aggregation,')
put('sections/evaluation.tex',e)

c=read('sections/components.tex').replace('and $\\mathcal F$ the set of extracted image files.','and $\\mathcal F$ the set of extracted image files; $\\pi$ maps a referenced crop identifier to its extracted file.')
c=c.replace('Generator descriptors are excluded from these counts.','The unit is presence of a materialized control kind in a distinct JSON body, counted at most once per kind; generator descriptors are excluded. One body contains both free-text and selection controls and one has no materialized controls, so the sum of counts equaling 278 is coincidental.')
put('sections/components.tex',c)

lit=read('sections/literature.tex');pos=lit.index('\\begin{table}')
lit=lit[:pos]+r'''Existing educational interchange already addresses structured items. QTI~3 represents interactions, response processing and composite items and integrates accommodation mechanisms developed in APIP; its accessibility provisions still require content authoring and delivery-system checks \cite{qti3}. H5P packages media, content parameters and library/semantics definitions for runnable interactions \cite{h5pspec}. Neither establishes a demonstrated mapping from Patty's v1/v2 JSON. PROV-O supplies entities, activities, agents and derivation relations for transformation records \cite{provo}; retaining such assertions does not authenticate them. EPUB Accessibility~1.1 specifies publication conformance and discoverability metadata, while DAISY's publishing guidance situates EPUB packaging and text/audio access \cite{epuba11y}. These are established mechanisms, not new MALIN inventions. The review's contribution is to connect them to protected exercise content, authorized task changes and concrete evidence obligations.

Version freezes delimit the architectural comparison. Docling's 2024 v1 report is retained for its explicit backend/assembly description, not as a claim about current 2.x software. The MinerU2.5 report version is likewise distinct from later software releases and the 2026 Pro model; S1 records these dates. olmOCR~2 predates the search update: its October 2025 report describes binary text, reading-order, table and formula checks and synthetic test generation \cite[Sections~2--3]{olmocr2}. It is relevant prior art for property-level document verification, but its OCR targets do not establish preservation of a learner's operation. No new comparative parser performance is inferred.

'''+lit[pos:]
lit=lit.replace('A: documented architecture; D: source-demonstrated mechanism; NR: not reported for the examined target; NA: not applicable. D is not independent replication.','A: documented architecture; D: mechanism demonstrated in its source; NR: not documented for the examined target; NA: outside that method\'s task. D is not independent replication; NR does not imply inability.')
lit=lit.replace('olmOCR v1 \\cite{olmocr} & A: document anchoring/linearization & NR: adaptation provenance and review release\\\\','olmOCR v1/2 \\cite{olmocr,olmocr2} & A: anchoring; D: binary document checks & NR: exercise-task equivalence\\\\\nQTI 3 / H5P \\cite{qti3,h5pspec} & A: item/interaction interchange and packaging & NR: a validated Patty mapping\\\\\nPROV-O \\cite{provo} & A: transformation/agent provenance model & NA: pedagogical verification; NR: authentication\\\\\nEPUB Accessibility \\cite{epuba11y} & A: publication conformance/metadata & NR: learning-demand equivalence\\\\')
lit=lit.replace('rather than choose one parser as a universal solution.','rather than choose one parser as a universal solution. Versioned schemas and explicit validation vocabularies supply structural assertions, while migration and retained-field checks require a separate mapping contract \\cite{jsonschemaval}.')
put('sections/literature.tex',lit)

d=read('sections/discussion.tex').replace('provide direct technical evidence for version-aware interchange.','illustrate divergence between a historical strict comparator and permissive acceptance.').replace('The 278-body structural analysis strengthens evidence for version-aware output handling, while leaving integration effectiveness unresolved.','The 278-body analysis is descriptive evidence about those stored representations and chosen validators; it does not establish that version-aware handling improves integration effectiveness.')
put('sections/discussion.tex',d)
co=read('sections/conclusion.tex').replace('the 40-assertion prototype suite on one exercise and controlled mutations','selected interface assertions and exact-character/type checks on one exercise and controlled mutations')
put('sections/conclusion.tex',co)
dec=read('sections/declarations.tex');a=dec.index('The analysis uses');b=dec.index('\\section*{Declaration',a)
dec=dec[:a]+r'''S1 contains the documentary inventory, criterion comparison, operational specification and worked decision record. S2 contains the original fixture/SVG, converter, expectations/results, strict input decoder, archive and failure-accounting scripts, content-free per-body verdicts, source hashes and reproduction commands. A versioned local candidate separates three access tiers: original utility checks requiring no source checkout; model/schema-linked tests requiring four specified frozen source files; and real-cohort replay additionally requiring four protected ZIPs. No third-party source or textbook-derived body is redistributed in the candidate, and no public deposit or granted access is asserted. The access matrix specifies exact file/hash requests and rights-review steps. External distribution arrangements and a responsible institutional contact are not established. Historical predictions and generation/review provenance remain unavailable. The reference source is identified by commit \texttt{9bc8e7e} \cite{pattyaudit}, without assuming the external repository link currently grants access.

'''+dec[b:]
dec=dec.replace('S2: revised original synthetic interface example, 40 assertion results, archive-to-cohort/schema/model verification, copyright-free checker fixtures, source evidence identifiers and access procedures.','S2: original synthetic interface example and finite assertion results; exact-character/type and strict-decoding checks; archive-to-cohort/schema/model and complete cause accounting; content-free verdicts; original fixtures, source identifiers, dependency pins and access-tier commands.')
put('sections/declarations.tex',dec)

# Use precise Patty terminology in the converter description only; keep native PDF text intact.
for name in ['latest_implementation','evaluation']:
 t=read('sections/'+name+'.tex').replace('native payload','Patty payload').replace('native properties','Patty properties').replace('native model','Patty model').replace('native word-bank','Patty word-bank').replace('native text alone','Patty bank text alone').replace('native \\texttt{autre}','Patty \\texttt{autre}').replace('native/sidecar','target/sidecar')
 put('sections/'+name+'.tex',t)
for p in ['MALIN_preservation_decisions.csv','MALIN_method_decision_procedure.md']:
 src=O/'supporting_materials'/('S1_operational_decisions.csv' if p.endswith('.csv') else 'S1/OPERATIONAL_PRESERVATION_SPECIFICATION.md')
 shutil.copy2(src,R/'supplementary'/p)
shutil.copy2(O/'WORKED_PRESERVATION_DECISION.md',R/'supplementary/MALIN_worked_decision.md')

bib=r'''
@techreport{qti3,
 author={{1EdTech Consortium}}, title={Question \& Test Interoperability (QTI) 3.0 Best Practices and Implementation Guide}, institution={1EdTech Consortium}, year={2024}, note={Specification version 3.0.1; document version 2.0, 1 October 2024}, url={https://www.imsglobal.org/spec/qti/v3p0/impl}}
@misc{h5pspec,
 author={{H5P}}, title={The .h5p Specification}, note={Official developer documentation, accessed 17 November 2026}, url={https://h5p.org/documentation/developers/h5p-specification}}
@techreport{provo,
 author={Lebo, Timothy and Sahoo, Satya and McGuinness, Deborah}, title={PROV-O: The PROV Ontology}, institution={World Wide Web Consortium}, year={2013}, note={W3C Recommendation, 30 April 2013; editors}, url={https://www.w3.org/TR/2013/REC-prov-o-20130430/}}
@techreport{epuba11y,
 author={{World Wide Web Consortium}}, title={EPUB Accessibility 1.1: Conformance and Discoverability Requirements for EPUB Publications}, institution={W3C}, year={2024}, note={W3C Recommendation, 17 October 2024}, url={https://www.w3.org/TR/2024/REC-epub-a11y-11-20241017/}}
@misc{olmocr2,
 author={Poznanski, Jake and Soldaini, Luca and Lo, Kyle}, title={olmOCR 2: Unit Test Rewards for Document OCR}, year={2025}, note={arXiv preprint 2510.19817, version 1, 22 October 2025}, url={https://arxiv.org/abs/2510.19817v1}}
@techreport{jsonschemaval,
 author={Wright, Austin and Andrews, Henry and Hutton, Ben}, title={JSON Schema Validation: A Vocabulary for Structural Validation of JSON}, institution={JSON Schema}, year={2022}, note={draft-bhutton-json-schema-validation-01, 16 June 2022; Internet-Draft, not an RFC}, url={https://json-schema.org/draft/2020-12/json-schema-validation}}
'''
put('references.bib',read('references.bib')+bib)
print('Targeted manuscript changes applied after evidence/test completion. Six verified reference keys added.')
