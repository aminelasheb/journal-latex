# Abstract source synthesis — private working report,18November2026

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

### P09 — Approches d'Extraction et de Structuration des Manuels Scolaires

Year/venue: 2025; JCJC INFORSID 2025, Pau; doctoral communication.

Original abstract:

Les manuels scolaires sont essentiels pour l’apprentissage, et leur accessibilité est
cruciale pour inclure les élèves en situation de handicap. Notre projet à long terme vise à
automatiser l’adaptation de ces manuels. Cet article présente différentes approches d’extraction
et de structuration des contenus, en utilisant des techniques de vision par ordinateur et des
modèles de langage. Les résultats montrent une précision élevée, soulignant le potentiel de
ces technologies pour améliorer l’accessibilité des ressources pédagogiques et soutenir une
éducation inclusive.

Objective: Generalization and native/scanned document extraction.

Models, data and protocol: 22-textbook corpus; YOLOv10x, PDFAlto/OCR and structured JSON; JCJC at INFORSID.

Source-reported numerical/results evidence: Per-class detection scores and exercise/page-format precision reported.

Contribution: Doctoral comparison of candidate extraction/structuring approaches; overlaps later visual-extraction evidence.

Pipeline relation: Early extraction route; do not count as a separate dataset.

Limits: Abbreviated experimental description; overlaps INFORSID/ICALT work; no independent replication.

Original full-text locators: pp.2-5. Source file: Lasheb_Approches_d_extraction_et_de_structuration_des_manuels_scolaires_JCJC_INFORSID2025_Pau.pdf.

### P10 — De l'image à la représentation structurée: analyse et modélisation des manuels scolaires

Year/venue: 2025; INFORSID 2025, Pau; supplied 14-page author text plus cover; final pagination unconfirmed.

Original abstract:

Le projet ANR MALIN vise à améliorer l’accessibilité des manuels scolaires numériques
pour les élèves en situation de handicap en automatisant l’ensemble du processus d’adaptation.
Une étape cruciale de ce processus est l’extraction et la structuration du contenu (leçons, illus-
trations, exercices, etc.). Cet article présente une solution basée sur des techniques de vision par
ordinateur et d’apprentissage profond et compare l’efficacité de différents modèles.

Objective: Functional element detection beyond generic page blocks.

Models, data and protocol: 22 textbooks, half scanned/native; iterative LabelMe annotation; YOLOv10x vs LayoutParser/Detectron2; JSON.

Source-reported numerical/results evidence: YOLO AP50 .781 and AP50:95 .556; examples .538, lessons .418.

Contribution: Visual localization/annotation study for textbook components; no demonstrated learner adaptation benefit.

Pipeline relation: Published visual extraction/structuring component; annotation interface documented.

Limits: Annotation inconsistency; mainly French-language textbooks; dataset not public; task/model toolkit distinction.

Original full-text locators: pp.5-13; Table 1 p.12. Source file: Lasheb_De_l_image_a_la_representation_structuree_analyse_et_modelisation_des_manuels_scolaires_INFORSID2025_Pau.pdf.

### P12 — Extracting and Structuring Textbooks for Inclusive Education: A Computer Vision Approach

Year/venue: 2025; ICALT 2025, 199–203.

Original abstract:

—Textbooks are essential learning tools for children
in schools, and ensuring their accessibility is crucial for the
inclusion of students with disabilities. However, manually adapt-
ing textbooks is a time-consuming process that fails to meet
the growing needs. Our long term project aims to automate
textbook adaptation, with this paper focusing on extraction and
structuring—the first crucial step in the adaptation pipeline.
By leveraging deep learning and computer vision, we efficiently
extract and structure multimodal content, ensuring a well-
organized representation of textbook elements. This approach
enhances automation efficiency, supports equitable education,
and facilitates the development of intelligent tools for inclusive
learning. Our system achieved 98% accuracy in detecting layout
formats and 93% accuracy in identifying exercise boxes, and the
detection of their elements was directly influenced by the amount
of training data available for each element type.

Objective: Localize exercises and elements in native/scanned textbooks.

Models, data and protocol: 22 textbooks about 4,500 pages; YOLOv10x; exercise training/test 157/39 pages, column 110/27; PDFAlto or RapidOCR.

Source-reported numerical/results evidence: Reports .93 exercise and .98 layout accuracy; weak rare classes.

Contribution: Computer-vision extraction/structuring stages; do not transfer its inconsistent F1 figures to the hybrid experiment.

Pipeline relation: Implemented extraction-to-JSON route; classification/adaptation outside this paper's evaluation.

Limits: Table II F1 inconsistent with displayed precision/recall if same aggregation; text/OCR quality and copyright restrictions.

Original full-text locators: pp.3-6; Tables I-IV p.5. Source file: Lasheb_Extracting_and_Structuring_Textbooks_for_Inclusive_Education_A_Computer_Vision_Approach_ICALT2025_Changhua.pdf.

### P13 — Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content

Year/venue: 2026; DB&IS 2026; CCIS 3085, 234–248, Springer.

Original abstract:

Inclusive education aims to ensure that every learner, re-
gardless of ability, can access knowledge on equal terms. Yet for many
children with developmental coordination disorder (DCD), a condition
affecting the planning of fine motor tasks, the classroom remains a daily
challenge. These students struggle to work with traditional printed text-
books. Completing exercises requires additional effort due to handwriting
difficulties, while oculomotor disorders further hinder access because of
visually dense layouts. To support them, educational materials must be
adapted into interactive digital formats. However, manual adaptation of
a single textbook can take three months, making large-scale inclusion
logistically difficult. We present a hybrid vision-language pipeline that
automates the extraction and structuring of multimodal exercise con-
tent from primary school textbooks. Our system integrates YOLOv11x
for detecting exercise-related illustrations (96.9% mAP@0.5, F1 = 0.93)
with a vision-language model (e.g., Gemini or local open-weight alter-
natives) for interpreting and organizing textual and visual information.
The pipeline relies on a multimodal prompting process where annotated
page images are paired with native PDF text enriched with styling cues.
This design aligns text and visuals while avoiding OCR distortions. The
extracted content is organized into JSON files, providing a unified repre-
sentation where each exercise is categorized by its pedagogical type (e.g.,
identification, classification) to map directly to accessible interface tem-
plates. Experiments on textbooks with complex layouts show the system
achieves near-perfect structural accuracy (JSON Structure = 0.998) and
reproduces educational content with high character-level fidelity (Con-
tent Text F1 = 0.897). This work illustrates a method to reduce the cost
of digital adaptation, helping to provide accessible materials for children
with learning differences.

Objective: Preserve native text and link actual image crops while assigning pedagogical roles.

Models, data and protocol: YOLOv11x plus PDFMiner text/style map plus VLM plus crop-ID checks/regex-diff reconstruction; 100 pages, 791 exercises, 5 publishers.

