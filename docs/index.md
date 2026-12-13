# Unifying Capstone Project

## ECUE U5.4.1 — Projet fédérateur | SAÉ 5 | S5 GLSI & IADS

**Un projet d'ingénierie de bout en bout : analyser un problème ouvert, concevoir une solution industrielle, la réaliser, la tester, l'industrialiser et défendre les arbitrages.**

<div class="grid cards" markdown>

- :material-compass-outline: **Découvrir**

  Comprendre le cadre, les compétences et les règles du projet.

  [Commencer par l'orientation](modules/00-orientation.md)

- :material-timeline-clock-outline: **Suivre le parcours**

  Quinze semaines, quatre jalons et des preuves attendues.

  [Voir la roadmap](roadmap.md)

- :material-laptop: **Pratiquer**

  Des labs guidés, avec outils, commandes, exemples et critères de sortie.

  [Explorer les labs](labs/index.md)

- :material-source-branch: **Construire**

  Utiliser les modèles, les ADR, les tests et les workflows communs.

  [Consulter les standards](engineering-standards.md)

</div>

## Le contrat pédagogique

À la fin de la SAÉ, chaque équipe doit présenter une solution cohérente et exécutable, ainsi que les preuves de sa qualité. Le parcours est commun jusqu'aux décisions de conception, puis se décline :

- **GLSI :** architecture distribuée, services/API, résilience, sécurité et industrialisation DevSecOps.
- **IADS :** plateforme de données, expérimentation IA, évaluation rigoureuse, déploiement supervisé et MLOps.

Les deux parcours partagent le pilotage Scrum, la qualité logicielle, le CI/CD, la conformité juridique, la protection des données, les licences et l'éco-conception.

## Boucle d'ingénierie

```mermaid
flowchart LR
  A[Problème ouvert] --> B[Exigences vérifiables]
  B --> C[Alternatives et arbitrages]
  C --> D[Architecture]
  D --> E[Implémentation]
  E --> F[Tests et preuves]
  F --> G[Déploiement et supervision]
  G --> H[Livraison et soutenance]
  F -->|Défaut ou écart| E
  G -->|Dérive ou incident| B
```

## Répartition du travail

La fiche ECUE prévoit 105 h au total : 45 h de projet encadré et 60 h de travail personnel. L'équipe est composée de quatre étudiants avec des rôles nommés et des responsabilités traçables. Les jalons formels sont aux semaines 3, 6, 10 et 15.

## Règle d'or

> Aucun choix technique sans besoin identifié, critère explicite, alternative considérée et preuve de validation.
