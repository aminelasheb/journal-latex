# MALIN — manuscrit MethodsX

**Document à ouvrir : [MALIN_Journal.pdf](MALIN_Journal.pdf)** — version corrigée après les reviews, 28 pages.

Titre : *MALIN: Preserving Textbook Exercises across Extraction, Classification and Review-Enabled Adaptation*.

## Fichiers essentiels

- `main.tex`, `sections/` : sources du manuscrit.
- `references.bib` : bibliographie ; `figures/` : figures.
- `MANUSCRIPT_STATUS.md`, `TODO_SCIENTIFIC.md` : état scientifique et points à valider.
- `R2_CORRECTION_REPORT.md`, `R2_REVIEWER_RESPONSE_MATRIX.md` : dernière correction et réponses à la relecture.
- Les autres fichiers `R2_*` à la racine documentent les tests, la reproduction, les décisions méthodologiques et les modifications.

## Organisation

- `reports/` : rapports antérieurs regroupés par thème ; voir [l’index](reports/INDEX.md).
- `analysis/` : analyses documentaires et preuves intermédiaires.
- `supplementary/` : documents scientifiques complémentaires.
- `r2_corrections/` : prototype corrigé, résultats, sauvegarde avant R2 et dossier S1/S2 destiné à une diffusion autorisée.
- `r2_corrections/deliverables/` : copie de livraison nommée R2, identique au PDF principal au moment du rangement.
- `recovery/`, `peer_review_cycles/`, `independent_review_26p/` : historiques de récupération et de relecture, conservés.
- `extracted_figures/` : illustrations examinées ; leur présence ne vaut pas autorisation de reproduction.
- `build/` : scripts, dépendances et fichiers générés. `build/main.pdf` est une sortie technique de compilation.
- `submission/` : documents de préparation à la soumission.

## Recompiler

Depuis ce dossier, dans PowerShell : `./build/compile.ps1`.
Le script utilise MiKTeX et met à jour **MALIN_Journal.pdf**, seul PDF principal à la racine.

## État réel

L’article reste une **Review méthodologique ciblée et provisoire**. Les 40 assertions déterministes concernent un exemple original et ses mutations ; le recalcul indépendant porte sur 278 artefacts, dont 225 conformes au schéma strict et 278 acceptés par le modèle historique. Ces résultats ne valident pas une chaîne de production complète ni les bénéfices pédagogiques ou l’accessibilité des adaptations.

Les auteurs doivent encore confirmer les déclarations, la validation humaine et les modalités autorisées de diffusion. Les textes anciens conservés dans les historiques décrivent leurs versions respectives ; ils ne remplacent pas les rapports R2 courants.

Le rangement n’a modifié ni le manuscrit, ni ses résultats, ni les PDF documentaires d’origine. Aucun fichier de preuve n’a été supprimé. Les anciens chemins et les sauvegardes sont répertoriés dans `reports/organization/`.


Dernière correction du17novembre2026 : voir `final_reviewer_corrections/SCIENTIFIC_REVISION_REPORT.md` et `REMAINING_HUMAN_ACTIONS.md`. Les53 échecs sont expliqués, les tests ciblés passent et S1/S2 sont préparés localement. La diffusion, les déclarations et le résumé graphique restent à valider par les auteurs.
