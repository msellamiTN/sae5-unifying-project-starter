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


## Exemple fil rouge — piloter un projet Agentic AI en Scrum

Créer des stories verticales qui traversent interface, orchestrateur, policy, tools et tests. Ne pas organiser le backlog uniquement par « développer l'agent 1 », « développer l'agent 2 ».

### Exemples de stories

- **CampusFlow :** en tant qu'étudiant, je peux consulter les créneaux disponibles ; le système ne révèle pas les réservations auxquelles je n'ai pas accès.
- **StudentPulse :** en tant que conseiller autorisé, je peux demander une synthèse d'un groupe autorisé ; chaque affirmation est liée à une source consultable.
- **GreenCampus :** en tant qu'opérateur, je peux recevoir une proposition d'investigation ; aucune action sur un équipement n'est déclenchée sans approbation et mécanisme externe autorisé.

### Definition of Done spécifique

Une story Agentic AI n'est terminée que si :
- les critères métier sont testés ;
- les appels d'outils passent par le contrôle d'autorisation ;
- les cas de refus et d'abstention sont testés ;
- les prompts/configurations sont versionnés sans secrets ;
- les traces sont corrélées et ne divulguent pas de données sensibles ;
- les tests adversariaux pertinents sont exécutés ;
- la documentation et la démonstration sont à jour.

**Activité :** construire un Product Backlog de 12 à 20 stories, ordonné par valeur et risque. Prévoir au moins un sprint consacré à la réduction des risques techniques et de sécurité.
