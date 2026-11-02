from pathlib import Path
import re, json, csv
R=Path(__file__).resolve().parents[1]
def put(p,s): (R/p).write_text(s.strip()+'\n',encoding='utf-8')

put('sections/frontmatter.tex',r'''
\begin{center}
{\Large\bfseries\color{navy} MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation\par}
\vspace{8pt}
{\small Authorship, affiliations and corresponding author: TODO: Author confirmation required\par}
\vspace{5pt}
{\small Working manuscript for MethodsX; provisional methodological-review format\par}
{\small Literature and platform inspection: 20 October 2026\par}
\end{center}
\begingroup\small
\noindent\fcolorbox{navy}{lightblue}{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{\textbf{Scientific status.} This manuscript explains the MALIN extraction--classification--adaptation workflow and its scientific development. Published component evaluations, thesis-reported integration and a read-only inspection of the working platform provide different levels of evidence. No new model benchmark or learner experiment is reported. Full-chain effectiveness and reproducible correspondence between deployed and published versions remain to be established.}}
\endgroup

\section*{Article information}
\textbf{Article type:} Method-centred synthesis; Review format pending author/editorial confirmation.\par
\textbf{Keywords:} Textbooks; Accessibility; Multimodality; Extraction; Classification; Adaptation; Reproducibility.

\section*{Abstract}
Transforming a textbook into an accessible exercise requires preserving its instructional content while changing how a learner responds. MALIN addresses this problem through a sequence of multimodal extraction, adaptation-type classification and supervised generation of interactive resources. This manuscript explains the workflow through the scientific problems that motivated its successive methods. Early activity models identified the semantic structure that extraction must recover; collection-dependent parsing and visual detection then motivated a hybrid route combining native PDF text and styles, detected illustrations and vision--language structuring. In the latest published extraction comparison, this route achieved a content-text F1 of 0.897 with Gemini 2.5 Flash on 791 exercises. Downstream classification selects an adaptation category, which conditions generation of a structured interactive representation and its HTML rendering. The thesis documents this connected chain, and inspection of the working MALIN platform corroborates configurable stage transitions and rendered examples. Illustration-role classification informs a complementary visual-accessibility question, without a verified automatic connection to the complete chain. Published component scores do not measure final pedagogical fidelity, accessible usability or expert correction savings. We specify these evidence boundaries and an exercise-level evaluation strategy for determining whether the workflow preserves instructional purpose throughout transformation.

\section*{Review Highlights}
\begin{itemize}
\item Native text, visual regions and semantic structuring address complementary extraction failures.
\item Adaptation categories connect recovered exercises to constrained interactive generation.
\item The working platform supports stage transitions; final accessibility and correction savings still require evaluation.
\end{itemize}

\section*{Graphical abstract}
\begin{center}\input{figures/graphical_abstract.tikz}\end{center}
{\small Original synthesis of the extraction, classification and adaptation chain \cite{lincker2025thesis,lasheb2026hybrid,malinplatform}. The lower line identifies validation requirements, not measured results. All explanatory diagrams were prepared with AI assistance as editable vector code.}

\section*{Specifications table}
\begin{table}[htbp]\centering\small
\caption{Scope of the MALIN workflow described here.}\label{tab:specifications}
\begin{tabularx}{\linewidth}{@{}p{.26\linewidth}Y@{}}\toprule
Subject area & Computer science; educational accessibility.\\
Specific area & Multimodal textbook structuring and expert-supervised adaptation.\\
Workflow & PDF acquisition; semantic extraction; adaptation-category prediction; adapted JSON; interactive HTML; expert review.\\
Central question & How can extraction preserve the information that classification and accessible adaptation need downstream?\\
Resources & Published methods, source thesis, working platform and linked repositories. Textbook corpora have redistribution restrictions.\\
Validation boundary & Component experiments and documented integration; no new full-chain benchmark, correction-effort study or learner trial.\\\bottomrule
\end{tabularx}\end{table}
''')

