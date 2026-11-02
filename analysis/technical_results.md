# Résultats techniques et contrôle de comparabilité

## Registre de résultats retenus

- **P16, PDF pp.11–13, Table 3 p.12** : apprentissage sur 167 pages; tests additionnels 30/30 pages. Macro-F1 .9867 (livre connu), .9873 (autre livre de même collection), .6168 (autre collection). Labels de régions grossiers. Ne pas transformer ces scores en taux d'exercices finaux exacts.
- **P19, pp.3–6, Table 1 p.5** : 2 566 exercices, 32 classes, split 70/10/20 stratifié. Vote majoritaire : exactitude .802, macro-F1 .714, exactitude du sous-ensemble minoritaire .583. L'exactitude minoritaire n'est ni le macro-F1 ni une moyenne des scores de toutes les petites classes. P15 reprend cette étude.
- **P10, Table 1 p.12** : YOLOv10x AP50 .781; AP50:95 .556. Exemples AP50 .538; leçons .418. Comparaisons avec configurations Detectron2/LayoutParser, pas toutes les architectures possibles. P09 résume des résultats liés; P20 Table 3.5 reprend cette famille.
- **P12, pp.4–5** : exercices 157 images d'entraînement/39 de test; colonnes 110/27 pages. Résultats .93/.98 appelés accuracy. L'évaluation et les moyennes de détection ne sont pas assez explicites pour assimiler toutes les colonnes à des définitions standard.
- **P26, pp.6–13** : 652 paires, dont 408 entraînement/validation et 244 test; trois classes. CamemBERT + pondération + 150 paires décoratives synthétiques : 85.25 % dans le texte, .853 dans la table; F1 .849. Le type exact de moyenne de F1 ne doit pas être inventé. P27 et P28 ne sont pas des réplications.
- **P20, pp.70–71, Tables 3.6–3.7** : comparaison 11 pages/69 exercices. Exact match de l'exercice .957 (LayoutLMv2), .797 (YOLOv10x), .652 (Gemini 2.0 Flash); faux positifs non inclus dans ce calcul. Les deux premiers utilisent le texte natif, Gemini l'image. Ce protocole n'est pas celui de P13.
- **P20, Table 4.3 p.90** : version 33 classes, meilleur vote .797 exactitude et .652 macro-F1. Pas une évolution directement comparable au .802/.714 de P19. Les descriptions du corpus divergent d'une unité (voir ci-dessous).
- **P20, pp.107–118** : 3 301 exercices/16 opérations; 1 519 exemples partagés avec l'autre tâche. Table 5.3 p.116 : tâche cible, baseline .758 exactitude; multitâche .777; LwF .771; résultats d'une même graine, variabilité signalée. Aucun test multicorpus nouveau n'a été réalisé pour ce manuscrit.
- **P13, pp.11–14** : détecteur YOLOv11x, 228 pages annotées, environ 500 instances selon le texte; mAP@.5 .969 et F1 .93. Extraction : 100 pages, 5 éditeurs, 791 exercices. Gemini 2.5 Flash : rappel ID .980, structure JSON .998, labels .978, F1 contenu .897, rappel image .978, score global .931. Les cinq dimensions ne sont pas interchangeables.
- **P11, pp.3–4** : 60 feuilles; environ 750 annotations; split 80/10/10 dont l'unité doit être confirmée. F1 détecteur .9986 et précision .9988; 295 objets, succès SAM .892. Les 15 feuilles supplémentaires multilingues sont un examen qualitatif, sans score global. Cas illustratif d'un élève : pas un essai contrôlé.

## Incohérences à résoudre auprès des auteurs

1. P12 Table II p.5 : P=.90/R=.80/F1=.93 et P=.95/R=.80/F1=.98. Même agrégation et seuil impliqueraient respectivement .847 et .869 pour la moyenne harmonique. Ne pas corriger silencieusement; demander prédictions, définitions et moyennes.
2. P26 Table 2 p.7 : test 131/75/38 = 244; majorité 131/244=.537. Table 4 p.11 donne .727. Ne pas chiffrer un gain sur cette baseline sans clarification du sous-ensemble.
3. P20 p.82 : 2 578 exercices retenus; p.108 : 2 579 pour la tâche adaptation. Version exacte nécessaire.
4. P20 pp.74–75 : YOLOv10x, 614 annotations/228 pages, AP annoncé 93 %. P13 : YOLOv11x, environ 500 instances/228 pages. Ni mêmes poids ni mêmes données ne doivent être supposés.
5. P13 Table 1 : la formule pondérée appliquée aux nombres arrondis produit .931588, .784238, .773568 et .235448. Valeurs publiées .931/.785/.773/.235. Les arrondis/valeurs internes peuvent expliquer certaines différences; .785 ne se reconstruit pas directement. Les sorties et scores non arrondis sont requis. Aucune correction n'est présentée comme un nouveau résultat.
6. P14 p.3 emploie 37 266 pour décrire la partie MD; P20 Table 6.4 p.143 distingue source MPII-MD 37 266 et AD2AT-MD annoté 3 607 + VIW 226 paires. Le manuscrit retient cette distinction, corroborée par le résumé éditeur AD2AT (>3 800 paires).
7. P19 p.3 compte 2 748 extraits, mais les sous-effectifs 2 567+146+36 totalisent 2 749. Le sous-ensemble expérimental final 2 566/32 est explicitement décrit et retenu; recomptage des données initiales nécessaire si elles sont réutilisées.

## Ce qui n'a pas été calculé

Pas de score global MALIN issu des publications hétérogènes; pas de comparaison de leurs latences sur machines différentes; pas de résultat sur 918 exercices; pas d'efficacité clinique ou d'apprentissage déduite de la reconnaissance documentaire. Les vérifications arithmétiques ci-dessus sont des contrôles de rapport, pas de nouvelles expériences.


## Mise à jour de périmètre et interface — 20 octobre 2026

DigiCPA est une approche indépendante, hors pipeline MALIN (confirmation de l’utilisateur); toute formulation antérieure de « branche/extension » doit se lire comme un rapprochement thématique, et non comme une brique MALIN. Il est retiré du manuscrit et de ses schémas. Le fil actuel relie la dernière extraction hybride, son histoire scientifique, la classification et l’adaptation jusqu’à la plateforme. L’inspection en lecture seule confirme des options de suivi entre étapes et un rendu JSON/HTML; elle ne remplace pas une exécution ou une évaluation globale. Voir `platform_inspection.md` et `contribution_audit.md`.
