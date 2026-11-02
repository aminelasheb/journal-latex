# État scientifique du manuscrit MALIN

**Révision : 21 octobre 2026. Niveau : manuscrit complet de travail, provisoire, non prêt à soumettre.**

PDF : `MALIN_Journal.pdf`, 24 pages. Titre : *MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation*.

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
