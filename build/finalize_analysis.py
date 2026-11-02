from pathlib import Path
import csv,json,re
R=Path(__file__).resolve().parents[1]
def put(n,s): (R/n).write_text(s.strip()+'\n',encoding='utf-8')
path=R/'analysis/literature_matrix.csv'
rows=list(csv.DictReader(path.open(encoding='utf-8-sig')))
by={r['id']:r for r in rows}
authors={
'P02':'Le Cartable Fantastique (institutional author; individual authorship not specified)',
'P03':'Le Cartable Fantastique (institutional report; Valérie Grembi listed as contact)',
'P04':'Alice Gomez; Manuela Piazza; Antoinette Jobert; Ghislaine Dehaene-Lambertz; Stanislas Dehaene; Caroline Huron',
'P05':'Alice Gomez; Manuela Piazza; Antoinette Jobert; Ghislaine Dehaene-Lambertz; Caroline Huron',
'P06':'Alice Gomez; Caroline Huron', 'P07':'Caroline Huron','P08':'Caroline Huron',
'P14':'Élise Lincker; Elisabeth Olamisan; Theodora Pazakou; Michèle Gouiffès; Camille Guinaudeau; Frédéric Dufaux',
'P15':'Élise Lincker; Camille Guinaudeau; Olivier Pons; Jérôme Dupire; Céline Hudelot; Vincent Mousseau; Isabelle Barbet; Caroline Huron',
'P18':'Élise Lincker; Léa Pacini; Mohamed Amine Lasheb; Olivier Pons; Jérôme Dupire; Camille Guinaudeau; Céline Hudelot; Vincent Mousseau; Isabelle Barbet; Caroline Huron',
'P19':'Élise Lincker; Camille Guinaudeau; Olivier Pons; Jérôme Dupire; Céline Hudelot; Vincent Mousseau; Isabelle Barbet; Caroline Huron',
'P23':'Olivier Pons; Isabelle Barbet; Jérôme Dupire; Valérie Grembi; Camille Guinaudeau; Céline Hudelot; Caroline Huron; Vincent Mousseau; Élise Lincker; Léa Pacini',
'P24':'Sébastien Puma; Emmanuel Sander; Matthieu Saumard; Isabelle Barbet; Aurélien Latouche',
'P25':'UNICEF Digital Education & Global Learning Innovation Hub (institutional author)',
'P27':'Saumya Yadav; Élise Lincker; Caroline Huron; Stéphanie Martin; Camille Guinaudeau; Shin’ichi Satoh; Jainendra Shukla',
'P28':'Saumya Yadav; Élise Lincker; Caroline Huron; Stéphanie Martin; Camille Guinaudeau; Shin’ichi Satoh; Jainendra Shukla'}
venues={
'P01':'Resources, Conservation & Recycling Advances 15, article 200094',
'P02':'Le Cartable Fantastique; undated teaching guide',
'P03':'Le Cartable Fantastique; CNSA final report, dossier 00000809, January 2022',
'P04':'Research in Developmental Disabilities 43–44, 167–178',
'P05':'Human Movement Science 55 (2017), 315–326; supplied article-in-press proof 2016',
'P06':'Research in Developmental Disabilities 104, article 103717',
'P07':'La Recherche, no. 539 (2018); supplied press clipping, final pages not established',
'P08':'ANAE 151 (2017); supplied proof; 689–692 cited by guide, not independently confirmed',
'P09':'JCJC INFORSID 2025, Pau; doctoral communication',
'P10':'INFORSID 2025, Pau; supplied 14-page author text plus cover; final pagination unconfirmed',
'P11':'Supplied manuscript attributed to ICALT 2026; official proceedings metadata unconfirmed',
'P12':'ICALT 2025, 199–203',
'P13':'DB&IS 2026; CCIS 3085, 234–248, Springer',
'P14':'IA-ÉDU@CORIA-TALN 2025, 1–9',
'P15':'TALN 2023, volume 4, 121–130',
'P16':'iTextbooks 2023; CEUR Workshop Proceedings 3444, 37–53',
'P17':'Handiversité 2023, Gif-sur-Yvette; poster',
'P18':'IA-ÉDU@CORIA-TALN 2025, 79–82',
'P19':'CBMI 2023, 71–78, ACM',
'P20':'CNAM doctoral thesis, 2025; NNT 2025CNAM0066; HAL deposit 2026',
'P21':'AAATE 2025, Nicosia; HAL manuscript, final proceedings metadata unconfirmed',
'P22':'AAATE 2023, Paris; extended abstract, final pagination unconfirmed',
'P23':'TALN 2023, project descriptions, 30–31',
'P24':'Journal of Experimental Child Psychology 227, article 105587 (2023; online 2022)',
'P25':'UNICEF institutional programme brief, August 2026',
'P26':'MMM 2025, LNCS 15508, 212–225, Springer',
'P27':'TALN 2024, volume 1, 708–719',
'P28':'TALN 2024, Toulouse; poster'}
for r in rows:
 if r['id'] in authors:r['authors']=authors[r['id']]
 r['authors']=r['authors'].replace('Elise Lincker','Élise Lincker').replace("Shin'Ichi Satoh",'Shin’ichi Satoh')
 r['venue_and_pages']=venues[r['id']]
 r['metadata_verification']='Supplied title/author pages; publisher/Crossref where documented in verified_references.csv; unknown fields explicitly marked'
 r['inspection']='All pages extracted and rendered; source-specific critical analysis; OCR on P02 and image-only P17 page. See inventory for reading limitations.'
