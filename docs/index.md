# Unifying Capstone Project

## ECUE U5.4.1 — Projet fédérateur | SAÉ 5 | S5 GLSI & IADS

**Un cours par projets, pas une suite de chapitres théoriques.** Vous allez apprendre à analyser un problème, concevoir une solution, la construire, la tester, l'industrialiser et défendre vos décisions en suivant trois scénarios complets, phase par phase.

<blockquote>
  Chaque phase doit vous permettre de passer de « je comprends le concept » à « je sais produire un résultat vérifiable dans mon dépôt ».
</blockquote>

## Commencer par un projet fil rouge

<div class="grid cards" markdown>

- :material-api: **A — CampusFlow (GLSI)**

  Construire une application de réservation de salles : règles métier, API, sécurité, concurrence, tests, CI/CD et exploitation.

  [Suivre le scénario complet](scenarios/campusflow.md)

- :material-chart-timeline-variant: **B — StudentPulse (IADS)**

  Construire une chaîne de données et une expérimentation d'aide à l'accompagnement : qualité, EDA, baseline, évaluation, Model Card et MLOps.

  [Suivre le scénario complet](scenarios/studentpulse.md)

- :material-leaf: **C — GreenCampus (hybride)**

  Construire une plateforme de télémétrie énergétique simulée : ingestion, séries temporelles, API, analytics, détection et observabilité.

  [Suivre le scénario complet](scenarios/greencampus.md)

</div>

[Voir la méthode des trois scénarios et les 14 phases](scenarios/index.md)

## Comment utiliser ce cours

1. Choisissez un scénario de référence en fonction de votre parcours et de votre sujet.
2. Suivez les 14 phases dans l'ordre ; chaque phase contient des actions concrètes, des livrables et des contrôles.
3. Réalisez les étapes dans votre propre dépôt Git, pas uniquement dans un document.
4. Remplacez progressivement les hypothèses du scénario par les faits et contraintes de votre commanditaire.
5. Conservez les preuves : commits, tests, ADR, résultats, captures utiles, rapports et démonstrations.
6. À chaque phase, faites relire les résultats et corrigez les écarts avant de poursuivre.

Les scénarios sont des supports pédagogiques. Ils ne constituent pas des exigences réelles d'un établissement. Toute donnée, règle métier, métrique ou seuil non validé doit rester explicitement identifié comme hypothèse.

## Les 14 phases du projet

| Phase | Travail à réaliser | Résultat attendu |
|---:|---|---|
| 00 | Orientation et équipe | Dépôt, rôles, Definition of Done |
| 01 | Découverte du problème | Problem statement, acteurs, faits et hypothèses |
| 02 | Exigences | Backlog, critères d'acceptation, traçabilité |
| 03 | État de l'art | Comparaison homogène et choix justifiés |
| 04 | Scrum et pilotage | Sprints, board, revues et rétrospectives |
| 05 | Architecture | Alternatives, diagrammes, ADR |
| 06 | Spécialisation | Conception GLSI, IADS ou hybride |
| 07 | Environnement | Dépôt et environnement reproductible |
| 08 | Implémentation | Incréments verticaux fonctionnels |
| 09 | Tests et qualité | Tests, mesures et rapport de validation |
| 10 | DevSecOps / MLOps | Pipeline automatisé et stratégie de release |
| 11 | Gouvernance et éco-conception | Sécurité, données, licences, sobriété |
| 12 | Observabilité | Dashboards, alertes et runbook |
| 13 | Livraison | Release, démonstration, rapport et soutenance |

## Parcours académique

La SAÉ mobilise le parcours commun et les spécialisations :
- **GLSI :** systèmes distribués, API, sécurité, résilience, DevSecOps.
- **IADS :** ingénierie des données, expérimentation, évaluation IA, MLOps.
- **Hybride :** intégration des deux disciplines lorsque le besoin le justifie.

Les deux parcours partagent le pilotage Scrum, la qualité logicielle, le CI/CD, la conformité, la protection des données, les licences et l'éco-conception.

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

## Ressources complémentaires

- [Roadmap 15 semaines](roadmap.md)
- [Guide étudiant](student-handbook.md)
- [Labs](labs/index.md)
- [Standards d'ingénierie](engineering-standards.md)
- [Modèles de livrables](templates/project-charter.md)

## Règle d'or

> Aucun choix technique sans besoin identifié, critère explicite, alternative considérée et preuve de validation. Aucun livrable ne doit être déclaré terminé sans démonstration ou vérification.