Source-reported numerical/results evidence: Gemini 2.5 Flash: ID recall .980, JSON .998, content F1 .897, image recall .978, global .931.

Contribution: Hybrid native text/style, illustration detection/crops and model-dependent VLM structuring; extraction only.

Pipeline relation: Demonstrated integration within extraction/structuring, not independent end-to-end accessibility validation.

Limits: No ablation isolating each module; heuristic score; release promise not release proof; source French; downstream production evaluation future.

Original full-text locators: pp.8-14; Table 1 p.12; software promise p.12. Source file: Lasheb_Hybrid_Vision_Language_Extraction_for_Inclusive_and_Accessible_Educational_Content_DBIS2026_Tartu.pdf.

### P14 — Accessibilité visuelle et éducation inclusive: Étude préliminaire sur la génération de textes alternatifs

Year/venue: 2025; IA-ÉDU@CORIA-TALN 2025, 1–9.

Original abstract:

Tout contenu numérique devrait garantir l’accessibilité visuelle en incluant des textes alternatifs aux
images. En l’absence de système et de métrique d’évaluation adaptés, nous présentons nos recherches
préliminaires sur la génération et l’évaluation de textes alternatifs, d’abord dans un contexte générique.
Dans une démarche d’inclusion scolaire, nous mettons en lumière les limites des systèmes existants
et les contraintes à prendre en compte pour envisager un système applicable aux manuels scolaires.

Objective: Captions and generic VLM descriptions do not ensure educational accessibility.

Models, data and protocol: Concadia/AD2AT; proposed LLaVA LoRA preference tuning; proposed six-dimension AltScore; BookAccess examples.

Source-reported numerical/results evidence: Identifies contextual, factual and answer-leakage constraints; no validated final AltScore.

Contribution: Constraints and preliminary generation/evaluation of alternative text; contextual role and answer-leakage limitations.

Pipeline relation: Proposed visual-accessibility branch; not a verified connector in the DCD production chain.

Limits: No educational adapted benchmark; metric/user alignment planned; some corpus counts need disambiguation.

Original full-text locators: pp.1-6. Source file: Lincker_Accessibilite_visuelle_et_education_inclusive_etude_preliminaire_sur_la_generation_de_textes_alternatifs_IAEDU2025_Marseille.pdf.

### P15 — Classification automatique de données déséquilibrées et bruitées: application aux exercices de manuels scolaires

Year/venue: 2023; TALN 2023, volume 4, 121–130.

Original abstract:

Pour faciliter l’inclusion scolaire, il est indispensable de pouvoir adapter de manière automatique
les manuels scolaires afin de les rendre accessibles aux enfants dyspraxiques. Dans ce contexte,
nous proposons une tâche de classification des exercices selon leur type d’adaptation à la dyspraxie.
Nous introduisons un corpus d’exercices extraits de manuels de français de niveau élémentaire,
qui soulève certains défis de par sa petite taille et son contenu déséquilibré et bruité. Afin de tirer
profit des modalités textuelles, structurelles et visuelles présentes dans nos données, nous combinons
des modèles état de l’art par des stratégies de fusion précoce et tardive. Notre approche atteint
une exactitude globale de 0.802. Toutefois, les expériences témoignent de la difficulté de la tâche,
particulièrement pour les classes minoritaires, pour lesquelles l’exactitude tombe à 0.583.

Objective: Noisy/imbalanced adaptation-type classification.

Models, data and protocol: 2,566 exercises/32 labels; CamemBERT, LayoutLMv2, LiLT and fusion; stratified 70/10/20 split.

Source-reported numerical/results evidence: Accuracy .802; minority-class subset accuracy .583.

Contribution: French report of the noisy/imbalanced adaptation-classification task and fusion study; same evidence family as P19.

Pipeline relation: Classification evidence; count P15/P19 as one study family.

Limits: Rare classes, domain shifts and restricted corpus; overlaps P19.

Original full-text locators: pp.3-7, Table 1 p.6. Source file: Lincker_Classification_automatique_de_donnees_desequilibrees_et_bruitees_application_aux_exercices_de_manuels_scolaires_TALN2023_Paris.pdf.

### P16 — Layout- and Activity-based Textbook Modeling for Automatic PDF Textbook Extraction

Year/venue: 2023; iTextbooks 2023; CEUR Workshop Proceedings 3444, 37–53.

Original abstract:

Ensuring accessible textbooks for children with disabilities is essential for inclusive education. However,
providing native accessibility for educational content remains a challenge. In the mean time, existing
educational materials need to be adapted, for example by providing interactive versions to overcome
difficulties caused by disabilities. In this context, our project aims to automatically adapt PDF textbooks
to make them accessible to children with disabilities. The first step towards this adaptation involves
extracting and structuring the content of textbooks. In this paper, we introduce textbook models, propose
an automated extraction pipeline, and conduct preliminary experiments. Our textbook models are based
on the various activities involved and provide layout and semantic information. They enable normalized
and structured representations of educational content at both document and page levels, facilitating the
automatic extraction process and the conversion to popular formats such as TEI and DocBook. In order
to automatically extract PDF textbooks structure, our experiments, using a state-of-the-art multimodal
transformer for a token classification task, demonstrate promising results. However, these experiments
also highlight the difficulty of the task, especially cross-textbook collection generalization. Finally, we
discuss the extraction pipeline and the directions of future work.

Objective: Represent activity structure and physical layout jointly.

Models, data and protocol: Document/page XML DTD, TEI/DocBook mappings; pdfalto/MuPDF; LiLT plus CamemBERT; 167 pages plus two 30-page external tests.

Source-reported numerical/results evidence: Macro-F1 .9867 known book, .9873 unseen same collection, .6168 unseen collection.

Contribution: Activity/layout textbook modeling, XML representation and preliminary token classification; collection generalization matters.

Pipeline relation: Published semantic model and native-PDF extraction; compatibility mappings are not a cross-version software API.

Limits: Coarse labels; only French-language study; whole pipeline future; no fine-role completeness guarantee.

Original full-text locators: pp.6-13, Tables 1-3; appendix pp.17-18. Source file: Lincker_Layout_and_Activity_based_Textbook_Modeling_for_Automatic_PDF_Textbook_Extraction_iTextbooks2023_Tokyo.pdf.

### P17 — MALIN: MAnuels scoLaires INclusifs

Year/venue: 2023; Handiversité 2023, Gif-sur-Yvette; poster.

Original abstract:

No separately labelled textual abstract recovered. Poster/project panel is not relabelled as a scientific abstract.

Objective: Inclusive textbook processing programme.

Models, data and protocol: Handiversité poster: expert participation, XML, classification, adaptation, HTML/EPUB and proposed SCD evaluation.

Source-reported numerical/results evidence: Project architecture and goals, not a new quantitative evaluation.