by['P11']['relationship']='Adjacent independent approach; outside MALIN pipeline, confirmed by user on 20 October 2026'
by['P11']['pipeline_role']='No MALIN pipeline role; retained only in the supplied-corpus inventory; omitted from manuscript and bibliography'
by['P13']['doi']='10.1007/978-3-032-30863-4_15'
by['P20']['pipeline_role']='Strongest documentary evidence of implemented DCD chain; visual research branch not thereby proven connected; DigiCPA outside MALIN'
by['P05']['limitations']='Supplied proof lacks final pagination; final journal pages verified through Crossref; eye-tracking exclusions; not an accessibility-system experiment'
with path.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
findings=R/'analysis/paper_findings.json'
findings.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')

# Preserve the reading disclosure and hashes; replace unreliable raw metadata lines.
p=R/'analysis/papers_inventory.md';s=p.read_text(encoding='utf-8')
for r in rows:
 marker=f"## {r['id']} —"
 start=s.index(marker);stop=s.find('\n## P',start+1)
 if stop<0:stop=len(s)
 block=s[start:stop]
 block=re.sub(r'- Année : .*?\n',f"- Année : {r['year']}. Auteurs : {r['authors']}.\n- Support et pagination : {r['venue_and_pages']}.\n",block)
 block=re.sub(r'- DOI repéré : .*?\n',f"- DOI : {r['doi']}. HAL : {r['hal']}.\n",block)
 block=re.sub(r'- Statut : .*?\n',f"- Statut : {r['relationship']}.\n",block)
 block=re.sub(r'- Relations et utilisation : .*?\n',f"- Relations et utilisation : {r['pipeline_role']}.\n",block)
 s=s[:start]+block+s[stop:]
s+='\n## Rectification du périmètre\n\nLe 20 octobre 2026, l’utilisateur a confirmé que DigiCPA est une approche indépendante, extérieure au pipeline MALIN. P11 est conservé dans cet inventaire de 28 fichiers, mais retiré du manuscrit, des schémas et des références citées. Les auteurs indiqués par des métadonnées de création PDF ont été remplacés par les signatures visibles; les rapports institutionnels ne sont pas attribués à leur opérateur bureautique.\n'
put('analysis/papers_inventory.md',s)

