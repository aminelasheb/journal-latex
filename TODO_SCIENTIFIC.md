> Liste courante des décisions humaines : `final_reviewer_corrections/REMAINING_HUMAN_ACTIONS.md`. Les listes suivantes conservent les demandes des versions antérieures.

> Mise à jour du 16 novembre 2026 : R1 et la récupération scientifique sont terminés ; R2 a été annulé à votre demande. Le PDF courant contient26pages. Les nouveaux résultats sont24contrôles synthétiques déterministes et la vérification ciblée des278artefacts avec Pydantic2.10.6. Il ne s’agit pas d’une validation de la chaîne de production. Voir recovery/MANUSCRIPT_REVISION_REPORT.md, FINAL_VERIFICATION.json et FINAL_SUBMISSION_BLOCKERS.md pour l’état actuel ; les notes suivantes conservent l’historique antérieur.

# Revision du 15 novembre 2026

Révision du récit méthodologique et audit séparé du dépôt extractionPipeline-TxtStyle ajoutés. Voir SCIENTIFIC_AUDIT_REPORT.md et MASTER_PROMPT_REMAINING.md. Les états antérieurs ci-dessous sont historiques et ne certifient pas cette nouvelle révision. Les cinq relectures et le benchmark complet restent à terminer après interruption des agents.

# Travaux scientifiques restant avant soumission

Le manuscrit est entièrement rédigé et compilé. Les points suivants sont des besoins de preuves et des décisions; ils ne doivent pas être résolus en inventant des expériences ou en remplaçant des TODO par des affirmations.

## 1. Définir la contribution et le type d’article

- Valider le titre et l’angle extraction → classification → adaptation → plateforme, avec DigiCPA exclu.
- Décider si MethodsX Review est adapté à cette analyse de méthodes et suffisamment distinct des publications. Si l’objectif est Method, définir précisément la méthode nouvelle et les validations additionnelles requises; ne pas changer seulement l’étiquette.
- Déclarer les recouvrements avec articles et thèse; vérifier les contrats et, si nécessaire, interroger la rédaction avec une présentation concrète de la contribution. Aucune soumission automatique.

## 2. Geler et documenter la chaîne réelle

- Fournir le SHA ou une archive en lecture seule de la version effectivement déployée, ses digests d’images et la migration 45f38dacee6f : le commit local historique ne correspond pas à cette révision de base. Confirmer la licence au SHA cité et le droit de redistribution des poids.
- Fournir les neuf captures anonymisées et une trace réelle autorisée du même exercice (original → JSON d’extraction → décision de classe → JSON adapté → rendu). Vérifier le chemin CSV/v3, le prétendu téléchargement JSON/ZIP et le rapport d’erreur anonymisé pour le lot signalé. Aucune cause ni fréquence n’est attribuable sans journaux.
- Pour la livraison, documenter les exclusions de l’export et vérifier séparément la couverture, les corrections et l’approbation; l’export historique ne filtre pas sur l’approbation.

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
