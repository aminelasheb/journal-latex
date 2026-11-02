# MALIN — manuscrit scientifique de travail

Ouvrir **MALIN_Journal.pdf** dans ce dossier. Source principale : **main.tex**. Bibliographie : **references.bib**.

Titre : **MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation**.

Version révisée du 21 octobre 2026 : 24 pages, rédigées en anglais, avec cinq schémas originaux et deux figures composées de quatre images réellement extraites des publications, trois tableaux et 25 références citées. Les images publiées sont en pages 5 (annotation et JSON INFORSID) et 13 (exercice original et adaptation iTextbooks). Le récit suit les besoins de chaque transformation : histoire de l’extraction et dernière méthode hybride publiée → classification selon l’adaptation → génération d’un exercice interactif → plateforme finale. DigiCPA est une approche indépendante et a été retiré du papier et des schémas.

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