put('analysis/platform_inspection.md',r'''
# Plateforme finale MALIN — inspection du 20 octobre 2026

URL : https://malin.cahiersfantastiques.fr/ . Accès autorisé par l’utilisateur. Identifiant de session neutre « Documentary inspection ». Aucun mot de passe conservé dans les livrables. Aucun fichier téléversé, aucun lot créé, aucune inférence soumise, aucun exercice existant modifié.

## Observations directes

- Le formulaire `/new-extraction-batch` accepte un PDF. Il expose fournisseur/modèle, schémas v2/v3, prompt et options « Run classification after extraction » et « Run adaptations after classification ».
- Configuration affichée lors de l’inspection : fournisseur Gemini, valeur sélectionnée gemini-2.0-flash; alternatives visibles gemini-2.5-flash et gemini-3-flash-preview. Ce défaut d’interface ne prouve pas la version du backend ni celle des expériences publiées.
- Le schéma v3 emploie `instruction`, `labels`, `statement`, `hint`, `example`, `references`, ainsi qu’id, type, images et image_type. La page indique que texte et styles sont extraits et ajoutés au prompt. Celui-ci demande de copier le texte du CSV et d’utiliser l’image pour frontières et structure. Ce sont des consignes, pas une garantie mesurée d’exécution fidèle.
- `/new-classification-batch` accepte TSV ou saisie de `page`, `num`, `instruction_hint_example`, `statement`; à défaut le champ `id` doit suivre `p{page}_ex{num}`. Une liste de catégories et une option de déclenchement des adaptations sont visibles. Le modèle exact et le mapping avec les vocabulaires 2023/2025 restent à vérifier.
- `/new-adaptation-batch` expose modèle, format de réponse JSON/schema et composants permis par champ. Dans l’énoncé : free text, multiple choices, selectable, swappable, editable text, split word. Le prompt demande d’adapter sans résoudre. Le formulaire initial contient un exemple; il n’a pas été soumis.
- `/adapted-exercice-examples` juxtapose JSON et rendu. Le premier exemple inspecté expose trois `swappableInput`, `editable: true`, dans une représentation `format: v1`; instruction de construction de phrase. Affichage plein écran vérifié puis fermé; aucune réponse n’a été saisie.
- La page d’accueil montre des lots existants par étape. Leur existence n’est ni un effectif expérimental ni une mesure de réussite; les noms et dates des opérateurs ne sont pas repris dans le manuscrit.

## Statut probatoire

Ces observations corroborent les étapes et options de transition décrites dans P20 pp.165–167. Elles n’établissent pas la réussite du backend sur un nouveau document, la correspondance des modèles déployés avec P13, une traçabilité complète des corrections, la conformité d’accessibilité ou un bénéfice utilisateur.

Les états d’interface non secrets sont conservés dans `official_sources/platform-*-2026-10-20.txt`. Une capture sans données personnelles est réservée à l’examen dans `extracted_figures/platform-example-inspection.png`. Elle n’est pas reproduite automatiquement dans le manuscrit : aucune licence de reproduction n’a été établie. La figure pédagogique du papier est un dessin original avec un exemple rédigé pour ce document, clairement marqué non expérimental.
''')