Contribution: Interdisciplinary project poster/requirements; not an independent quantitative study.

Pipeline relation: Chronological design intent; implementation status cannot be inferred from arrows.

Limits: Poster has image-only substantive page; OCR and visual review required.

Original full-text locators: p.2 rendered and OCR. Source file: Lincker_MALIN_Manuels_scolaires_inclusifs_Handiversite2023_Gif_sur_Yvette.pdf.

### P18 — MALIN: MAnuels scoLaires INclusifs

Year/venue: 2025; IA-ÉDU@CORIA-TALN 2025, 79–82.

Original abstract:

L’accès aux manuels scolaires constitue un enjeu majeur pour l’éducation inclusive. Le projet MALIN
vise à automatiser l’adaptation des manuels scolaires, convertissant un manuel numérique au format
PDF en une version structurée, puis en une version accessible. Le projet cible en priorité la dyspraxie,
tout en posant les bases d’adaptations pour d’autres handicaps. Les adaptations proposées, conçues
avec des experts de l’accessibilité, sont évaluées auprès d’enfants en situation de handicap.

Objective: Coordinate adaptation research and platform.

Models, data and protocol: IA-ÉDU project overview; two exercise axes, image roles, generation and human verification.

Source-reported numerical/results evidence: Documents coherent research plan and platform under co-design.

Contribution: Project-level extraction→classification→adaptation and co-design account; no unified performance denominator.

Pipeline relation: Corroborates intended branch relationships, not version-pinned deployment.

Limits: Short overview; no unified benchmark; future platform phrasing.

Original full-text locators: pp.1-4. Source file: Lincker_MALIN_Manuels_scolaires_inclusifs_IAEDU2025_Marseille.pdf.

### P19 — Noisy and Unbalanced Multimodal Document Classification: Textbook Exercises as a Use Case

Year/venue: 2023; CBMI 2023, 71–78, ACM.

Original abstract:

In order to foster inclusive education, automatic systems that can
adapt textbooks to make them accessible to children with Develop-
mental Coordination Disorder (DCD) are necessary. In this context,
we propose a task to classify exercises according to their DCD adap-
tation type. We introduce a challenging exercise dataset extracted
from French textbooks, with two major difficulties: limited and
unbalanced, noisy data. To set a baseline on the dataset, we use
state-of-the-art models combined through early and late fusion
techniques to take advantage of text and vision/layout modalities.
Our approach achieves an overall accuracy of 0.802. However, the
experiments show the difficulty of the task, especially for minority
classes, where the accuracy drops to 0.583.

Objective: Adaptation-type classification under scarce noisy labels.

Models, data and protocol: 2,566 exercises/32 classes from 3 books; CamemBERT/LayoutLMv2/LiLT; majority vote; 70/10/20 split.

Source-reported numerical/results evidence: Accuracy .802; macro-F1 .714; minority subset .583; LiLT unseen-collection accuracy .775.

Contribution: Primary international experiment on32 adaptation classes with CamemBERT/LayoutLMv2/LiLT fusion.

Pipeline relation: Published adaptation classifier, with clear role in pipeline; not a complete generation evaluation.

Limits: Minority supports tiny; only 3 textbooks; no public raw corpus; upstream errors not evaluated jointly.

Original full-text locators: pp.3-6; Tables 1-4 p.5. Source file: Lincker_Noisy_and_Unbalanced_Multimodal_Document_Classification_Textbook_Exercises_as_a_Use_Case_CBMI2023_Orleans.pdf.

### P20 — Structuration, classification et génération automatiques pour l'accessibilité des manuels scolaires

Year/venue: 2025 defence; HAL deposit 2026; CNAM doctoral thesis, 2025; NNT 2025CNAM0066; HAL deposit 2026.

Original abstract:

Cette thèse s’inscrit dans le cadre du projet ANR MALIN et porte sur l’accessibilité des manuels
scolaires en usage dans les établissements scolaires français, pour les élèves dyspraxiques ou déficients
visuels. Elle explore le potentiel des modèles de langue et vision-langage pré-entraînés, pour automa-
tiser la structuration et l’adaptation des manuels scolaires.
Nous proposons une modélisation formelle du manuel scolaire, centrée sur les activités pédago-
giques, qui articule structure conceptuelle et mise en page. Cette modélisation, traduite en une DTD
XML compatible avec des standards existants, sert de base à la constitution d’un corpus structuré de
manuels d’étude de la langue. Nous explorons ensuite la structuration automatique des exercices avec
des modèles de vision par ordinateur, des modèles pré-entraînés multimodaux et des grands modèles
vision-langage.
Le second axe concerne la classification des exercices selon le type d’adaptation nécessaire. Dans
un contexte de données multimodales, limitées et fortement déséquilibrées, nous comparons différentes
approches fondées sur des modèles de langue pré-entraînés exploitant le texte et la mise en page. Nous
introduisons ensuite un second objectif de classification lié à la nature de l’opération pédagogique
demandée dans la consigne, et proposons un nouveau scénario d’apprentissage incrémental par tâche.
Le dernier axe de recherche porte sur l’accessibilité visuelle à travers la génération automatique
de textes alternatifs. Constatant la rareté de données adaptées, nous élargissons l’étude à un cadre
anglophone plus général, et introduisons le corpus AD2AT. La mise en évidence des critères d’accessi-
bilité, ainsi que des expériences préliminaires, ouvrent la voie à de nouvelles approches d’affinage par
instructions et à une métrique d’évaluation sans référence.

Objective: From textbook representation to adaptation and visual accessibility.

Models, data and protocol: 222-page thesis; XML, extraction comparisons, 33-class corpus, 16-operation task, AD2AT and platform.

Source-reported numerical/results evidence: Reports implemented extraction-classification-generation-HTML tool; 918-exercise end-to-end evaluation planned; separate component experiments.

Contribution: Thesis synthesis of semantic structuring, adaptation/operation classification, incremental learning, alternative-text work and implemented platform; no completed global evaluation.

Pipeline relation: Strongest documentary evidence of implemented DCD chain; visual research branch not thereby proven connected; DigiCPA outside MALIN.

Limits: No completed global results in source; 2,578/2,579 inconsistency; seeds limited; prototype AltScore; domain-specific visual adaptation unresolved.

Original full-text locators: PDF pp.53-75,82-95,106-118,122-158,161-170,192-219; printed numbers are one less. Source file: Lincker_Structuration_classification_et_generation_automatiques_pour_accessibilite_des_manuels_scolaires_TheseCNAM_Paris.pdf.

### P21 — Modeling transcription process of educational documents for visually impaired students

Year/venue: 2025; AAATE 2025, Nicosia; HAL manuscript, final proceedings metadata unconfirmed.

Original abstract:

