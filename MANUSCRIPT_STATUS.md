> État courant17novembre2026 : `MALIN_Journal.pdf`,28pages. Rapport et vérification dans `final_reviewer_corrections/`. Les notes R2 ci-dessous sont historiques ; la disponibilité publique et la conformité finale du résumé graphique ne sont pas établies.

> Repère courant après rangement : ouvrir `MALIN_Journal.pdf` (R2, 27 pages). La copie nommée R2 est conservée dans `r2_corrections/deliverables/`. Les anciens rapports cités ci-dessous sont localisés dans `reports/INDEX.md`. Les notes historiques sont conservées.

> Mise à jour du 16 novembre 2026 : R1 et la récupération scientifique sont terminés ; R2 a été annulé à votre demande. Le PDF courant contient26pages. Les nouveaux résultats sont24contrôles synthétiques déterministes et la vérification ciblée des278artefacts avec Pydantic2.10.6. Il ne s’agit pas d’une validation de la chaîne de production. Voir recovery/MANUSCRIPT_REVISION_REPORT.md, FINAL_VERIFICATION.json et FINAL_SUBMISSION_BLOCKERS.md pour l’état actuel ; les notes suivantes conservent l’historique antérieur.

# Current export-evidence integration — 16 November 2026

Current deliverable: 25 pages. Verified export findings are now integrated in the adaptation, validation and provenance sections; see PATTY_EXPORT_MANUSCRIPT_INTEGRATION.md and PATTY_EXPORT_CLAIM_EVIDENCE_LEDGER.md. C2/C3 remain open; M4/M6 are partially strengthened; per-record human review (M7) remains unverified. Earlier status entries below are historical, not current counts or validation certification.

# Revision du 15 novembre 2026

Révision du récit méthodologique et audit séparé du dépôt extractionPipeline-TxtStyle ajoutés. Voir SCIENTIFIC_AUDIT_REPORT.md et MASTER_PROMPT_REMAINING.md. Les états antérieurs ci-dessous sont historiques et ne certifient pas cette nouvelle révision. Les cinq relectures et le benchmark complet restent à terminer après interruption des agents.

# État scientifique du manuscrit MALIN

**Révision : 9 novembre 2026. Niveau : manuscrit complet de travail, provisoire, non prêt à soumettre.**

PDF : `MALIN_Journal.pdf`, 24 pages. Titre : *MALIN: From Multimodal Textbook Extraction to Human-Supervised Accessible Adaptation*.

## Sections rédigées

Résumé, contexte, évolution, état de l’art, extraction, classification, adaptation, architecture Patty, contrats, exécution, corrections, export, reproductibilité, validation, discussion et déclarations. Le document inclut cinq figures (graphical abstract compris) et cinq tableaux, dont deux nouveaux tableaux de contrats et composants. Les quatre panneaux publiés sont conservés.

## Sources exploitées

Les 28 PDF ont un dossier d’inspection dans l’inventaire; tous ne sont pas cités. Sources principales citées : P03 (rapport Cartable), P06 (Gomez/Huron), P10 (INFORSID), P12 (ICALT), P13 (DB&IS), P14 (alt-text), P16 (modèle), P19 (classification), P20 (thèse), P21/P22 (transcription/évaluation), P26 (illustrations). P15/P27 et posters apportent des versions liées, pas des réplications. Les publications externes nécessaires sont dans `verified_references.csv` : modèles et corpus documentaires, parsing natif/hybride, AD2AT, évaluation et accessibilité. La plateforme est citée comme ressource inspectée, pas comme publication expérimentale.

P01 et P24 sont contextuels, sans lien de composant démontré par le partage d’un auteur. P02/P07/P08/P25 contribuent au contexte et à l’analyse sans citation automatique. **P11 DigiCPA est extérieur à MALIN**, confirmé par l’utilisateur; exclu du manuscrit, des figures et de la bibliographie.

## Contributions déjà publiées

Modèles d’activité/page; extraction native/règles et token classification; classification d’adaptation et extensions de tâches; détection visuelle et JSON; rôle des illustrations; extraction hybride native/visuelle/VLM; transcription experte et travaux exploratoires sur descriptions. Les chiffres restent attribués à chaque protocole et ne sont ni additionnés ni fusionnés.

## Intégration effectivement étayée

P20 pp.165–166 décrit un outil extraction→classification→génération de JSON adapté→HTML, avec correction humaine. P13 évalue une sous-chaîne d’extraction connectée sur 791 exercices. Le 20/10/2026, les formulaires de la plateforme montrent les options de transition et un exemple existant associe JSON à rendu interactif. Aucun nouveau lot n’a été soumis. Les preuves d’implémentation sont distinguées des performances globales.