put('analysis/contribution_audit.md',r'''
# Audit des contributions — version révisée du 20 octobre 2026

Le manuscrit suit les dépendances extraction → classification → adaptation → rendu sur la plateforme. L’évolution historique explique les choix de la dernière méthode d’extraction; il ne s’agit pas de fusionner les articles ni de revendiquer à nouveau leurs expériences. **DigiCPA est extérieur au pipeline MALIN**, selon la clarification explicite de l’utilisateur; il est exclu du manuscrit et des schémas.

## Already published

- Modèle d’activité/page XML et mappings TEI/DocBook : P16 pp.6–10, annexes; P20 chap.3.
- Classification selon adaptation : P19 pp.3–6, P15 version française; nouvelles versions de corpus et double tâche dans P20 chap.4–5. Ni réplication indépendante ni progression de scores directement comparable.
- Détection visuelle et extraction vers JSON : P10/P12; P09 communication liée.
- Classification du rôle des illustrations : P26, précédé de P27/P28; même famille d’étude.
- Extraction hybride source texte/styles, images identifiées, VLM et post-traitement : P13 pp.8–14; publication Springer confirmée.
- Processus de transcription expert : P21; proposition d’évaluation SCD P22. AD2AT publié séparément; génération/AltScore exploratoires dans P14/P20.

## Demonstrated integration

- **Implémentation rapportée dans la thèse** : P20 pp.165–166 relie exercice structuré/classé, prompt par catégorie, JSON adapté et HTML, avec correction humaine. P20 p.219 illustre le mode test. Il serait inexact de dire que toute la chaîne est conceptuelle.
- **Sous-chaîne extraction évaluée** : P13 pp.8–14 relie texte/styles, crops identifiés, VLM, validation et reconstruction. Les 791 exercices concernent extraction/structuration, pas adaptation ni apprentissage.
- **Observation directe d’interface** : plateforme inspectée le 20/10/2026 : formulaires des trois étapes, options de suivi extraction→classification→adaptation, et JSON accompagné de son rendu. Aucune soumission ni exécution backend nouvelle; détails dans `platform_inspection.md`.

## Proposed but unvalidated

- Exigences de provenance minimale, séparation source/adaptation, identifiants stables, règles d’abstention et historique des corrections : propositions de reporting et robustesse, pas une nouvelle implémentation.
- Acceptation par exercice fondée sur contenu/intention/interaction/visuels : endpoint proposé, sans résultat.
- Ablations, analyse de propagation d’erreurs, comparaison contrôlée d’effort de correction et validation utilisateur sur version gelée : expériences nécessaires. Les 918 exercices sont une ressource annoncée par P20, sans résultats fournis.
- L’exemple illustré du papier est entièrement rédigé et dessiné pour expliquer la transformation. Il ne représente pas une sortie réelle du modèle ni une observation expérimentale.

## Missing evidence

- Correspondance vérifiée entre configuration publiée P13 et extraction déployée; versions exactes, mapping DTD/JSON, assemblage des champs pour le classifieur et catégorie→prompt.
- Export exécutable et reproductible de la chaîne; résultats avant et après corrections sur les mêmes exercices.
- Intégration automatique du classifieur d’illustrations et de la génération de textes alternatifs. Leur pertinence scientifique ne prouve pas leur connexion logicielle.
- Économie de travail expert, taux d’échecs graves, couverture par collection/type de PDF, accessibilité fonctionnelle et bénéfices pour les élèves.
- Clarifications des incohérences numériques identifiées, droits sur données, auteurs, financement, éthique et déclarations.

## Nouveauté effective du livrable

Rédaction originale centrée sur la transformation et ses dépendances, analyse critique et traçable, inspection de l’interface actuelle, six schémas vectoriels originaux et protocole proposé. **Aucune nouvelle contribution expérimentale validée.** La nouveauté méthodologique requise pour un article MethodsX de type Method n’est pas établie; la catégorie Review demeure un format provisoire, à discuter avec les auteurs et la revue. Le titre évite la revendication d’un nouveau framework intégralement validé.
''')