Since February 11, 2005, a French law has guaranteed the
right for all children with a disability to attend mainstream classes. As
a result, teaching materials must be adapted to ensure they are accessi-
ble and usable by these students. Through shadowing observations and
interviews with experts in the transcription of materials for visually im-
paired students, we have modeled the transcription process. This model
aims to provide a comprehensive description of the different practices
used by these experts. It enabled us to: 1) understand the challenges and
2) identify the main obstacles.

Objective: Understand real transcription practices and bottlenecks.

Models, data and protocol: Shadowing 4 experts in 2 organizations; 9 semi-structured interviews; sequential/iterative process model.

Source-reported numerical/results evidence: Retrieval, review, personalization, Braille/graphics, validation and feedback described.

Contribution: Qualitative model of expert transcription/review work; not automated-system efficacy.

Pipeline relation: Human process requirements; no automatic Braille generation demonstrated.

Limits: Qualitative scope; practice variability; title process on cover vs task in body; no automated-system trial.

Original full-text locators: pp.2-9, methods pp.3-4. Source file: Pacini_Modeling_transcription_process_of_educational_documents_for_visually_impaired_students_AAATE2025_Nicosia.pdf.

### P22 — Textbook's accessibility for children with dyspraxia and visual disability

Year/venue: 2023; AAATE 2023, Paris; extended abstract, final pagination unconfirmed.

Original abstract:

This paper introduces the beginning of our work to design accessible textbook’s for children with disabilities, first
with the understanding of transcription processes then with tests with end-users.

Objective: Design and assess accessible layouts for heterogeneous users.

Models, data and protocol: Expert-centred shadowing plan and alternating-treatment single-case design proposal.

Source-reported numerical/results evidence: Study rationale and proposed outcomes/preferences.

Contribution: Accessibility/end-user study design, rather than a completed learning-effect result.

Pipeline relation: Evaluation design background; do not turn planned SCD into completed trial.

Limits: Plans rather than completed learner efficacy results; CC BY-NC-ND on abstract.

Original full-text locators: pp.2-3. Source file: Pacini_Textbooks_accessibility_for_children_with_dyspraxia_and_visual_disability_AAATE2023_Paris.pdf.

### P23 — Projet MALIN: MAnuels scoLaires INclusifs

Year/venue: 2023; TALN 2023, project descriptions, 30–31.

Original abstract:

L’école joue un rôle essentiel dans la vie des enfants. La restriction de la participation à l’école en
raison d’un handicap réduit la qualité de vie. Une difficulté est l’inaccessibilité des manuels scolaires
systématiquement utilisés en France pour accompagner les apprentissages. Notre projet vise à les
rendre accessibles aux élèves en situation de handicap en innovant pour automatiser leur adaptation.
Il s’appuie sur le croisement d’expertises médicale, pédagogique et de psychologie cognitive d’une
part, d’expertises en interactions/interfaces homme-machine, accessibilité numérique, traitement de la
langue et en conception de systèmes intelligents, d’autre part. Il s’agira de concevoir une plate-forme
qui, en partant d’un manuel au format PDF (ou EPUB), mettra en oeuvre, via des modèles structurels
et sémantiques du manuel, les adaptations et interfaces qui sont aujourd’hui principalement faites
manuellement par les organismes de transposition. Ce travail est financé par l’ANR (financement
ANR-21-CE38-0014).

Objective: Automate expert textbook transposition.

Models, data and protocol: Interdisciplinary plan for structural/semantic models and adaptation platform; TALN project paper.

Source-reported numerical/results evidence: Project scope, partners and ANR identifier documented.

Contribution: Initial funded project scope and structural/semantic transposition plan; not implementation performance.

Pipeline relation: Establishes original aim; not proof of implementation.

Limits: Two-page announcement, no experiments.

Original full-text locators: pp.1-2. Source file: Pons_Projet_MALIN_Manuels_scolaires_inclusifs_TALN2023_Paris.pdf.

### P26 — Towards Inclusive Education: Multimodal Classification of Textbook Images for Accessibility

Year/venue: 2025 conference; HAL deposit 2024; MMM 2025, LNCS 15508, 212–225, Springer.

Original abstract:

To foster inclusive education, accessible educational mate-
rials must be tailored to meet the diverse needs of students, especially
students with disabilities. Images in educational materials play an impor-
tant role in understanding textbook exercises but can also distract such
students and make them more challenging. Therefore, we need an adap-
tive system that identifies non-essential images to reduce cognitive load
and distractions for students with disabilities. Accordingly, this work pro-
poses a computational framework to categorize textbook exercise images,
facilitating their inclusion in accessible textbooks and enhancing learn-
ing for visually impaired and neurodevelopmental disorders students. Us-
ing three French textbook exercise datasets of 652 (text, image) pairs,
we compared monomodal (text-only) and multimodal (text and image)
classification approaches. We found that text-based models, particularly
CamemBERT, excel in classifying images, achieving an accuracy rate
of 85.25% on French text data. We also use Local Interpretable Model-
agnostic Explanation for model interpretability and conduct qualitative
analyses to deepen insights into model performance. This work is only a
very first step towards an automatic translation of inclusive textbooks.
Moreover, this paper revealed that this first step is already very chal-
lenging. We hope to draw more researchers’ attention to this problem.

Objective: Determine pedagogical necessity of images.

Models, data and protocol: 652 pairs from 3 French books; 408 train/validation and 244 test; CamemBERT, image CNNs, CLIP, fusion; 150 synthetic decorative pairs.

Source-reported numerical/results evidence: Best text-only accuracy .8525 (table .853), F1 .849; multimodal fusion not superior.

Contribution: Illustration-role classification, different target from adaptation categories; text-only best in this experiment.

Pipeline relation: Published image-role classifier; semantic suitability for adaptation, not automatic approved deletion.

Limits: Small/private corpus; majority baseline .727 conflicts with displayed test counts 131/244; no human outcome study.

Original full-text locators: pp.5-13; Tables 2,4 PDF pp.7,11. Source file: Yadav_Towards_Inclusive_Education_Multimodal_Classification_of_Textbook_Images_for_Accessibility_MMM2025_Nara.pdf.

### P27 — Vers une pédagogie inclusive: une classification multimodale des illustrations de manuels scolaires pour des environnements d'apprentissage adaptés

Year/venue: 2024; TALN 2024, volume 1, 708–719.

Original abstract:

Afin de favoriser une éducation inclusive, des systèmes automatiques capables d’adapter les manuels
scolaires pour les rendre accessibles aux enfants en situation de handicap sont nécessaires. Dans
ce contexte, nous proposons de classifier les images associées aux exercices selon trois classes
(Essentielle, Informative et Inutile) afin de décider de leur intégration ou non dans la version accessible
du manuel pour les enfants malvoyants. Sur un ensemble de données composé de 652 paires (texte,
image), nous utilisons des approches monomodales et multimodales à l’état de l’art et montrons
que les approches fondées sur le texte obtiennent les meilleurs résultats. Le modèle CamemBERT
atteint ainsi une exactitude de 85,25 % lorsqu’il est combiné avec des stratégies de gestion de données
déséquilibrées. Pour mieux comprendre la relation entre le texte et l’image dans les exercices des
manuels, nous effectuons également une analyse qualitative des résultats obtenus avec et sans la
modalité image et utilisons la méthode LIME pour expliquer la décision de nos modèles.

