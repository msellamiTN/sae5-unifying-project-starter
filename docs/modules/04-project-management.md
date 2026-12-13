# 04 — Scrum, collaboration et pilotage (AA7)

## Équipe et rôles

Quatre rôles opérationnels sont nommés : Product Owner délégué, Scrum Master tournant, responsable qualité et responsable déploiement. Ces rôles organisent le travail ; ils ne remplacent pas la responsabilité collective.

## Artefacts

- Product Backlog : travail ordonné par valeur, risque et dépendance.
- Sprint Backlog : objectif du sprint, items sélectionnés et plan.
- Incrément : version intégrée satisfaisant la Definition of Done.

## Cérémonies utiles

| Cérémonie | Question centrale | Trace |
|---|---|---|
| Sprint Planning | Que peut-on livrer et pourquoi ? | Sprint Goal |
| Daily | Quel progrès, quel obstacle, quelle adaptation ? | Blocages/actions |
| Review | Quel incrément fonctionne ? | Démo/feedback |
| Retrospective | Quelle amélioration tester ? | Action mesurable |

## User story et estimation

Découper les stories verticalement, de façon à livrer un parcours utilisateur vérifiable. Éviter les tâches purement techniques sans lien explicite aux résultats, sauf tâches d'enabler nécessaires.

Exemple d'acceptation :
- données de démonstration chargées ;
- utilisateur autorisé connecté ;
- indicateur affiché avec période et fraîcheur ;
- accès non autorisé refusé ;
- tests inclus dans le pipeline.

## Pilotage par les preuves

Suivre au minimum : objectif sprint atteint/non atteint, stories terminées selon DoD, défauts ouverts, tests critiques, risques, dépendances, décisions et actions de rétro. La vélocité ne doit pas devenir une mesure individuelle ou une cible artificielle.

## Exemple de board

```mermaid
flowchart LR
  A[Product Backlog] --> B[Ready]
  B --> C[In Progress]
  C --> D[Review]
  D --> E[Done]
  D -->|Feedback| C
  C -->|Blocked| F[Blocked + owner]
  F --> C
```