# Update earlier notes so adjacent work is not misrepresented as a missing connector.
for name in ['analysis/research_evolution.md','analysis/technical_results.md','analysis/limitations_and_gaps.md','analysis/external_literature.md']:
 p=R/name;s=p.read_text(encoding='utf-8')
 s+='\n\n## Mise à jour de périmètre et interface — 20 octobre 2026\n\nDigiCPA est une approche indépendante, hors pipeline MALIN (confirmation de l’utilisateur); toute formulation antérieure de « branche/extension » doit se lire comme un rapprochement thématique, et non comme une brique MALIN. Il est retiré du manuscrit et de ses schémas. Le fil actuel relie la dernière extraction hybride, son histoire scientifique, la classification et l’adaptation jusqu’à la plateforme. L’inspection en lecture seule confirme des options de suivi entre étapes et un rendu JSON/HTML; elle ne remplace pas une exécution ou une évaluation globale. Voir `platform_inspection.md` et `contribution_audit.md`.\n'
 put(name,s)
p=R/'analysis/journal_suitability.md';s=p.read_text(encoding='utf-8')
s=s.replace("5. Plusieurs incohérences numériques doivent être résolues auprès des auteurs. L'attribution ICALT 2026 de DigiCPA est conservée comme celle du manuscrit fourni; la référence officielle des actes n'a pas été confirmée indépendamment.","5. Plusieurs incohérences numériques doivent être résolues auprès des auteurs. DigiCPA, confirmé comme extérieur à MALIN, a été retiré du manuscrit et n’entre pas dans l’argument d’intégration.")
s+='\n## Révision centrée sur le workflow\n\nLe titre et le récit suivent désormais extraction hybride → classification → adaptation → plateforme, avec une histoire motivée par les difficultés scientifiques. L’inspection de l’interface apporte une corroboration documentaire, sans nouvelle expérience intégrée. Le format Review reste provisoire : une préférence des auteurs pour Method imposerait une méthode distincte et des preuves complémentaires, et ne peut être satisfaite par un changement d’étiquette. Six illustrations originales (dont le graphical abstract) et trois tableaux restent sous la limite de dix éléments.\n'
put('analysis/journal_suitability.md',s)