Objective: Image-role classification.

Models, data and protocol: Same 652-pair study family and expert three-way roles; CLIP and monomodal baselines.

Source-reported numerical/results evidence: 85.25 percent best accuracy; qualitative LIME analysis.

Contribution: French illustration-role paper in same652-pair family as P26.

Pipeline relation: Earlier evidence of image branch; cite international publication preferentially.

Limits: Same-data versions are not replication; French label Inutile differs from Decorative wording.

Original full-text locators: pp.1-10; Table 4 p.8. Source file: Yadav_Vers_une_pedagogie_inclusive_classification_multimodale_des_illustrations_de_manuels_scolaires_TALN2024_Toulouse.pdf.

### P28 — Vers une pédagogie inclusive: une classification multimodale des illustrations de manuels scolaires pour des environnements d'apprentissage adaptés

Year/venue: 2024; TALN 2024, Toulouse; poster.

Original abstract:

No separately labelled textual abstract recovered. Poster/project panel is not relabelled as a scientific abstract.

Objective: Communicate image-role study.

Models, data and protocol: One-page poster; same three roles, split and class-imbalance strategies.

Source-reported numerical/results evidence: Visual overview of study; no additional independent validation.

Contribution: Poster of the illustration-role study; not a new experiment.

Pipeline relation: Chronological dissemination only.

Limits: Dense poster text; not a separate experiment.

Original full-text locators: p.1. Source file: Yadav_Vers_une_pedagogie_inclusive_classification_multimodale_des_illustrations_TALN2024_Toulouse_Poster.pdf.

### P20 — English abstract, physical PDF p10

Abstract
This dissertation, conducted as part of the ANR MALIN project, focuses on the accessibility
of French primary school textbooks for pupils with developmental coordination disorder or visual
impairments. It explores the potential of pretrained language models and vision-language models to
automate the structuring and adaptation of textbooks.
We propose a formal model of the textbook centered on pedagogical activities, expressed as an
XML DTD compatible with existing standards, linking conceptual structure with page layout. Based
on this model, we build a structured dataset of language-learning textbooks. We then study the
automatic structuring of exercises using computer vision models, multimodal pretrained models, and
large vision-language models.
Thesecondlineofresearchaddressestheclassificationoftextbookexercisesaccordingtothetypeof
adaptation required. In a multimodal setting characterized by limited and highly imbalanced data, we
compare different approaches based on pretrained language models that leverage both text and layout
information. We then introduce a second classification objective targeting the type of pedagogical
operation required by the instruction, and we propose a new task-incremental learning scenario.
The final part of the research addresses visual accessibility through the automatic generation of
alternative texts. Due to the limited availability of data, we extend the study to a broader English-
language context and introduce the AD2AT dataset. By identifying key accessibility criteria and
conducting preliminary experiments, we pave the way for instruction-tuning approaches and the de-
velopment of a reference-free evaluation metric.

This is a second-language abstract of the same thesis, not another scientific result.

## Archived MethodsX manuscript abstract comparison

These are derived drafting histories, not additional publications. Byte-level copies were deduplicated first; normalization here only joins PDF line-wrap hyphens/whitespace for comparison. Some PDF/LaTeX presentations still differ typographically and are retained separately. Earlier variants emphasize pipeline claims; later variants overemphasize executable assertions and schema errors. The preceding173-word draft restores AI results but omits Patty by name, explaining its inadequate destination visibility. These historical texts are compared rather than adopted as primary evidence.

### Historical abstract group1

Locations: journal-latex\MALIN_Journal.pdf

Artificial intelligence offers complementary methods for transforming complex textbook PDFs into
interactive educational resources. This methodological Review synthesizes MALIN’s research on
multimodal document understanding, examining a workflow from native PDF text, YOLO-based
illustration detection and vision-language model extraction to structured exercises, multimodal
adaptation-category classification, and large-language-model generation of interactive JSON
rendered as HTML for human review. It distinguishes the conceptual workflow from documented
implementations and examines preservation of instructional content across stages. In a published
extraction study on 100 pages containing 791 exercises, the Gemini 2.5 Flash configuration
reported content F1 of 0.897, a JSON-structure score of 0.998 and image recall of 0.978. A
separate published classification study using 2,566 exercises reported accuracy of 0.802 and
macro-F1 of 0.714 through multimodal model fusion. These component results do not constitute
a unified end-to-end experiment. Additional structural analysis of 278 exported adaptation
JSON bodies found 225 strict-schema passes and 278 isolated historical-model acceptances. The
synthesis identifies unverified interfaces and separates structural compatibility from pedagogical
fidelity. End-to-end accessibility and pedagogical effectiveness have not been experimentally
validated.

### Historical abstract group2

Locations: journal-latex\abstract_revision_2026-11-18\baseline\MALIN_Journal.pdf; journal-latex\build\compile-history\776ae00a-8d90-4597-be81-98e5fd6fa215\build\main.pdf; journal-latex\build\compile-history\964bb5d5-9796-4b12-ae2e-ddc8e79edc61\build\main.pdf; journal-latex\build\compile-history\9f65bc6d-addb-442a-894e-e2d191f7b7c4\build\main.pdf

Transforming textbook exercises into accessible interactions requires more than accurate parsing:
source characters, instructional roles and the learner’s task must survive successive representations.
This targeted methodological Review compares MALIN’s extraction, classification and adaptation
methods with document parsers, educational interchange, provenance and accessibility standards.
It develops eight preservation responsibilities with explicit comparators, normalization policies
and pass/fail/undetermined decisions. Established interchange and provenance mechanisms
are distinguished from the application-specific synthesis. Bounded executable evidence uses
one original French exercise and controlled mutations, without PDF recognition, adaptation
generation or browser execution. Forty interface assertions and six targeted character/type
checks pass; these are overlapping checks, not independent exercises. Explicit field mapping
and separately retained metadata preserve selected fields while exposing word-bank serialization
collisions and differing classifier inputs. Independent structural analysis of 278 exported JSON
bodies finds 225 strict-schema passes and 278 isolated-model acceptances. All 53 strict failures are
accounted for by three disjoint display-property groups and one generator-key naming mismatch.
These are compatibility observations against a historical comparator, with unmeasured rendering
impact. The procedure is illustrated on the synthetic case; its cross-project usability, pedagogical
validity and production integration remain untested.

### Historical abstract group3

Locations: journal-latex\abstract_revision_2026-11-18\baseline\sections\frontmatter.tex