put('sections/background.tex',r'''
\section{Background}
Textbook accessibility requires a transformation of an activity, not simply a change of file format. A learner may understand an exercise but encounter barriers when copying a sentence, drawing a response or navigating a dense page. MALIN (MAnuels scoLaires INclusifs) studies automated textbook adaptation, initially emphasizing developmental coordination disorder (DCD) and visual disability \cite{anrmalin,lincker2025thesis}. Its operational objective is to recover an exercise, identify the adaptation it requires and produce a usable digital interaction under expert supervision.

The target is grounded in cognitive and practical evidence. Research on counting and subitizing identifies difficulties in children with DCD that cannot be reduced to one visual-tracking explanation \cite{gomez2020}. The Cartable Fantastique documents adaptation through cognitive and pedagogical expertise \cite{cartable2022}. Expert transcription for visual disability similarly involves contextual decisions, verification and feedback \cite{pacini2025}. These findings motivate preserving both task information and the reasoning expected of the learner; they do not establish the effectiveness of automatically generated resources.

Three dependent questions organize the workflow. First, extraction must distinguish instructions, statements, examples, hints and images while preserving their exact content. Second, classification must identify an adaptation category from those recovered fields. Third, generation must turn that category into suitable response controls without solving the exercise. An extraction error can therefore become a pedagogical error downstream: restoring a missing accent in a correction task, omitting a word-bank item or assigning a neighboring illustration can change what the learner is asked to do.

The latest published MALIN extraction method addresses the first dependency through source-text anchoring and visual reasoning \cite{lasheb2026hybrid}. It combines native text and styles, detected image assets and vision--language structuring. Earlier activity models and extraction experiments explain why these channels are needed; adaptation classification and generation explain what they must preserve \cite{lincker2023model,lincker2023classification}. The thesis describes the connected platform, and the working web interface provides inspectable evidence of its stages \cite{lincker2025thesis,malinplatform}.

This manuscript follows that transformation from extraction through classification to accessible output. Its contribution is a technical account of the dependencies, representations and evidence underlying the workflow, together with explicit validation requirements. The latest extraction configuration is the best-performing configuration within its published comparison; no common benchmark establishes superiority over every earlier MALIN method or external parser. Likewise, a working chain does not establish full-chain effectiveness. The account consequently separates evaluated extraction, published classification results, documented adaptation mechanisms and outcomes that still require experimental evidence.
''')

put('sections/review_design.tex',r'''
\subsection{Scope and evidence supporting the workflow}
\label{sec:reviewdesign}
The technical account draws on a supplied corpus of 28 PDFs (556 physical pages), including the MALIN thesis, extraction and classification papers, accessibility studies and contextual practitioner material. A page-resolved inventory, literature matrix and contribution audit accompany the manuscript. Conference versions, posters and thesis accounts of the same experiment are not independent replications. Contextual studies are used for requirements rather than treated as processing components. DigiCPA is outside the MALIN pipeline and is excluded from the architecture described here.

Complementary literature was checked through publisher records, official proceedings, repositories and Crossref. The search is focused rather than a preregistered systematic review. Docling and MinerU are identified as technical preprints in the versions examined \cite{docling,mineru}. Read-only inspection of \url{https://malin.cahiersfantastiques.fr/} on 20 October 2026 examined the extraction, classification and adaptation forms and an existing rendered example \cite{malinplatform}. No batch was submitted and no model inference or user experiment was run. Interface observations establish available controls and visible outputs; they do not independently establish backend execution, model identity or effectiveness. Published, implemented, proposed and unverified capabilities are distinguished throughout.
''')