## Contributions réellement nouvelles de ce document

Rédaction originale centrée sur les dépendances entre transformations, traçabilité des sources, inspection de l’interface actuelle, cinq schémas originaux et proposition d’évaluation. Les quatre panneaux P10/P16 sont des illustrations déjà publiées, attribuées; ils ne constituent pas des sorties nouvelles de la chaîne actuelle. **Aucune nouvelle expérience, intégration logicielle réalisée ici, métrique validée ou preuve de bénéfice utilisateur.** La nouveauté scientifique d’un article de méthode reste à établir au-delà de cette explication structurée.

## Audit Patty (9 novembre 2026)

Code local épinglé à 9bc8e7e (tag 20251015-152730). Le site déclare une autre migration. La chaîne auditée utilise une image annotée seule à l’extraction et un classifieur textuel; ne pas les confondre avec l’expérience hybride et les contrôles v3/CSV plus récents. Deux parseurs ont été exécutés hors ligne sur des fixtures factices du dépôt. Aucune exécution complète, mesure d’inférence ou évaluation participant n’a été ajoutée. Les neuf images annoncées ne sont pas jointes au texte reçu. Voir PLATFORM_CODE_EVIDENCE.md et PLATFORM_REPRODUCIBILITY.md.

## Problèmes non résolus et données manquantes

- Version déployée et correspondance avec P13; mapping des schémas, vocabulaire de classes et catégorie→prompt.
- Prédictions brutes, références adaptées adjudicées et résultats complets de l’étude annoncée sur 918 exercices.
- Propagation des erreurs; qualité finale avant/après correction; fidélité pédagogique et fuite de réponse.
- Économie de correction contre préparation manuelle, usage réel, accessibilité fonctionnelle et bénéfices pour l’élève.
- Intégration automatique de la classification d’illustrations et de l’alt-text non établie.
- Incohérences : F1 ICALT versus précision/rappel; baseline images versus effectifs; corpus 2578/2579; identifiants de modèles et score global arrondi.
- Droits et accès aux corpus; auteurs/ordre/affiliations, CRediT, financement, intérêts, éthique et validation humaine.

## MethodsX : conformité partielle

Guide officiel et modèles Method/Review consultés. `.tex` accepté; classe MethodsX spécifique non confirmée, donc classe `article` stable avec rubriques du modèle Review et style numérique `elsarticle-num`. Les limites du modèle sont contrôlées (résumé 200 mots, contexte 500, conclusion 250, sept mots-clés, dix éléments maximum); voir audit automatique. 26 références citées, dont l’instantané logiciel Patty. Frais affichés lors de la consultation : 1660 USD hors taxes; aucun engagement ni soumission.

Le format de travail reste **Review**, avec un exposé centré sur la méthode et une analyse critique, car une nouveauté méthodologique et une validation intégrée nouvelles ne sont pas démontrées. Ce choix n’est pas une décision scientifique des auteurs ni une garantie éditoriale. Si les auteurs souhaitent Method, il faut définir une contribution distincte et fournir ses expériences. Une simple reformulation des publications ne suffit pas. UAIS est une alternative plausible examinée, sans changement de cible effectué.

## Vérifications de livraison

PDF compilé avec MiKTeX existant; toutes les pages rendues; citations résolues et marges contrôlées; schémas inspectés visuellement et exportés séparément. Les contrôles machine sont dans `quality_checks.json` et `bibliography_audit.json`; ils vérifient la cohérence technique, pas la vérité de chaque affirmation. Les empreintes des 28 originaux sont inchangées. La relecture scientifique humaine et les points de `TODO_SCIENTIFIC.md` conditionnent toute soumission.


## Focused R2 correction — 16 November 2026

Version courante : MALIN_Journal_R2.pdf (27 pages), identique au MALIN_Journal.pdf recompilé. Les deux contre-exemples ont été reproduits puis corrigés dans le prototype isolé2 :40/40 assertions (24 initiales+16 régressions) ; recalcul direct des archives :278 artefacts,225 conformes au schéma strict,278 acceptés par le modèle2.10.6 ;7/7 attentes sur les fixtures originales du vérificateur. La procédure de décision comporte huit responsabilités. Voir R2_CORRECTION_REPORT.md et R2_REVIEWER_RESPONSE_MATRIX.md ; état antérieur conservé dans r2_corrections/baseline. L'article reste une Review ciblée ; autorisations/contact de diffusion et déclarations des auteurs restent à valider. Aucune nouvelle revue ni R3 exécutée.
