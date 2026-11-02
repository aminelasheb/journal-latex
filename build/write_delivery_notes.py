from pathlib import Path
import re,json,csv
from pypdf import PdfReader
R=Path(__file__).resolve().parents[1]
def put(n,s): (R/n).write_text(s.strip()+'\n',encoding='utf-8')
n=len(PdfReader(R/'MALIN_Journal.pdf').pages)
put('README.md',f'''
# MALIN — manuscrit scientifique de travail

Ouvrir **MALIN_Journal.pdf** dans ce dossier. Source principale : **main.tex**. Bibliographie : **references.bib**.

Titre : **MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation**.

Version révisée du 21 octobre 2026 : {n} pages, rédigées en anglais, avec cinq schémas originaux et deux figures composées de quatre images réellement extraites des publications, trois tableaux et 25 références citées. Les images publiées sont en pages 5 (annotation et JSON INFORSID) et 13 (exercice original et adaptation iTextbooks). Le récit suit les besoins de chaque transformation : histoire de l’extraction et dernière méthode hybride publiée → classification selon l’adaptation → génération d’un exercice interactif → plateforme finale. DigiCPA est une approche indépendante et a été retiré du papier et des schémas.

## Ce qui a été réalisé

- Inventaire de 28 PDF, 556 pages; extraction page par page et rendus conservés. OCR ajouté pour le guide et le poster sans texte exploitable. L’inventaire explicite la portée de lecture et les limites de l’analyse automatisée.
- Analyse des méthodes, jeux de données, résultats et limites, avec pages justificatives; distinction des variantes d’une même étude et des documents contextuels.
- Vérification de références et de la politique officielle MethodsX; les fichiers de contrôle et modèles officiels sont conservés.
- Inspection autorisée, en lecture seule, de la plateforme MALIN : formulaires, options de suivi entre étapes et exemple JSON/rendu. Aucune inférence soumise ni donnée téléversée. Aucun mot de passe dans les livrables.
- Réécriture autour des dépendances scientifiques entre étapes. La dernière extraction publiée est présentée avec son meilleur modèle **dans son propre protocole**; aucune supériorité globale entre articles n’est inventée.
- Cinq schémas originaux et quatre panneaux réels extraits de P10/P16, intégrés en deux figures avec attribution, pages sources et mention de la licence CC BY4.0 constatée dans les PDF. L’exemple inventé précédent est remplacé par la paire publiée originale/adaptée. Les droits des contenus pédagogiques tiers restent à confirmer avant soumission; les éléments de P13 tous droits réservés ne sont pas reproduits.
- Compilation avec l’installation MiKTeX existante, vérification des citations et contrôle visuel des pages. Aucun PDF original modifié.

## Fichiers à consulter

- `MANUSCRIPT_STATUS.md` : état scientifique et éditorial réel.
- `TODO_SCIENTIFIC.md` : preuves et décisions nécessaires avant soumission.
- `analysis/papers_inventory.md`, `literature_matrix.csv` : les 28 sources et leurs usages.
- `analysis/research_evolution.md`, `technical_results.md`, `limitations_and_gaps.md` : développement des recherches et réserves.
- `analysis/contribution_audit.md`, `integration_edges.csv`, `claim_source_ledger.csv` : statut des contributions et liens justifiés.
- `analysis/platform_inspection.md` : observations de l’interface finale et leurs limites.
- `analysis/journal_suitability.md`, `external_literature.md`, `verified_references.csv` : revue cible et sources complémentaires.
- `analysis/figure_review_and_rights.md` : illustrations et droits; `quality_checks.json`, `bibliography_audit.json` : vérifications finales.
- `figures/` : cinq schémas TikZ inclus et leurs PDF séparés, quatre crops PDF/PNG issus des publications; l’ancien exemple TikZ non inclus est conservé pour traçabilité. `sections/` : texte anglais modulaire.
- `extracted_figures/` : rendus et capture réservés à l’examen. Leur présence ne donne pas de droit de publication.
- `build/` : sorties de compilation, rendus de contrôle et outils intermédiaires. Tout travail temporaire reste dans ce dossier de projet.

## Recompiler

Depuis ce dossier, exécuter `build/compile.ps1` dans PowerShell. Il utilise pdfLaTeX et BibTeX de MiKTeX, effectue les passes nécessaires et copie le résultat vers `MALIN_Journal.pdf`. Les diagrammes TikZ sont inclus directement. `build/export_figures.py` exporte leurs PDF séparés avec le Python disponible; les chemins des outils sont documentés dans les scripts. Aucune installation LaTeX supplémentaire n’est nécessaire pour la version livrée.

## Limite essentielle

Le PDF est un **manuscrit complet et provisoire**, pas un article prêt à soumettre. L’implémentation de la chaîne est documentée; son efficacité globale, l’économie d’effort expert et les bénéfices pour les élèves ne sont pas démontrés par les résultats disponibles. L’interface actuelle n’a pas été exécutée sur un nouveau document. Le format Review de MethodsX est un choix de travail fondé sur les politiques consultées; un article Method demanderait une contribution distincte et des preuves supplémentaires. Les auteurs doivent valider le contenu, les chiffres, les déclarations et la cible éditoriale.
''')