Transforming textbook exercises into accessible interactions requires more than accurate parsing: source characters, instructional roles and the learner's task must survive successive representations. This targeted methodological Review compares MALIN's extraction, classification and adaptation methods with document parsers, educational interchange, provenance and accessibility standards. It develops eight preservation responsibilities with explicit comparators, normalization policies and pass/fail/undetermined decisions. Established interchange and provenance mechanisms are distinguished from the application-specific synthesis. Bounded executable evidence uses one original French exercise and controlled mutations, without PDF recognition, adaptation generation or browser execution. Forty interface assertions and six targeted character/type checks pass; these are overlapping checks, not independent exercises. Explicit field mapping and separately retained metadata preserve selected fields while exposing word-bank serialization collisions and differing classifier inputs. Independent structural analysis of 278 exported JSON bodies finds 225 strict-schema passes and 278 isolated-model acceptances. All 53 strict failures are accounted for by three disjoint display-property groups and one generator-key naming mismatch. These are compatibility observations against a historical comparator, with unmeasured rendering impact. The procedure is illustrated on the synthetic case; its cross-project usability, pedagogical validity and production integration remain untested.

### Historical abstract group4

Locations: journal-latex\build\before_patty_2026-11-09\MALIN_Journal.pdf; journal-latex\build\before_published_images_2026-10-21\MALIN_Journal.pdf

Transforming a textbook into an accessible exercise requires preserving its instructional content
while changing how a learner responds. MALIN addresses this problem through a sequence of
multimodal extraction, adaptation-type classification and supervised generation of interactive
resources. This manuscript explains the workflow through the scientific problems that motivated
its successive methods. Early activity models identified the semantic structure that extraction
must recover; collection-dependent parsing and visual detection then motivated a hybrid route
combining native PDF text and styles, detected illustrations and vision–language structuring. In
the latest published extraction comparison, this route achieved a content-text F1 of 0.897 with
Gemini 2.5 Flash on 791 exercises. Downstream classification selects an adaptation category,
which conditions generation of a structured interactive representation and its HTML rendering.
The thesis documents this connected chain, and inspection of the working MALIN platform
corroborates configurable stage transitions and rendered examples. Illustration-role classification
informs a complementary visual-accessibility question, without a verified automatic connection
to the complete chain. Published component scores do not measure final pedagogical fidelity,
accessible usability or expert correction savings. We specify these evidence boundaries and an
exercise-level evaluation strategy for determining whether the workflow preserves instructional
purpose throughout transformation.

### Historical abstract group5

Locations: journal-latex\build\before_patty_2026-11-09\sections\frontmatter.tex; journal-latex\build\before_published_images_2026-10-21\sections\frontmatter.tex

Transforming a textbook into an accessible exercise requires preserving its instructional content while changing how a learner responds. MALIN addresses this problem through a sequence of multimodal extraction, adaptation-type classification and supervised generation of interactive resources. This manuscript explains the workflow through the scientific problems that motivated its successive methods. Early activity models identified the semantic structure that extraction must recover; collection-dependent parsing and visual detection then motivated a hybrid route combining native PDF text and styles, detected illustrations and vision--language structuring. In the latest published extraction comparison, this route achieved a content-text F1 of 0.897 with Gemini 2.5 Flash on 791 exercises. Downstream classification selects an adaptation category, which conditions generation of a structured interactive representation and its HTML rendering. The thesis documents this connected chain, and inspection of the working MALIN platform corroborates configurable stage transitions and rendered examples. Illustration-role classification informs a complementary visual-accessibility question, without a verified automatic connection to the complete chain. Published component scores do not measure final pedagogical fidelity, accessible usability or expert correction savings. We specify these evidence boundaries and an exercise-level evaluation strategy for determining whether the workflow preserves instructional purpose throughout transformation.

### Historical abstract group6

Locations: journal-latex\build\citation_integrity\baseline-20261115-233401\MALIN_Journal.pdf; journal-latex\build\compile-history\3dcbc7e8-52b5-4d85-9bfb-338fce3e0530\build\main.pdf; journal-latex\build\compile-history\7ca936a4-f75c-4877-b074-f6edb34c2f63\build\main.pdf; journal-latex\build\compile-history\8438aaa7-172e-47ab-aa57-e27a3d8dcdfe\build\main.pdf; journal-latex\build\compile-history\c19648ba-3293-4ed8-9184-dd47ffd8e9fd\build\main.pdf; journal-latex\build\compile-history\fa08a485-d333-4abe-98b1-1eaf890429ac\build\main.pdf

MALIN aims to preserve instructional content while changing how learners interact with textbook
exercises. We specify the dependencies linking multimodal extraction, adaptation-category
prediction, constrained generation and human review. The hybrid extraction study reported
content-text F1 of 0.897 for its Gemini 2.5 Flash configuration on 791 exercises. We audit the
Patty prototype at a pinned historical commit and document its textbook records, batch worker,
class-based prompt routing, typed outputs, correction controls and standalone HTML exports. A
separate extraction working tree connects native text, visual crops and classification; its handoff
to Patty is not verified. A different live database revision prevents assigning the audited source to
the deployed build. An offline check of the repository’s dummy fixtures confirms parser behavior
and illustrates that schema validity does not guarantee content completeness. The code records
approval, but the audited export path does not use it to gate delivery. These findings clarify
what the integration implements and what requires validation. Published component scores do
not measure complete adaptation quality, accessibility, correction effort or learning benefit.

### Historical abstract group7

Locations: journal-latex\build\citation_integrity\baseline-20261115-233401\root-artifacts\main.pdf; journal-latex\build\revision_2026-11-15\cycle0\MALIN_Journal.pdf

MALIN aims to preserve instructional content while changing how learners interact with textbook
exercises. We review the progression from activity modeling and visual detection to hybrid
extraction, adaptation-type classification and interactive rendering. The hybrid extraction study
reported content-text F1 of 0.897 for its Gemini 2.5 Flash configuration on 791 exercises. We
audit the Patty prototype at a pinned historical commit and document its textbook records, batch
worker, class-based prompt routing, typed outputs, correction controls and standalone HTML
exports. The historical image-only extraction call differs from the published text-anchored
method and the later interface’s CSV controls. A different live database revision prevents
assigning the audited source to the deployed build. An offline check of the repository’s dummy
fixtures confirms parser behavior and illustrates that schema validity does not guarantee content
completeness. The code records approval, but the audited export path does not use it to gate
delivery. These findings clarify what the integration implements and what requires validation.
Published component scores do not measure complete adaptation quality, accessibility, correction
effort or learning benefit.

### Historical abstract group8

Locations: journal-latex\build\citation_integrity\baseline-20261115-233401\sections\frontmatter.tex; journal-latex\build\journal_style\baseline-20261116-004854\sections\frontmatter.tex

