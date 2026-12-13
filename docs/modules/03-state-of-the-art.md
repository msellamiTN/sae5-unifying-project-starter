# 03 — État de l'art et étude comparative (AA1)

## Finalité

Démontrer que l'équipe comprend les solutions existantes et sait situer son projet. La fiche du module exige au moins cinq solutions existantes comparées.

## Protocole reproductible

1. Transformer le besoin en questions de recherche.
2. Définir mots-clés et synonymes.
3. Choisir des sources : documentation officielle, standards, publications scientifiques, dépôts et retours d'expérience pertinents.
4. Définir critères d'inclusion/exclusion.
5. Consigner date, URL, version et date de consultation.
6. Extraire les mêmes critères pour chaque solution.
7. Comparer les compromis et identifier les écarts.
8. Énoncer ce que le projet réutilise, adapte ou doit réellement apporter.

## Exemple — plateformes d'analyse

Candidats possibles à étudier : Power BI, Tableau, Metabase, Apache Superset, Grafana. Cette liste n'est pas une comparaison finalisée. L'équipe doit vérifier chaque caractéristique dans la documentation correspondant à la version considérée.

| Critère | Pourquoi il compte | Preuve à collecter |
|---|---|---|
| Cas d'usage couvert | Pertinence métier | Documentation / démo |
| Connecteurs | Intégration | Liste officielle + test |
| Contrôle d'accès | Confidentialité | Docs + essai |
| Déploiement | Exploitabilité | Guides d'installation |
| Extensibilité | Adaptation | APIs/plugins |
| Coût total | Faisabilité | Licence + ressources + exploitation |
| Limites | Valeur ajoutée du projet | Tests / issues / docs |

## Éviter les comparaisons superficielles

- Ne pas mélanger version gratuite et édition commerciale.
- Ne pas comparer une plateforme BI à un moteur de traitement comme s'ils avaient la même finalité.
- Ne pas affirmer « meilleur » sans critères et contexte.
- Ne pas confondre fonction annoncée et fonction testée.
- Distinguer documentation éditeur, publication indépendante et observation d'équipe.

## Livrable

Tableau comparatif de cinq solutions minimum, bibliographie annotée, synthèse des limites et gap analysis. Chaque affirmation importante doit être reliée à une source.


## Exemple fil rouge — comparer les approches Agentic AI

L'état de l'art doit comparer les approches simples et agentiques, pas seulement les frameworks à la mode.

| Approche | CampusFlow | StudentPulse | GreenCampus |
|---|---|---|---|
| Workflow déterministe | Parcours de réservation fixe | Pipeline de calcul et rapport | Seuils et règles d'alerte |
| RAG / recherche | FAQ et règles de réservation | Recherche documentaire avec citations | Recherche de procédures techniques |
| Agent avec tools | Interprétation de demande + outils de disponibilité | Synthèse contrôlée de résultats autorisés | Investigation et proposition d'action |
| Multi-agent | Séparation intake/recherche/réservation | Séparation qualité/analyse/preuves/synthèse | Séparation télémétrie/anomalie/investigation |

### Critères de comparaison

Comparer au minimum : qualité de réponse, robustesse, coût par tâche, latence, observabilité, facilité de test, contrôle des tools, isolation des données, réversibilité du fournisseur et complexité opérationnelle.

**Activité :** pour le scénario choisi, comparer un workflow sans LLM, un agent unique avec tools et une architecture multi-agent. Définir un jeu de tâches représentatives et un protocole d'évaluation identique. Le multi-agent n'est retenu que si un gain mesuré justifie sa complexité.

**Livrable :** tableau comparatif, sources datées, prototype ou preuve de faisabilité et ADR justifiant l'approche retenue.
