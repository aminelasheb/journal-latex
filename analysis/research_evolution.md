# Évolution scientifique de MALIN

Les identifiants P01–P28 renvoient à l'inventaire; les pages sont physiques, couvertures HAL comprises. Une succession de travaux ne démontre pas un transfert logiciel ou un même jeu de données.

## 1. Besoins et expertise préalable

P04–P08 précèdent le financement MALIN et documentent les difficultés motrices, visuo-spatiales et numériques, sans tester le pipeline. P06 pp.3–9 montre notamment qu'une explication par le seul suivi visuel n'épuise pas les difficultés de dénombrement. P02 (OCR, pp.5–21 et 61–92) décrit des adaptations d'interaction et les risques de fatigue. P03 pp.5–8 décrit co-conception et retours; pp.19–20 distingue diffusion et évaluations à venir. Ces documents motivent des exigences, pas un effet clinique démontré du système automatique.

## 2. Objectif du projet, 2021–2023

Le [résumé ANR officiel](https://anr.fr/Projet-ANR-21-CE38-0014) définit une plateforme d'automatisation de la transposition experte. P23 pp.1–2 et P17 p.2 exposent ce programme. Le poster P17 a été rendu et reconnu par OCR, car sa page scientifique n'a pas de couche de texte. Ses flèches représentent des objectifs et ne prouvent pas un système déployé.

## 3. Modèles de structure et extraction native, 2023

P16 pp.6–10 distingue modèle du livre et modèle de page, fonctions pédagogiques et coordonnées/styles. La DTD et les exemples TEI/DocBook pp.17–18 établissent la représentation. Le pipeline pdfalto/MuPDF et l'interface d'annotation sont décrits pp.10–11. Les expériences de classification de tokens pp.11–13 montrent une chute de macro-F1 hors collection (.6168). Cela justifie l'étude d'autres méthodes d'extraction; cela ne remet pas à lui seul en cause la modélisation conceptuelle.

## 4. Décision d'adaptation, 2023 puis thèse 2025

P15 et P19 constituent une même famille de résultats, pas deux réplications. P19 pp.3–6 étudie 2 566 exercices/32 catégories avec CamemBERT, LayoutLMv2, LiLT et fusion. La catégorie prédit une adaptation, pas seulement un thème scolaire. P20 pp.82–95 modifie le corpus et passe à 33 catégories. P20 pp.106–118 ajoute 16 opérations pédagogiques et un scénario multitâche/séquentiel. L'opération pédagogique et l'interaction adaptée restent deux annotations distinctes, même si elles sont liées.

## 5. Rôle des illustrations, 2024–2025

P27 est la version française antérieure et P28 le poster de la famille P26. P26 pp.5–13 : 652 paires, trois rôles contextuels, test sur un autre éditeur. Le texte seul domine les fusions testées. Cette contribution répond à une question différente de la détection : une image extraite doit-elle être conservée, déplacée ou décrite ? Aucun de ces scores ne valide sa suppression automatique dans une adaptation complète.

## 6. Détection visuelle des exercices et éléments, 2025

P09 (JCJC), P10 (INFORSID) et P12 (ICALT) partagent des éléments du programme de détection. P10 pp.8–12 décrit l'annotation itérative, YOLOv10x, les configurations concurrentes et la structuration JSON. P12 pp.3–5 décrit les branches OCR/native et l'association géométrique mots/régions. Les 22 manuels disponibles ne sont pas 4 500 pages annotées/testées. Les limitations des classes rares et l'incohérence géométrique des annotations sont explicites.

## 7. Intégration documentée dans la thèse

P20 pp.74–75 : détection des illustrations, crops/identifiants, page annotée envoyée à Gemini, sortie JSON. P20 pp.165–166 : exercice structuré et classé, prompt propre à la catégorie, JSON interactif, conversion HTML; trois étapes automatiques et corrections humaines. Cette articulation est **implémentée selon la source**, pas simplement inférée. P20 pp.166–167 : évaluation sur 918 exercices d'un manuel CM1 non utilisé à l'entraînement, encore en cours. P20 p.219 montre l'interface en mode test. Le niveau de preuve de performance globale reste distinct du niveau de preuve d'implémentation.

## 8. Extraction hybride, 2026

P13 pp.8–12 ajoute PDFMiner, texte/styles, YOLOv11x, crops, VLM, contrôle des identifiants et restauration des styles. Une chaîne d'extraction connectée est évaluée sur 791 exercices; ce n'est pas une validation de la chaîne complète de génération accessible. La publication Springer est confirmée.

P11 pp.2–4 décrit DigiCPA, une approche indépendante extérieure à MALIN (confirmation de l’utilisateur), destinée aux objets pédagogiques et à la méthode CPA. Il n'est pas une étape ni une extension du workflow décrit dans le manuscrit. Son inspection reste documentée dans l’inventaire; ses résultats ne soutiennent aucune revendication d’intégration MALIN.

## Branche déficience visuelle et intervention humaine

P22 pp.2–3 propose une démarche SCD, sans résultat final. P21 pp.3–9 décrit observations, entretiens, choix de transcription, vérification, Braille/graphismes et retours. P14 pp.3–6 et P20 pp.138–158 étudient transfert depuis AD2AT, texte alternatif contextualisé, risque de dévoiler la réponse et AltScore exploratoire. Aucune chaîne automatique validée de production Braille ou tactile ne doit être déduite de ces descriptions.

La traçabilité détaillée figure dans `literature_matrix.csv` et `integration_edges.csv`.


## Mise à jour de périmètre et interface — 20 octobre 2026

DigiCPA est une approche indépendante, hors pipeline MALIN (confirmation de l’utilisateur); toute formulation antérieure de « branche/extension » doit se lire comme un rapprochement thématique, et non comme une brique MALIN. Il est retiré du manuscrit et de ses schémas. Le fil actuel relie la dernière extraction hybride, son histoire scientifique, la classification et l’adaptation jusqu’à la plateforme. L’inspection en lecture seule confirme des options de suivi entre étapes et un rendu JSON/HTML; elle ne remplace pas une exécution ou une évaluation globale. Voir `platform_inspection.md` et `contribution_audit.md`.