put('MANUSCRIPT_STATUS.md',f'''
# État scientifique du manuscrit MALIN

**Révision : 21 octobre 2026. Niveau : manuscrit complet de travail, provisoire, non prêt à soumettre.**

PDF : `MALIN_Journal.pdf`, {n} pages. Titre : *MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation*.

## Sections rédigées

Résumé, mots-clés, highlights, graphical abstract, tableau de spécifications, contexte/accessibilité, portée des preuves, évolution motivée de l’extraction, état de l’art critique, dernière extraction hybride, classification et interface vers adaptation, génération et information visuelle, workflow et plateforme finale, validations disponibles, protocole global proposé, discussion, conclusion, déclarations et bibliographie. Cinq schémas originaux, deux figures composées de quatre panneaux extraits des articles P10/P16, et trois tableaux sont intégrés. Les images réelles figurent en pages 5 et 13. Les paragraphes TODO signalent les confirmations ou expériences requises.

## Sources exploitées

Les 28 PDF ont un dossier d’inspection dans l’inventaire; tous ne sont pas cités. Sources principales citées : P03 (rapport Cartable), P06 (Gomez/Huron), P10 (INFORSID), P12 (ICALT), P13 (DB&IS), P14 (alt-text), P16 (modèle), P19 (classification), P20 (thèse), P21/P22 (transcription/évaluation), P26 (illustrations). P15/P27 et posters apportent des versions liées, pas des réplications. Les publications externes nécessaires sont dans `verified_references.csv` : modèles et corpus documentaires, parsing natif/hybride, AD2AT, évaluation et accessibilité. La plateforme est citée comme ressource inspectée, pas comme publication expérimentale.

P01 et P24 sont contextuels, sans lien de composant démontré par le partage d’un auteur. P02/P07/P08/P25 contribuent au contexte et à l’analyse sans citation automatique. **P11 DigiCPA est extérieur à MALIN**, confirmé par l’utilisateur; exclu du manuscrit, des figures et de la bibliographie.

## Contributions déjà publiées

Modèles d’activité/page; extraction native/règles et token classification; classification d’adaptation et extensions de tâches; détection visuelle et JSON; rôle des illustrations; extraction hybride native/visuelle/VLM; transcription experte et travaux exploratoires sur descriptions. Les chiffres restent attribués à chaque protocole et ne sont ni additionnés ni fusionnés.

## Intégration effectivement étayée

P20 pp.165–166 décrit un outil extraction→classification→génération de JSON adapté→HTML, avec correction humaine. P13 évalue une sous-chaîne d’extraction connectée sur 791 exercices. Le 20/10/2026, les formulaires de la plateforme montrent les options de transition et un exemple existant associe JSON à rendu interactif. Aucun nouveau lot n’a été soumis. Les preuves d’implémentation sont distinguées des performances globales.

## Contributions réellement nouvelles de ce document

Rédaction originale centrée sur les dépendances entre transformations, traçabilité des sources, inspection de l’interface actuelle, cinq schémas originaux et proposition d’évaluation. Les quatre panneaux P10/P16 sont des illustrations déjà publiées, attribuées; ils ne constituent pas des sorties nouvelles de la chaîne actuelle. **Aucune nouvelle expérience, intégration logicielle réalisée ici, métrique validée ou preuve de bénéfice utilisateur.** La nouveauté scientifique d’un article de méthode reste à établir au-delà de cette explication structurée.

## Problèmes non résolus et données manquantes

- Version déployée et correspondance avec P13; mapping des schémas, vocabulaire de classes et catégorie→prompt.
- Prédictions brutes, références adaptées adjudicées et résultats complets de l’étude annoncée sur 918 exercices.
- Propagation des erreurs; qualité finale avant/après correction; fidélité pédagogique et fuite de réponse.
- Économie de correction contre préparation manuelle, usage réel, accessibilité fonctionnelle et bénéfices pour l’élève.
- Intégration automatique de la classification d’illustrations et de l’alt-text non établie.
- Incohérences : F1 ICALT versus précision/rappel; baseline images versus effectifs; corpus 2578/2579; identifiants de modèles et score global arrondi.
- Droits et accès aux corpus; auteurs/ordre/affiliations, CRediT, financement, intérêts, éthique et validation humaine.

## MethodsX : conformité partielle

Guide officiel et modèles Method/Review consultés. `.tex` accepté; classe MethodsX spécifique non confirmée, donc classe `article` stable avec rubriques du modèle Review et style numérique `elsarticle-num`. Les limites du modèle sont contrôlées (résumé 200 mots, contexte 500, conclusion 250, sept mots-clés, dix éléments maximum); voir audit automatique. 25 références réelles citées. Frais affichés lors de la consultation : 1660 USD hors taxes; aucun engagement ni soumission.

Le format de travail reste **Review**, avec un exposé centré sur la méthode et une analyse critique, car une nouveauté méthodologique et une validation intégrée nouvelles ne sont pas démontrées. Ce choix n’est pas une décision scientifique des auteurs ni une garantie éditoriale. Si les auteurs souhaitent Method, il faut définir une contribution distincte et fournir ses expériences. Une simple reformulation des publications ne suffit pas. UAIS est une alternative plausible examinée, sans changement de cible effectué.

## Vérifications de livraison

PDF compilé avec MiKTeX existant; toutes les pages rendues; citations résolues et marges contrôlées; schémas inspectés visuellement et exportés séparément. Les contrôles machine sont dans `quality_checks.json` et `bibliography_audit.json`; ils vérifient la cohérence technique, pas la vérité de chaque affirmation. Les empreintes des 28 originaux sont inchangées. La relecture scientifique humaine et les points de `TODO_SCIENTIFIC.md` conditionnent toute soumission.
''')

