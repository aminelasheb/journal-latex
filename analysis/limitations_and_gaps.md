# Limites et lacunes

## Preuves scientifiques

- L'implémentation du noyau est documentée (P20 pp.165–166), mais son évaluation globale reste annoncée comme en cours (pp.166–167). TODO: Experimental evidence required.
- Les scores portent sur unités, corpus et versions différents. Les versions linguistiques et la thèse peuvent reprendre les mêmes études. Une méta-moyenne ou un produit des scores n'a aucune justification ici.
- Les classes rares, les exercices multi-opérations et les catégories atypiques sont sous-représentés ou exclus dans certains protocoles. Leurs échecs doivent compter dans une évaluation de production.
- Les cinq éditeurs de P13 et les 22 manuels disponibles en 2025 ne définissent pas une validation générale de toutes les matières, langues, scans et niveaux.
- Les observations de P21 et le plan SCD de P22 sont essentiels pour le besoin utilisateur; ils ne valident pas des sorties MALIN automatiques. P20 p.164 mentionne quatre enfants avec analyse à venir.

## Intégration et représentations

- DTD XML/TEI/DocBook, JSON d'extraction et JSON interactif sont des représentations différentes. Un convertisseur universel sans perte, versionné et testé n'est pas fourni par les textes.
- Le contrôle d'existence d'un crop (P13) n'établit pas sa bonne appartenance sémantique à un exercice.
- La restauration des styles par alignement ne garantit pas l'égalité du texte. Une séquence grammaticale volontairement dégradée ne doit pas être « améliorée ».
- Aucun raccordement complet et versionné du classifieur d'illustrations, d'AltScore et de la branche Braille/tactile à la plateforme principale n'est établi. TODO: Integration not yet verified. DigiCPA est extérieur à MALIN et n'est donc pas un raccordement manquant du projet.
- P13 formule une pénalité de cohérence, mais explique sa réalisation par validation et corrections après génération. Ne pas revendiquer un apprentissage conjoint ou un décodage formellement contraint entraîné de bout en bout.

## Réplication

- Le corpus original et les annotations sont soumis aux restrictions de redistribution signalées par les auteurs. Les sorties, splits, poids et programmes exacts ne sont pas tous fournis. TODO: Data unavailable.
- Un dépôt existe mais n'a pas été exécuté dans cet audit. Une promesse de publication du code ne suffit pas à prouver la reproductibilité.
- Les versions API, prompts, checkpoints, graines, stratégies d'appariement et règles de normalisation doivent être gelés. Les noms génériques de modèles ne suffisent pas.
- Les contradictions de chiffres sont consignées dans `technical_results.md`, à résoudre avec les auteurs, sans altération des articles originaux.

## Fidélité et accessibilité

- Un JSON valide ou une bonne détection ne garantit ni la préservation de la tâche ni l'utilisabilité de l'interface.
- Les reformulations doivent modifier l'action nécessaire sans ajouter la réponse, supprimer des distracteurs ou changer les données de l'exercice.
- La classification du rôle d'une image ne suffit pas à autoriser sa suppression. L'erreur « essentielle prédite décorative » doit être étudiée séparément.
- AD2AT vient du cinéma anglophone; la transférabilité aux activités scolaires francophones n'est pas démontrée. AltScore reste exploratoire et son alignement aux préférences des personnes concernées est à valider.
- Les besoins varient d'une personne à l'autre; les possibilités d'un mode d'entrée ne sont pas une mesure de son utilisabilité.

## Limites propres au manuscrit

Revue narrative ciblée sur un corpus fourni, recherche complémentaire non exhaustive, sans protocole PRISMA ni pré-enregistrement. Analyse automatisée et lecture critique ciblée; la relecture humaine exhaustive reste une étape d'auteur, surtout pour les pages OCR et les tableaux complexes. Les bibliographies complètes des 28 documents n'ont pas toutes été vérifiées : seules les 25 références sélectionnées pour le manuscrit font l'objet du registre de vérification. Le manuscrit est une base complète et provisoire, pas une soumission validée.


## Mise à jour de périmètre et interface — 20 octobre 2026

DigiCPA est une approche indépendante, hors pipeline MALIN (confirmation de l’utilisateur); toute formulation antérieure de « branche/extension » doit se lire comme un rapprochement thématique, et non comme une brique MALIN. Il est retiré du manuscrit et de ses schémas. Le fil actuel relie la dernière extraction hybride, son histoire scientifique, la classification et l’adaptation jusqu’à la plateforme. L’inspection en lecture seule confirme des options de suivi entre étapes et un rendu JSON/HTML; elle ne remplace pas une exécution ou une évaluation globale. Voir `platform_inspection.md` et `contribution_audit.md`.
