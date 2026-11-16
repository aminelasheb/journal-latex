> Mise à jour du 16 novembre 2026 : R1 et la récupération scientifique sont terminés ; R2 a été annulé à votre demande. Le PDF courant contient26pages. Les nouveaux résultats sont24contrôles synthétiques déterministes et la vérification ciblée des278artefacts avec Pydantic2.10.6. Il ne s’agit pas d’une validation de la chaîne de production. Voir recovery/MANUSCRIPT_REVISION_REPORT.md, FINAL_VERIFICATION.json et FINAL_SUBMISSION_BLOCKERS.md pour l’état actuel ; les notes suivantes conservent l’historique antérieur.

# Revision du 15 novembre 2026

Révision du récit méthodologique et audit séparé du dépôt extractionPipeline-TxtStyle ajoutés. Voir SCIENTIFIC_AUDIT_REPORT.md et MASTER_PROMPT_REMAINING.md. Les états antérieurs ci-dessous sont historiques et ne certifient pas cette nouvelle révision. Les cinq relectures et le benchmark complet restent à terminer après interruption des agents.

# MALIN — manuscrit scientifique de travail

Ouvrir **MALIN_Journal.pdf** dans ce dossier. Source principale : **main.tex**. Bibliographie : **references.bib**.

Titre : **MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation**.

Révision du 9 novembre 2026 : audit du code Patty intégré au manuscrit MethodsX. Les figures issues des publications sont conservées. La nouvelle section décrit la chaîne à partir du commit historique, la distingue du site actuel et précise les limites de l’export et de la validation.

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

Les nouveaux livrables sont [l’architecture](PLATFORM_ARCHITECTURE.md), [les preuves dans le code](PLATFORM_CODE_EVIDENCE.md), [le workflow](IMPLEMENTATION_WORKFLOW.md), [la reproductibilité](PLATFORM_REPRODUCIBILITY.md), [les capacités vérifiées](PLATFORM_CAPABILITIES.md) et [le journal des modifications](MANUSCRIPT_CHANGELOG.md).

## Recompiler

Depuis ce dossier, exécuter `build/compile.ps1` dans PowerShell. Il utilise pdfLaTeX et BibTeX de MiKTeX, effectue les passes nécessaires et copie le résultat vers `MALIN_Journal.pdf`. Les diagrammes TikZ sont inclus directement. `build/export_figures.py` exporte leurs PDF séparés avec le Python disponible; les chemins des outils sont documentés dans les scripts. Aucune installation LaTeX supplémentaire n’est nécessaire pour la version livrée.

## Limite essentielle

Le PDF est un **manuscrit complet et provisoire**, pas un article prêt à soumettre. L’implémentation de la chaîne est documentée; son efficacité globale, l’économie d’effort expert et les bénéfices pour les élèves ne sont pas démontrés par les résultats disponibles. L’interface actuelle n’a pas été exécutée sur un nouveau document. Le format Review de MethodsX est un choix de travail fondé sur les politiques consultées; un article Method demanderait une contribution distincte et des preuves supplémentaires. Les auteurs doivent valider le contenu, les chiffres, les déclarations et la cible éditoriale.


## Focused R2 correction — 16 November 2026

Version courante : MALIN_Journal_R2.pdf (27 pages), identique au MALIN_Journal.pdf recompilé. Les deux contre-exemples ont été reproduits puis corrigés dans le prototype isolé2 :40/40 assertions (24 initiales+16 régressions) ; recalcul direct des archives :278 artefacts,225 conformes au schéma strict,278 acceptés par le modèle2.10.6 ;7/7 attentes sur les fixtures originales du vérificateur. La procédure de décision comporte huit responsabilités. Voir R2_CORRECTION_REPORT.md et R2_REVIEWER_RESPONSE_MATRIX.md ; état antérieur conservé dans r2_corrections/baseline. L'article reste une Review ciblée ; autorisations/contact de diffusion et déclarations des auteurs restent à valider. Aucune nouvelle revue ni R3 exécutée.
