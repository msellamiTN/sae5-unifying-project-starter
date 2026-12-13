# Guide étudiant

## Votre mission

Vous formez une équipe de quatre étudiants chargée de répondre à un problème ouvert proposé par une entreprise, un laboratoire ou un commanditaire validé par l'équipe pédagogique. Vous êtes responsables de l'analyse, des choix d'ingénierie, de la réalisation et des preuves de validation.

## Les quatre responsabilités d'équipe

| Rôle | Responsabilités | Traces attendues |
|---|---|---|
| Product Owner délégué | Clarifier la valeur, gérer les échanges commanditaire, prioriser | Décisions métier, backlog priorisé |
| Scrum Master tournant | Faciliter les cérémonies, rendre visibles blocages et risques | Comptes rendus, actions |
| Responsable qualité | Exigences, DoD, tests, qualité et traçabilité | Matrice exigences-tests, rapports |
| Responsable déploiement | Environnements, CI/CD, secrets, livraison | Workflows, manifests, runbook |

Les rôles sont nommés mais le travail reste collectif. Le Scrum Master tourne selon une cadence convenue. Chaque personne doit pouvoir expliquer les décisions et démontrer sa contribution.

## Règles de travail

1. Chaque exigence possède un identifiant, une origine, une priorité, un critère d'acceptation et une méthode de vérification.
2. Chaque décision d'architecture importante possède un ADR.
3. Toute contribution passe par Git et une revue de code adaptée.
4. Aucun secret, donnée personnelle réelle ou credential ne doit être commité.
5. Une fonctionnalité n'est « terminée » que si ses tests, sa documentation et ses critères d'acceptation sont satisfaits.
6. Les résultats expérimentaux sont reproductibles et les limites sont déclarées.
7. Les contributions individuelles sont traçables : journal de bord, issues, PR et revue par les pairs.

## Flux Git recommandé

```mermaid
gitGraph
  commit id: "main stable"
  branch feature/issue-12
  checkout feature/issue-12
  commit id: "implementation"
  commit id: "tests and docs"
  checkout main
  merge feature/issue-12 id: "reviewed PR"
```

- Une issue par unité de travail significative.
- Branches courtes : `feature/<issue>-<slug>`, `fix/<issue>-<slug>`.
- Pull request avec contexte, test plan et captures si utiles.
- Au moins un reviewer différent de l'auteur.
- Pas de push direct sur la branche stable, si les droits permettent une protection.

## Definition of Ready (DoR)

Une story est prête si le besoin, l'utilisateur concerné, les critères d'acceptation, la priorité, les dépendances et les données nécessaires sont compris.

## Definition of Done (DoD)

Une story est terminée si :
- les critères d'acceptation passent ;
- le code est relu ;
- les tests pertinents sont automatisés ;
- les contrôles qualité et sécurité sont exécutés ;
- la documentation est mise à jour ;
- le pipeline est vert ;
- la fonctionnalité est démontrable.

## Journal de bord individuel

Pour chaque séance de travail : date, objectif, actions, décisions, liens issues/PR/commits, difficultés, apprentissages et prochaine action. Le journal décrit des preuves, pas seulement des heures passées.

## Préparer la soutenance

Chaque étudiant doit être capable d'expliquer le problème, une exigence, une décision d'architecture, un test, un incident ou un arbitrage auquel il a contribué. La présentation comprend une partie en anglais de 5 minutes, conformément à la fiche du module.
