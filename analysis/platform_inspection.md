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