MALIN aims to preserve instructional content while changing how learners interact with textbook exercises. We specify the dependencies linking multimodal extraction, adaptation-category prediction, constrained generation and human review. The hybrid extraction study reported content-text F1 of 0.897 for its Gemini 2.5 Flash configuration on 791 exercises. We audit the Patty prototype at a pinned historical commit and document its textbook records, batch worker, class-based prompt routing, typed outputs, correction controls and standalone HTML exports. A separate extraction working tree connects native text, visual crops and classification; its handoff to Patty is not verified. A different live database revision prevents assigning the audited source to the deployed build. An offline check of the repository's dummy fixtures confirms parser behavior and illustrates that schema validity does not guarantee content completeness. The code records approval, but the audited export path does not use it to gate delivery. These findings clarify what the integration implements and what requires validation. Published component scores do not measure complete adaptation quality, accessibility, correction effort or learning benefit.

### Historical abstract group9

Locations: journal-latex\build\compile-history\17fdbfef-11ca-48b1-8e75-2699090ef637\build\main.pdf

Transforming textbook exercises into accessible interactions requires preservation of source
content, instructional roles and transformation provenance. This targeted methodological Review
compares document-parsing approaches against these requirements and synthesizes MALIN’s
extraction, classification, adaptation and review mechanisms.
Previously published hybrid
extraction reports content-text F1 of 0.897 on 791 exercises; this is a component result, not whole-
chain performance. New deterministic evidence uses one original French exercise and mutations to
test an isolated interface-conversion prototype against actual frozen consumer/model code. All 24
original assertions and 16 targeted regressions pass on that example. Explicit mapping supports
exact envelope recovery and native/sidecar word-bank consistency; supported asset references
are checked and unsupported syntax is rejected. Retained provenance is not authenticated,
and classifier inputs remain different. Independent recomputation from authorized archives
separates strict-schema compatibility from permissive acceptance for 278 exported bodies; earlier
serialization checks observe additional-property removal. The contribution is a transferable
preservation decision procedure with bounded executable examples, rather than a deployed
converter or validated accessibility intervention. Human-review controls are documented, but
mandatory review of exported outputs is not established. Production integration, pedagogical
fidelity and learner outcomes require separate evidence.

### Historical abstract group10

Locations: journal-latex\build\compile-history\3807247b-a267-4d5d-a68f-0a24ed58f58c\build\main.pdf; journal-latex\build\compile-history\99327f18-454d-4422-9248-0961a47b0301\build\main.pdf

Transforming textbook exercises into accessible interactions requires preservation of source
content, instructional roles and transformation provenance. This targeted methodological Review
compares document-parsing approaches against these requirements and synthesizes MALIN’s
extraction, classification, adaptation and review mechanisms.
Previously published hybrid
extraction reports content-text F1 of 0.897 on 791 exercises; this is a component result, not whole-
chain performance. New deterministic evidence uses one original French exercise and mutations
to test an isolated interface-conversion prototype against actual frozen consumer/model code.
All 23 pre-specified checks pass: translating only the type discriminator exposes ignored English
properties, while explicit field mapping and a necessary sidecar permit exact envelope round-trip
recovery. Asset-manifest errors and unsupported conditions are rejected; historical and latest
classifier inputs remain different. Supporting analysis of 278 exported bodies separates strict-
schema compatibility from permissive parsing and observes removal of additional properties during
model serialization. The contribution is a transferable preservation framework with bounded
executable examples, rather than a deployed converter or validated accessibility intervention.
Human-review controls are documented, but mandatory review of exported outputs is not
established. Production integration, pedagogical fidelity and learner outcomes require separate
evidence.

### Historical abstract group11

Locations: journal-latex\build\compile-history\c582edc2-254f-4625-9f57-1b1f6aee411a\build\main.pdf; journal-latex\build\compile-history\e1e7be73-9474-44da-a737-89df3b0b3045\build\main.pdf

Transforming textbook exercises into accessible digital resources requires preservation of in-
structional content across extraction, classification and adaptation. This methodological review
specifies the dependencies linking native text and visual evidence, semantic exercise fields,
adaptation-category prediction, strategy selection, typed generation, human supervision and
interactive delivery. Published MALIN studies provide component-level evidence; the hybrid
extraction study reports content-text F1 of 0.897 on 791 exercises. Implementation analysis
distinguishes the text–style extraction/classification route from the reference Patty adaptation
architecture and defines preservation requirements for their interchange. Structural verification
of 278 distinct exported adaptation bodies finds 225 compliant with a historical strict JSON
Schema and all 278 accepted by the corresponding isolated permissive models in a separately
specified validation environment. Parser acceptance therefore does not certify field preservation,
renderability or pedagogical correctness. The methodological contribution is an evidence-qualified
specification of stage contracts and failure boundaries, rather than a new extraction algorithm or
validated cross-repository integration. A provenance-matched full-chain trace and learner-outcome
evaluation remain outside the demonstrated scope. The specification supports version-aware
reproduction and integration while keeping content fidelity, expert correction and accessibility
evaluation distinct.

### Historical abstract group12

Locations: journal-latex\build\compile-history\c93438b3-2da9-4d16-98fc-2a087d44304c\build\main.pdf; journal-latex\build\compile-history\ff0aaaa4-01ce-4d4c-9b5f-d36069aa642a\build\main.pdf

Transforming textbook exercises into accessible interactions requires preservation of source
content, instructional roles and transformation provenance. This targeted methodological Review
compares document-parsing approaches against these requirements and synthesizes MALIN’s
extraction, classification, adaptation and review mechanisms.
Previously published hybrid
extraction reports content-text F1 of 0.897 on 791 exercises; this is a component result, not whole-
chain performance. New deterministic evidence uses one original French exercise and mutations
to test an isolated interface-conversion prototype against actual frozen consumer/model code.
All 24 pre-specified checks pass: translating only the type discriminator exposes ignored English
properties, while explicit field mapping and a necessary sidecar permit exact envelope round-trip
recovery. Asset-manifest errors and unsupported conditions are rejected; historical and latest
classifier inputs remain different. Supporting analysis of 278 exported bodies separates strict-
schema compatibility from permissive parsing and observes removal of additional properties during
model serialization. The contribution is a transferable preservation framework with bounded
executable examples, rather than a deployed converter or validated accessibility intervention.
Human-review controls are documented, but mandatory review of exported outputs is not
established. Production integration, pedagogical fidelity and learner outcomes require separate
evidence.

### Historical abstract group13

Locations: journal-latex\build\revision_2026-11-15\cycle0\sections\frontmatter.tex