put('sections/evolution.tex',r'''
\subsection{Why the extraction method evolved}
\label{sec:evolution}
\subsubsection{The activity as the unit to preserve}
An accessible resource must retain an exercise's learning objective while allowing a different response action. This requirement makes the exercise, rather than a paragraph or page, the central unit of processing. The first MALIN document model separates the textbook hierarchy from the page's physical structure \cite{lincker2023model}. Instructions, statements, examples, hints, numbers, indicators and illustrations have distinct roles. Coordinates and typography retain evidence of their visual organization; XML definitions and TEI/DocBook mappings describe their conceptual relationships.

That distinction persists in the later workflow even though serialization changes. A hint must remain distinguishable from the statement because it may be displayed separately; a word bank must remain available when adaptation builds a set of choices. Retaining such roles is a functional requirement for downstream generation, not merely an annotation preference. The early model identifies these requirements without proving that every later JSON schema is a lossless implementation of its XML hierarchy.

\subsubsection{From native-PDF rules to visual localization}
The initial extraction route uses pdfalto and MuPDF to retain words, fonts, images and coordinates. Rules group segments; an HTML annotation interface supports labeling and correction. LiLT with an educationally adapted CamemBERT model then predicts coarse page-region labels \cite{lincker2023model}. Its strong within-collection scores and pronounced decline on an unseen collection expose dependence on familiar page organization. The scientific lesson is that native text is valuable for fidelity, while formatting alone is an unstable guide to semantic ownership across collections.

Visual methods address that limitation by localizing exercises and their constituent regions on rendered pages \cite{lasheb2025inforsid,lasheb2025icalt}. A YOLOv10x route associates words with detected boxes and outputs structured JSON; PDFAlto supplies native text and RapidOCR handles scanned text. The 2025 study reports 157 training and 39 test images for exercise detection, and 110 training and 27 test pages for column detection, drawn from a larger collection of 22 textbooks. The collection's approximately 4,500 pages are not all detector training examples. Annotation geometry, rare classes and complex layouts remain limitations: locating a box does not guarantee correct text, field assignment or grouping.

\subsubsection{Why the latest route combines evidence channels}
A vision--language model can infer the roles and relationships that fixed geometry rules miss, but image-only generation may change source characters. In the thesis's small 69-exercise comparison, native-text routes achieve higher whole-exercise exact match than the image-only Gemini configuration under that protocol \cite[PDF pp.~70--71]{lincker2025thesis}. This is a specific observation, not a universal ranking of architectures. It motivates retaining source text while using visual context for organization.

The 2026 hybrid method makes that division explicit \cite{lasheb2026hybrid}. Native PDF content anchors text and typography; a detector supplies illustration crops and identifiers; the VLM organizes those inputs into pedagogical fields. Post-processing checks references and restores style information. The method therefore addresses different weaknesses with different evidence channels. Its best reported VLM configuration is Gemini 2.5 Flash within a common 100-page extraction test. The absence of cross-generation controlled experiments prevents describing it as empirically superior to every earlier pipeline. It is nevertheless the latest published, quantitatively evaluated extraction route on which the remainder of this account concentrates.

\begin{figure}[htbp]\centering\input{figures/evolution.tikz}
\caption{Original scientific development of extraction. Each transition is motivated by a failure mode, not assumed to be a sequence of deployed software releases. Sources: activity modeling \cite{lincker2023model}, visual extraction \cite{lasheb2025inforsid,lasheb2025icalt}, thesis comparisons \cite{lincker2025thesis} and hybrid extraction \cite{lasheb2026hybrid}.}
\label{fig:evolution}\end{figure}
''')