put('TODO_SCIENTIFIC.md',r'''
# Travaux scientifiques restant avant soumission

Le manuscrit est entièrement rédigé et compilé. Les points suivants sont des besoins de preuves et des décisions; ils ne doivent pas être résolus en inventant des expériences ou en remplaçant des TODO par des affirmations.

## 1. Définir la contribution et le type d’article

- Valider le titre et l’angle extraction → classification → adaptation → plateforme, avec DigiCPA exclu.
- Décider si MethodsX Review est adapté à cette analyse de méthodes et suffisamment distinct des publications. Si l’objectif est Method, définir précisément la méthode nouvelle et les validations additionnelles requises; ne pas changer seulement l’étiquette.
- Déclarer les recouvrements avec articles et thèse; vérifier les contrats et, si nécessaire, interroger la rédaction avec une présentation concrète de la contribution. Aucune soumission automatique.

## 2. Geler et documenter la chaîne réelle

- TODO: Integration not yet verified — commit/version de plateforme, environnement, modèles/checkpoints ou API datée, prompts, paramètres de génération, schémas et logiciels.
- Confirmer quelle extraction est réellement déployée et son lien avec le DB&IS 2026; le modèle sélectionné par défaut dans un formulaire n’est pas une identification complète du backend.
- Documenter le montage des champs extraction vers `instruction_hint_example` et `statement`, le vocabulaire actuel et la sélection catégorie→prompt→composants.
- Vérifier les formes `multipleChoiceInput` / `multipleChoicesInput` et migrations de versions.
- Publier au moins un exemple autorisé traversant réellement toutes les étapes avec entrées/sorties, erreurs et corrections. La figure illustrative du papier ne remplace pas cet exemple.
- Établir séparément si le rôle des illustrations ou l’alt-text est connecté automatiquement; sinon maintenir leur statut complémentaire.

## 3. Produire la validation globale manquante

- TODO: Experimental evidence required — terminer et fournir les résultats du test annoncé sur 918 exercices, avec protocole, manifestes et références.
- Mesurer les mêmes exercices avant et après correction : couverture, texte, rôles, associations d’images, catégorie, adaptation, contrôles et acceptation pédagogique.
- Ajouter ablations texte natif/styles/crops/VLM/post-traitement; séparer natif, scanné et mixte; tenir des collections ou éditeurs entiers hors apprentissage et développement des prompts.
- Mesurer coût et temps complet de correction face à préparation manuelle à qualité contrôlée; inclure échecs, reprises et rejets.
- Évaluer navigation clavier, dispositif d’assistance, focus, lecteurs d’écran et autres exigences applicables; distinguer conformité fonctionnelle, utilisabilité, fatigue et apprentissage.
- Présenter les essais avec élèves uniquement après autorisations/consentements et analyse terminée; aucune efficacité déduite de sessions annoncées ou d’un rendu visible.

## 4. Résoudre les incohérences et l’accès aux données

- TODO: Author confirmation required — ICALT 2025 Table II : précision/rappel/F1, seuils et agrégations.
- Même demande pour baseline .727 dans l’article images au regard de 131/244; confirmer le sous-ensemble exact.
- Corpus thèse 2578/2579; nombre de classes, split et correspondance au déploiement.
- Fournir prédictions non arrondies pour score global hybride et règles exactes des sous-métriques/matching.
- Compléter les métadonnées d’actes/pagination non établies sans les inférer.
- TODO: Data unavailable — prédictions, références, code de scoring et manifestes non fournis. Définir accès restreint aux pages protégées et publier artefacts partageables, schémas, prompts, exemples synthétiques et configurations.

## 5. Validation humaine et édition

- TODO: Author confirmation required — liste/ordre d’auteurs, affiliations, correspondant, CRediT, financeur/rôle, intérêts et éthique.
- Faire relire chaque affirmation et citation par les auteurs, contrôler les traductions et les conditions de réutilisation.
- Cinq schémas sont originaux; quatre panneaux publiés de P10/P16 sont reproduits dans deux figures avec source/figure/page et mention de licence CC BY4.0. Confirmer les droits sur les éléments pédagogiques tiers avant soumission publique. Les images P13 (tous droits réservés), la thèse et la capture du site restent pour examen, sans permission de reproduction établie. Voir `analysis/reused_figures_rights.csv`.
- Valider déclaration d’assistance IA, responsabilité humaine, fichiers exigés et format final avec le template officiel applicable.
- Revérifier le guide, les frais et les politiques à la date effective de soumission. Aucun résultat ne doit être présenté comme obtenu après cette livraison sans nouvelle preuve.
''')
print('French delivery notes written; current PDF pages:',n)
