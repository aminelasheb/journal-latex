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
- L’exemple dessiné de la version précédente a été remplacé le 21/10/2026 par la paire originale/adaptée publiée dans P16; deux captures réelles de P10 sont ajoutées. Ce sont des illustrations antérieures attribuées, pas des sorties nouvelles de l’implémentation actuelle.

## Missing evidence

- Correspondance vérifiée entre configuration publiée P13 et extraction déployée; versions exactes, mapping DTD/JSON, assemblage des champs pour le classifieur et catégorie→prompt.
- Export exécutable et reproductible de la chaîne; résultats avant et après corrections sur les mêmes exercices.
- Intégration automatique du classifieur d’illustrations et de la génération de textes alternatifs. Leur pertinence scientifique ne prouve pas leur connexion logicielle.
- Économie de travail expert, taux d’échecs graves, couverture par collection/type de PDF, accessibilité fonctionnelle et bénéfices pour les élèves.
- Clarifications des incohérences numériques identifiées, droits sur données, auteurs, financement, éthique et déclarations.

## Nouveauté effective du livrable

Rédaction originale centrée sur la transformation et ses dépendances, analyse critique et traçable, inspection de l’interface actuelle, cinq schémas vectoriels originaux et deux figures composées de panneaux publiés et protocole proposé. **Aucune nouvelle contribution expérimentale validée.** La nouveauté méthodologique requise pour un article MethodsX de type Method n’est pas établie; la catégorie Review demeure un format provisoire, à discuter avec les auteurs et la revue. Le titre évite la revendication d’un nouveau framework intégralement validé.