# Preserve verified technical detail, but arrange it around the current extraction route.
old=(R/'sections/components.tex').read_text(encoding='utf-8')
hybrid=old.split('\\subsubsection{Hybrid vision--language extraction with source-text anchoring}')[1].split('\\subsubsection{Exercise classification')[0]
classification=old.split('\\subsubsection{Exercise classification under noisy and imbalanced supervision}')[1].split('\\subsubsection{Illustration-role')[0]
visual=old.split('\\subsubsection{Illustration-role classification and visual adaptation}')[1].split('\\subsubsection{Accessible generation')[0]
adapt=old.split('\\subsubsection{Accessible generation and human supervision}')[1].split('DigiCPA reports')[0]
put('sections/components.tex',r'''
\subsection{Extraction: from PDF evidence to a structured exercise}
\label{sec:components}
\subsubsection{Inputs and complementary processing branches}
'''+hybrid+r'''
\begin{figure}[htbp]\centering\input{figures/hybrid_extraction.tikz}
\caption{Original technical reconstruction of the latest published extraction method \cite[Secs.~3--4]{lasheb2026hybrid}. Native text and styles anchor content; the rendered page and identified crops support visual organization. Crop validation establishes file existence, not correct pedagogical ownership. The no-native-text route has a distinct fidelity condition.}
\label{fig:hybridarchitecture}\end{figure}

\subsubsection{What the next stage needs from extraction}
The output is useful downstream because its fields have operational meanings. The instruction describes the action; the statement contains the items on which to act; an example demonstrates the expected transformation; hints and labels supply auxiliary information. Their separation permits classification and adaptation to consume different views of the same exercise. A crop identifier links a visual asset to the generated structure without embedding an untraceable description in place of the image.

Text and style have different preservation obligations. The source text is protected evidence: blanks, punctuation, accents and deliberately abnormal forms may be the subject of the exercise. Styles help recover grouping and pedagogical emphasis, but should not be treated as sufficient semantic labels. A color can encode a response target in one book and decoration in another. Consequently, well-formed JSON, valid crop paths and plausible typography are necessary checks, but cannot establish complete exercise correctness.

The working platform exposes a versioned extraction schema with English field names, including \texttt{instruction}, \texttt{labels}, \texttt{statement}, \texttt{hint}, \texttt{example} and \texttt{references} \cite{malinplatform}. Its visible prompt requests exact copying from a native text table and uses the page image for boundaries and structure. This corroborates the design principle of source-text anchoring. The displayed schema and prompt are operational observations, not evidence that every production run used the 2026 paper's configuration.

\subsection{Classification: converting exercise content into an adaptation decision}
\label{sec:classification}
\subsubsection{Prediction target and published evidence}
'''+classification+r'''
\subsubsection{The interface to adaptation}
Adaptation categories have a different purpose from subject labels. They describe how the activity can be presented and answered. A word-selection task, a constrained completion and an open written response may require different controls even when they concern the same grammatical concept. Classification therefore provides a routing decision between semantic extraction and generation; it does not itself produce an accessible resource or infer an individual learner's needs.

The platform's separate classification form makes this interface concrete \cite{malinplatform}. It accepts page/exercise identifiers, a combined \texttt{instruction\_hint\_example} field and a \texttt{statement} field, or a TSV containing these fields. It displays a vocabulary of adaptation categories and offers an option to run adaptations after classification. These observations support an explicit transition between stages. They do not identify the exact deployed checkpoint, ensemble configuration or mapping from the 2023/2025 label inventories to the current vocabulary. That mapping must be versioned before published classifier scores can be assigned to the deployed service.

For a reproducible run, extraction fields should be assembled under a documented rule rather than concatenated without separators or provenance. The original fields should remain recoverable after construction of the classification input. A human override must likewise be distinguishable from the model prediction. Confidence calibration and abstention on ambiguous or multiple-operation activities are appropriate research directions, but no validated production threshold is inferred from the available studies.

\subsection{Adaptation: from category to interactive learning resource}
\label{sec:adaptation}
\subsubsection{Constrained generation and rendering}
'''+adapt+r'''
The working adaptation form exposes allowed component types separately for instructions, examples, hints, statements and references \cite{malinplatform}. Visible statement controls include free text, multiple choice, selection, swapping, editable text and word splitting. The prompt explicitly requests adaptation without solving the exercise. The examples page pairs adapted JSON with rendered interactions; an inspected example uses editable swappable units for sentence construction. These observations connect the abstract representation to a concrete browser output, while leaving usability and pedagogical equivalence to be tested.

The exact component names also show why representation versions matter. The thesis uses names such as \texttt{multipleChoiceInput}, whereas the inspected interface exposes \texttt{multipleChoicesInput}. This difference is not resolved by silently rewriting one source. The implemented schema version and conversion rules must be stated for a reproducible experiment.

\subsubsection{Visual information and the limits of automatic adaptation}
'''+visual+r'''
Illustration-role prediction addresses a complementary decision within the overall accessibility problem. The inspected evidence does not establish that this classifier or the exploratory alt-text generator is automatically invoked by the working extraction--classification--adaptation chain. They should therefore inform a visual review policy without being drawn as verified production stages. An essential image must remain available in a suitable form; a decorative prediction should not automatically authorize deletion without assessing the cost of error.
''')