MALIN aims to preserve instructional content while changing how learners interact with textbook exercises. We review the progression from activity modeling and visual detection to hybrid extraction, adaptation-type classification and interactive rendering. The hybrid extraction study reported content-text F1 of 0.897 for its Gemini 2.5 Flash configuration on 791 exercises. We audit the Patty prototype at a pinned historical commit and document its textbook records, batch worker, class-based prompt routing, typed outputs, correction controls and standalone HTML exports. The historical image-only extraction call differs from the published text-anchored method and the later interface's CSV controls. A different live database revision prevents assigning the audited source to the deployed build. An offline check of the repository's dummy fixtures confirms parser behavior and illustrates that schema validity does not guarantee content completeness. The code records approval, but the audited export path does not use it to gate delivery. These findings clarify what the integration implements and what requires validation. Published component scores do not measure complete adaptation quality, accessibility, correction effort or learning benefit.

### Historical abstract group14

Locations: journal-latex\final_reviewer_corrections\baseline\sections\frontmatter.tex

Transforming textbook exercises into accessible interactions requires preservation of source content, instructional roles and transformation provenance. This targeted methodological Review compares document-parsing approaches against these requirements and synthesizes MALIN's extraction, classification, adaptation and review mechanisms. Previously published hybrid extraction reports content-text F1 of 0.897 on 791 exercises; this is a component result, not whole-chain performance. New deterministic evidence uses one original French exercise and mutations to test an isolated interface-conversion prototype against actual frozen consumer/model code. All 24 original assertions and 16 targeted regressions pass on that example. Explicit mapping supports exact envelope recovery and native/sidecar word-bank consistency; supported asset references are checked and unsupported syntax is rejected. Retained provenance is not authenticated, and classifier inputs remain different. Independent recomputation from authorized archives separates strict-schema compatibility from permissive acceptance for 278 exported bodies; earlier serialization checks observe additional-property removal. The contribution is a transferable preservation decision procedure with bounded executable examples, rather than a deployed converter or validated accessibility intervention. Human-review controls are documented, but mandatory review of exported outputs is not established. Production integration, pedagogical fidelity and learner outcomes require separate evidence.

### Historical abstract group15

Locations: journal-latex\peer_review_cycles\baseline\baseline_snapshot\sections\frontmatter.tex

Transforming textbook exercises into accessible digital resources requires preservation of instructional content across extraction, classification and adaptation. This methodological review specifies the dependencies linking native text and visual evidence, semantic exercise fields, adaptation-category prediction, strategy selection, typed generation, human supervision and interactive delivery. Published MALIN studies provide component-level evidence; the hybrid extraction study reports content-text F1 of 0.897 on 791 exercises. Implementation analysis distinguishes the text--style extraction/classification route from the reference Patty adaptation architecture and defines preservation requirements for their interchange. Structural verification of 278 distinct exported adaptation bodies finds 225 compliant with a historical strict JSON Schema and all 278 accepted by the corresponding isolated permissive models in a separately specified validation environment. Parser acceptance therefore does not certify field preservation, renderability or pedagogical correctness. The methodological contribution is an evidence-qualified specification of stage contracts and failure boundaries, rather than a new extraction algorithm or validated cross-repository integration. A provenance-matched full-chain trace and learner-outcome evaluation remain outside the demonstrated scope. The specification supports version-aware reproduction and integration while keeping content fidelity, expert correction and accessibility evaluation distinct.

### Historical abstract group16

Locations: journal-latex\peer_review_cycles\cycle1\source_snapshot\sections\frontmatter.tex

Transforming textbook exercises into accessible interactions requires preservation of source content, instructional roles and transformation provenance. This targeted methodological Review compares document-parsing approaches against these requirements and synthesizes MALIN's extraction, classification, adaptation and review mechanisms. Previously published hybrid extraction reports content-text F1 of 0.897 on 791 exercises; this is a component result, not whole-chain performance. New deterministic evidence uses one original French exercise and mutations to test an isolated interface-conversion prototype against actual frozen consumer/model code. All 24 pre-specified checks pass: translating only the type discriminator exposes ignored English properties, while explicit field mapping and a necessary sidecar permit exact envelope round-trip recovery. Asset-manifest errors and unsupported conditions are rejected; historical and latest classifier inputs remain different. Supporting analysis of 278 exported bodies separates strict-schema compatibility from permissive parsing and observes removal of additional properties during model serialization. The contribution is a transferable preservation framework with bounded executable examples, rather than a deployed converter or validated accessibility intervention. Human-review controls are documented, but mandatory review of exported outputs is not established. Production integration, pedagogical fidelity and learner outcomes require separate evidence.

### Historical abstract group17

Locations: journal-latex\sections\frontmatter.tex

Artificial intelligence offers complementary methods for transforming complex textbook PDFs into interactive educational resources. This methodological Review synthesizes MALIN's research on multimodal document understanding, examining a workflow from native PDF text, YOLO-based illustration detection and vision-language model extraction to structured exercises, multimodal adaptation-category classification, and large-language-model generation of interactive JSON rendered as HTML for human review. It distinguishes the conceptual workflow from documented implementations and examines preservation of instructional content across stages. In a published extraction study on 100 pages containing 791 exercises, the Gemini 2.5 Flash configuration reported content F1 of 0.897, a JSON-structure score of 0.998 and image recall of 0.978. A separate published classification study using 2,566 exercises reported accuracy of 0.802 and macro-F1 of 0.714 through multimodal model fusion. These component results do not constitute a unified end-to-end experiment. Additional structural analysis of 278 exported adaptation JSON bodies found 225 strict-schema passes and 278 isolated historical-model acceptances. The synthesis identifies unverified interfaces and separates structural compatibility from pedagogical fidelity. End-to-end accessibility and pedagogical effectiveness have not been experimentally validated.

## Excluded contextual/adjacent records

- P01: Design of an assessment tool for implementing assistive technology (AT) reuse programs in France — Contextual, not a MALIN component
- P02: Guide de l'enseignant: Les Fantastiques Exercices de Mathématiques — Pedagogical precursor/context
- P03: Les Fantastiques Exercices de mathématiques cycles 2 & 3: rapport final — Pedagogical precursor/context
- P04: Mathematical difficulties in developmental coordination disorder: Symbolic and nonsymbolic number processing — Contextual cognitive study, predates MALIN
- P05: Numerical abilities of school-age children with Developmental Coordination Disorder (DCD): A behavioral and eye-tracking study — Contextual cognitive study, predates MALIN
- P06: Subitizing and counting impairments in children with developmental coordination disorder — Contextual cognitive study, predates MALIN
- P07: Des outils pour aider les enfants dyspraxiques — Contextual dissemination, predates MALIN
- P08: Dyspraxie et mathématiques — Contextual practitioner article, predates MALIN
- P11: DigiCPA: A Human-in-the-Loop Framework for Automating the Inclusive Digitization of Singapore Math — Adjacent independent approach; outside MALIN pipeline, confirmed by user on 20 October 2026
- P24: Reconsidering conceptual knowledge: Heterogeneity of its components — Contextual; MALIN link not established
- P25: Accessible Digital Textbooks For All — Institutional context, not MALIN evaluation
