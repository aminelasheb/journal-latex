# MethodsX — audit officiel, 20 octobre 2026

## Décision de travail

Conserver MethodsX comme cible, sous la catégorie **Review article**, et préparer une revue méthodologique critique. Ne pas présenter la synthèse comme une nouvelle méthode intégrée expérimentalement validée. L'adéquation thématique paraît plausible; l'admissibilité et l'acceptation restent des décisions éditoriales.

## Sources officielles effectivement consultées

- [Guide actuel](https://www.sciencedirect.com/journal/methodsx/publish/guide-for-authors) : accès HTTP automatisé refusé (403), puis **lecture réussie dans le navigateur**, y compris Aims and scope, Article types, File format, Research data, déclarations et permissions.
- [Accès ouvert et frais actuels](https://www.sciencedirect.com/journal/methodsx/publish/open-access-options) : lecture réussie dans le navigateur, **1 660 USD hors taxes**, ligne « All articles ». Tarif final personnalisé selon affiliations, accords et programme géographique; aucun paiement effectué.
- [Modèle officiel méthode](https://legacyfileshare.elsevier.com/promis_misc/MethodsX-Method-Article-Template.docx), version 7, septembre 2024 : téléchargé, texte lu, conservé dans `official_sources/`.
- [Modèle officiel revue](https://legacyfileshare.elsevier.com/promis_misc/MethodsX-Review-Template.docx), version 6, septembre 2024 : téléchargé, texte lu, conservé dans `official_sources/`.
- [Instructions officielles aux évaluateurs](https://legacyfileshare.elsevier.com/promis_misc/751614reviewer_guidelines.pdf) : document officiel ancien; ne pas le faire passer pour une mise à jour 2026.
- [Politique éthique Elsevier](https://www.elsevier.com/about/policies-and-standards/publishing-ethics) : consultée, notamment originalité et publication redondante.

## Ce qui est confirmé

La revue est multidisciplinaire et accepte actuellement quatre catégories : méthode, protocole, revue méthodologique, lettre à l'éditeur. Une revue doit évaluer les méthodes existantes et discuter leurs limites ou des modifications. Le guide demande des preuves d'efficacité/comparaison pour les contributions de méthode. Il ne justifie pas de rebaptiser un programme de recherche en nouveau système validé.

Le format `.tex` est explicitement accepté comme source éditable. Aucun fichier de classe LaTeX spécifique MethodsX n'a été identifié/validé : `article` est donc un **choix de travail stable**, avec les rubriques du modèle officiel de revue. Ce n'est pas une certification de conformité typographique finale. Les sources Word officielles sont conservées pour une éventuelle conversion.

Le modèle de revue impose Article information, Abstract (200 mots), Review Highlights, Graphical abstract séparé, Specifications table, Background (500 mots), Method details, Conclusion (250 mots), Ethics statements, CRediT author statement, Acknowledgments, Declaration of interests, et références. Il indique au maximum 10 éléments et 100 références. Le guide générique évoque 25 références de méthode : le manuscrit reste à **25 références**, évitant cette ambiguïté. Le résumé respecte aussi la limite plus stricte de 200 mots du modèle malgré les 250 du guide générique; les mots-clés sont limités à sept.

Les données/code/modèles sont inclus dans la définition des research data. Le guide applique l'option A : dépôt et citation encouragés. Ce n'est pas une obligation de redistribution illicite des pages de manuels. La restriction doit être explicitée et accompagnée d'artefacts reproductibles partageables.

Les figures tierces exigent crédit et permissions applicables. Depuis la révision du 21 octobre 2026, quatre panneaux réels issus de P10/P16 sont intégrés en deux figures, avec source précise, mention CC BY4.0 et description du recadrage. Les droits des contenus pédagogiques tiers restent à confirmer avant soumission publique. Les éléments tous droits réservés de P13 ne sont pas reproduits. Les cinq schémas originaux inclus sont construits en TikZ et leurs sources intellectuelles sont citées. Le guide actuel autorise l'assistance IA pour les diagrammes explicatifs avec responsabilité des auteurs et déclaration appropriée.

## Déjà publié et conférences

Le modèle méthode demande de citer les méthodes originales; cela ne constitue pas une permission générale de republier le même travail. La déclaration de soumission du guide exclut la publication préalable du même travail, avec exceptions précisées pour préprint, abstract, cours publié, thèse et registered report. Aucune règle MethodsX donnant un pourcentage automatique d'extension de conférence n'a été trouvée dans les sections consultées. Ne pas inventer de seuil de 30 % ou de permission implicite. Une éventuelle extension de conférence exige une contribution distincte, une déclaration transparente des recouvrements, les citations et la vérification des contrats de publication. Une revue critique a un objectif différent, mais elle doit dépasser une compilation promotionnelle des propres articles.

## Obstacles réels

1. Le manuscrit actuel reste une revue narrative ciblée sur un projet, pas une revue systématique exhaustive du domaine.
2. L'intégration de base est déjà décrite dans la thèse (PDF pp.165–167); les méthodes de 2023–2026 sont déjà publiées/déposées. Aucune nouvelle expérience n'est produite ici.
3. Les scores hétérogènes ne démontrent pas la fidélité finale d'un exercice accessible. L'étude annoncée sur 918 exercices n'a pas de résultats dans la thèse fournie.
4. L'export exact entre versions, les modèles gelés, les prompts et les droits des jeux de données ne sont pas entièrement disponibles. Les dépôts cités existent, sans reproduction locale du système.
5. Plusieurs incohérences numériques doivent être résolues auprès des auteurs. DigiCPA, confirmé comme extérieur à MALIN, a été retiré du manuscrit et n’entre pas dans l’argument d’intégration.
6. Liste d'auteurs, CRediT, consentements/avis éthiques des études réutilisées, intérêts, rôle du financeur et validation finale doivent être approuvés.

## Alternative crédible, sans changement de cible

[Universal Access in the Information Society — périmètre officiel](https://link.springer.com/journal/10209/aims-and-scope) accepte des contributions sur architectures, méthodes, outils, évaluations, revues et études de cas d'accessibilité. Une étude intégrée centrée sur la fidélité pédagogique et l'usage pourrait y être pertinente après validation substantielle. Ce choix demanderait une décision des auteurs; aucune réorientation ni soumission n'a été effectuée.

**Niveau actuel : manuscrit complet de travail; pas prêt à soumettre.**

## Révision centrée sur le workflow

Le titre et le récit suivent désormais extraction hybride → classification → adaptation → plateforme, avec une histoire motivée par les difficultés scientifiques. L’inspection de l’interface apporte une corroboration documentaire, sans nouvelle expérience intégrée. Le format Review reste provisoire : une préférence des auteurs pour Method imposerait une méthode distincte et des preuves complémentaires, et ne peut être satisfaite par un changement d’étiquette. Après ajout des images réelles, cinq schémas originaux (graphical abstract compris), deux figures reproduites et trois tableaux atteignent dix éléments, sans dépasser la limite du modèle.


## Révision du 9 novembre 2026

La nouvelle section Patty figure sous Method details du format Review. Le modèle officiel conservé indique au maximum 10 éléments et 100 références. Cinq figures et cinq tableaux, y compris le graphical abstract et les spécifications, totalisent dix éléments. La revue cite désormais 26 entrées, avec le code logiciel épinglé. L’audit du code et le contrôle de parseurs ne constituent pas une validation d’article Method. La consultation directe du guide a renvoyé HTTP 403; aucun changement de politique n’est inféré.