put('sections/workflow.tex',r'''
\subsection{The connected workflow and the final MALIN platform}
\label{sec:workflow}
\subsubsection{Stage transitions supported by the evidence}
Figure~\ref{fig:architecture} describes the operational chain: recover a structured exercise, assign an adaptation category, generate an adapted representation and render it for use and review. The thesis documents this integration, including correction opportunities at extraction, classification and adaptation \cite[Sec.~7.2; PDF pp.~165--167]{lincker2025thesis}. The latest extraction paper evaluates a detailed hybrid implementation inside the first stage \cite{lasheb2026hybrid}. The two accounts support the same functional decomposition without establishing identical software versions.

Read-only inspection of the working platform adds a more concrete boundary \cite{malinplatform}. Its extraction form accepts a PDF and exposes independent follow-up switches for classification and adaptation. The classification form accepts structured textual inputs and can request subsequent adaptation. The adaptation form exposes model selection, response-schema constraints and permitted interaction components. The examples page displays JSON and rendered interactive resources. These are directly observed interface connections. No new batch was run, so backend completion, automatic field mappings and final quality were not independently tested here.

\begin{figure}[htbp]\centering\input{figures/architecture.tikz}
\caption{Original overview of the MALIN chain documented in the thesis and corroborated by the platform's visible forms \cite{lincker2025thesis,malinplatform}. The hybrid extractor is detailed in Fig.~\ref{fig:hybridarchitecture}. Solid arrows denote documented functional transitions; they do not certify version equivalence or full-chain performance. Human review is available across stages. Illustration-role and alt-text methods are complementary research, with no verified automatic connection shown.}
\label{fig:architecture}\end{figure}

\subsubsection{From a response instruction to a usable control}
The adaptation must preserve the distinction between the operation being learned and the motor action used to express a response. Figure~\ref{fig:workedexample} illustrates this with an original schematic exercise. Identifying a verb can be answered by selecting a word rather than underlining it by hand. Extraction must preserve the sentence, classification must choose a compatible adaptation type, and generation must expose the intended selectable units. The figure is an authored explanation, not a recorded MALIN prediction or a scored experiment.

\begin{figure}[htbp]\centering\input{figures/worked_example.tikz}
\caption{Original illustrative transformation, using an authored French example. The English annotations explain each representation; the learning material remains French. The schematic shows the dependency between faithful extraction, adaptation routing and an interactive response. It is not a screenshot, an observed model output or evidence of accessibility compliance. Representation principles follow \cite{lincker2023model,lincker2025thesis,malinplatform}.}
\label{fig:workedexample}\end{figure}

The learner-facing output is therefore more than an HTML transcription. Instructions may be reformulated to describe the new action; source items and the target reasoning must remain controlled. Selectable units must not already mark the answer. Word boundaries, distractors and necessary examples must survive the transformation. Accessible operation also depends on focus order, keyboard behavior, target sizes, contrast and compatibility with assistive input. A visible browser rendering alone does not establish those properties.

\subsubsection{Representation boundaries and traceability}
Three published representations must remain distinguishable: the activity/page XML model, extraction JSON and adapted interactive JSON \cite{lincker2023model,lasheb2026hybrid,lincker2025thesis}. Their purposes are related, but a lossless universal schema conversion is not documented. Likewise, the classifier's assembled input is a particular textual view of the structured exercise, not the entire activity model. The working interface confirms several field names and stage options, while a frozen cross-version mapping remains necessary.

A minimal reproducibility record should link the source document/page, extracted fields and regions, image assets, classification vocabulary and decision, adaptation schema, model configuration and expert edits. These are proposed reporting requirements, not a newly implemented MALIN data model. Retaining source and adapted versions separately would make an authorized instruction change distinguishable from an extraction error. Stable exercise identifiers would permit the same item to be followed across stages and scored before and after correction.

Three checks have different scopes. Referenced image files must exist; recovered text and images must belong to the correct source exercise; and the adapted activity must preserve the intended learning demand. The first can be automated mechanically. The second requires content and spatial verification. The third requires pedagogical criteria and, ultimately, evidence from use. Collapsing them into a single schema-validity score would hide the central transformation risk.

\subsubsection{Failures and intervention points}
Errors propagate through the chain. A missing word-bank item can lead to incomplete choices even after correct classification. A neighboring image can produce a plausible but wrong adapted statement. A correct extraction can still be routed to an incompatible response type, and a correct category can still yield an answer-bearing instruction. Review should consequently preserve the initial outputs and record where corrections occurred. Reporting only final corrected exercises would conceal both automatic failure and expert effort.

The platform and thesis support the existence of human intervention, but not a measured reduction in production work. A standardized edit history, an abstention rule and rejection criteria remain proposed improvements unless confirmed in a versioned implementation. Reproduction additionally requires prompts, decoding settings, API model identifiers and dates, checkpoints, split manifests and scoring code. The repositories linked in the thesis corroborate development, while their existence and the current website do not alone establish a complete reproducible release.

\todo{Integration not yet verified: pin the deployed release, establish extraction-to-classification field assembly and category-to-prompt mappings, and document correspondence with the evaluated 2026 extractor.}
''')