edges=[
('native PDF','text/style map','P13 pp.8–10','Demonstrated integration','Extraction evaluated; exact deployed version unverified'),
('rendered page','identified image crops / annotated page','P13 pp.8–11','Demonstrated integration','Crop ownership still requires evaluation'),
('text/style map + annotated page','semantic exercise JSON','P13 pp.9–12','Demonstrated integration','791-exercise extraction study'),
('extracted exercise','adaptation classification','P20 pp.165–166; platform extraction/classification forms','Demonstrated integration','Reported implementation and visible follow-up; no new backend run'),
('classification category','category-specific adaptation prompt','P20 p.165','Demonstrated integration','Current vocabulary/prompt mapping requires version confirmation'),
('adapted JSON','interactive HTML','P20 pp.165–166,219; platform examples','Demonstrated integration','Rendered example observed; no compliance or user efficacy test'),
('illustration-role classifier','automatic core chain','P26; P20 visual-accessibility discussion','Missing evidence','No automatic connection established'),
('alt-text generator','automatic core chain','P14; P20 chap.6','Proposed but unvalidated','Educational output and integration not validated'),
('DigiCPA','MALIN chain','User clarification 20 October 2026','Outside scope','Independent adjacent approach, no edge claimed')]
with (R/'analysis/integration_edges.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['from','to','evidence','category','boundary']);w.writerows(edges)

claims=[
('C01','Activity and page representations preserve distinct roles','lincker2023model','P16 pp.6–10','Already published','evolution/components'),
('C02','Hybrid extraction combines native text/styles, image crops and VLM','lasheb2026hybrid','P13 pp.8–12','Demonstrated integration','components; Fig.2'),
('C03','Gemini 2.5 Flash text F1 .897 on 791 exercises','lasheb2026hybrid','P13 Table1 PDF p.12','Already published','abstract/evaluation; no cross-study ranking'),
('C04','32-class classifier accuracy .802 macro-F1 .714','lincker2023classification','P19 Table1 PDF p.5','Already published','classification; corpus/protocol stated'),
('C05','Image roles depend on exercise context; text model best in study','yadav2025','P26 pp.7,11–13','Already published','adaptation; automatic core integration unverified'),
('C06','Structured/classified exercise conditions generation and HTML','lincker2025thesis','P20 pp.165–166','Demonstrated integration','adaptation/workflow'),
('C07','Platform forms expose stage follow-up options','malinplatform','UI inspection 2026-10-20; saved states','Demonstrated integration','Interface observation only, no inference submitted'),
('C08','918-exercise full-chain evaluation is ongoing in source','lincker2025thesis','P20 pp.166–167','Missing evidence','No completed results claimed'),
('C09','Expert transcription involves choices and review','pacini2025','P21 pp.3–9','Already published','Qualitative requirements, not pipeline efficacy'),
('C10','Acceptance rate and correction effort protocol','This manuscript','evaluation, prospective equation','Proposed but unvalidated','No measured values'),
('C11','Illustrative verb-selection transformation','This manuscript','Fig.4 authored example','Proposed but unvalidated','Not recorded output or experimental case')]
with (R/'analysis/claim_source_ledger.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['claim_id','claim','source_key','locator','status','scope']);w.writerows(claims)

put('analysis/figure_review_and_rights.md',r'''
# Figures, examen et droits

Les 556 pages des 28 PDF ont été rendues dans `extracted_figures/P01` à `P28`, avec planches de contact; P02 et P17 ont reçu un OCR complémentaire. Le catalogue des pages assure l’accès à toutes les figures, mais ne constitue pas une autorisation de reproduction ni une expertise humaine exhaustive de chaque image. Les figures techniques et tableaux essentiels ont été examinés avec leurs méthodes/résultats et pages justificatives dans la matrice.

## Éléments utiles identifiés

- P02 pp.61–92 : répertoire d’interfaces pédagogiques; P03 pp.12–13 : production; illustrations de besoins, pas résultats MALIN.
- P16 pp.6–10 : modèle d’activité/page et sérialisation; utile pour la taxonomie, sans recopier le dessin.
- P19 pp.2–6 : original/adaptation, modèles et résultats de classification; inspiration fonctionnelle, aucun extrait repris.
- P10/P12 : régions annotées et détection; P13 pp.8–12 : architecture hybride et Table1; servent de sources aux schémas/résultats redessinés avec attribution.
- P26 pp.5–13 : rôles d’illustrations, résultats et exemples; pas de reproduction de pages protégées.
- P20 pp.165–167 et219 : chaîne et interface de test; modèle de transformation et supervision décrits avec citation.
- P11 : approche indépendante DigiCPA, exclue des figures MALIN.
- Plateforme, exemple plein écran : capture locale dans `extracted_figures/platform-example-inspection.png`; sans mot de passe ni données personnelles. Licence de publication non établie; capture exclue du papier.

## Figures présentes dans le manuscrit

1. `graphical_abstract.tikz/.pdf` : aperçu original des étapes et de la supervision.
2. `evolution.tikz/.pdf` : évolution motivée par les limites des méthodes d’extraction.
3. `hybrid_extraction.tikz/.pdf` : branches texte/styles et visuelle, VLM, post-traitement.
4. `architecture.tikz/.pdf` : extraction → classification → génération → rendu → vérification.
5. `worked_example.tikz/.pdf` : page et interface originales; phrases rédigées pour ce manuscrit, aucun modèle exécuté.
6. `evaluation.tikz/.pdf` : niveaux d’évaluation et preuves manquantes.

Toutes sont vectorielles, éditables et accompagnées de sources dans leurs légendes. Aucune figure de PDF tiers n’est recopiée. L’assistance IA pour le code et la synthèse explicative est déclarée. Les droits sur la production originale finale et toute reproduction future doivent être validés par les auteurs humains; aucune image expérimentale n’a été fabriquée.
''')
print('Metadata, scope, platform evidence, source ledger and figure-rights audit finalized.')