# Remove adjacent DigiCPA study from the evidence table and all integration claims.
p=R/'sections/evaluation.tex';s=p.read_text(encoding='utf-8')
s=re.sub(r'\nDigiCPA feasibility.*?\\\\\\bottomrule',r'\n\\bottomrule',s,flags=re.S)
s=s.replace(" DigiCPA's near-ceiling detector result requires precise definitions of instances, page-level separation and evaluation settings before generalization claims.",'')
s=s.replace('in this review','in this account').replace('not a newly measured or validated metric','not a newly measured or validated metric')
s=s.replace('The inspected sources do not supply completed results, executable scoring outputs or confidence intervals for that experiment.','The inspected sources do not supply completed results, executable scoring outputs or confidence intervals for that experiment. The working website corroborates available processing stages and rendered examples, but its batch lists and configurable controls do not constitute benchmark results \\cite{malinplatform}.')
put('sections/evaluation.tex',s)

p=R/'sections/discussion.tex';s=p.read_text(encoding='utf-8')
s=s.replace("DigiCPA addresses some pictorial mathematics needs, but its feasibility sample does not establish general coverage of the full curriculum \\cite{lasheb2026digicpa}.","The core workflow described here has not been shown to cover those demands across the curriculum.")
s=s.replace('The thesis explicitly describes connected operations and correction opportunities.','The thesis explicitly describes connected operations and correction opportunities, and inspection of the working platform corroborates stage options and rendered outputs \\cite{malinplatform}.')
s=s.replace('The present manuscript contributes an audit trail and editable synthesis, not a reproduced MALIN implementation.','The present manuscript explains the transformation dependencies and preserves their evidence trail; it does not report an independent execution of the MALIN backend.')
s=s.replace('Scope of this review and contribution audit','Scope and scientific contribution')
s=s.replace('A methodological review can critically connect these findings and identify the requirements for reusable integration.','A method-centred account can explain how the extraction output serves classification and how the predicted category constrains generation, while identifying the requirements for reproducible integration.')
s=s.replace('The title and scope are therefore deliberately narrower than the initial end-to-end formulation.','The title describes the transformation pathway without claiming a newly validated end-to-end system.')
put('sections/discussion.tex',s)

put('sections/conclusion.tex',r'''
\section{Conclusion}
MALIN addresses textbook accessibility as a dependent sequence: preserve an exercise through multimodal extraction, identify an adaptation category and generate an interactive resource under expert supervision. The history of its extraction methods explains the latest hybrid design. Native text protects source content, visual localization supplies image assets, and vision--language reasoning organizes pedagogical fields. These outputs matter because downstream classification and generation depend on their fidelity.

The thesis documents a connected adaptation chain, and inspection of the working platform corroborates configurable transitions and rendered examples. Published extraction and classification experiments establish component capabilities under their own protocols. They do not establish a unified success rate, reduced correction effort or learning benefit. Illustration-role prediction and exploratory visual descriptions address complementary questions whose automatic integration remains unverified.

The next scientific requirement is to evaluate complete exercises on a frozen configuration, retaining automatic and corrected outputs. Source fidelity, adaptation correctness, accessible interaction and expert effort must be measured separately and linked by stable exercise identifiers. This would determine whether the implemented pathway preserves instructional purpose and usable access throughout transformation, while making its remaining failures visible.
''')

p=R/'main.tex';s=p.read_text(encoding='utf-8')
s=s.replace('MALIN: A Methodological Review of Multimodal Textbook Processing for Accessible Educational Resources','MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation')
s=s.replace('MALIN: methodological review','MALIN: extraction to adaptation')
s=s.replace('\\input{sections/literature}\n\\input{sections/evolution}','\\input{sections/evolution}\n\\input{sections/literature}')
put('main.tex',s)
print('Manuscript rewritten around extraction, classification, adaptation and the working platform.')
