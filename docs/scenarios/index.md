# Les trois projets fil rouge — apprendre en construisant

Le cours se travaille à partir de trois projets complets. Chaque équipe choisit un scénario proche de son sujet, suit les mêmes phases d'ingénierie, puis remplace progressivement les hypothèses pédagogiques par ses propres observations, exigences, données et décisions.

> **Règle pédagogique :** les scénarios sont des guides de réalisation, pas des solutions à copier. Les choix techniques proposés sont des points de départ. Chaque équipe doit les justifier avec ses contraintes et ses preuves.

## Choisir son scénario

| Scénario | Parcours dominant | Produit à construire | Compétences mises en pratique |
|---|---|---|---|
| A — CampusFlow | GLSI | Application de réservation de salles et de gestion des disponibilités | API, identité, règles métier, concurrence, résilience, CI/CD |
| B — StudentPulse | IADS | Pipeline analytique et aide à l'identification de besoins d'accompagnement | qualité des données, analyse, baseline ML, évaluation, explicabilité, MLOps |
| C — GreenCampus | GLSI + IADS | Plateforme de suivi énergétique et détection d'anomalies | ingestion IoT simulée, séries temporelles, API, analytics/ML, observabilité |

## Les 14 phases communes

Chaque scénario déroule les mêmes phases. Les livrables deviennent progressivement les éléments du dossier final.

1. Orientation et constitution de l'équipe.
2. Découverte du problème et investigation.
3. Ingénierie des exigences.
4. État de l'art et comparaison de l'existant.
5. Pilotage Scrum et planification.
6. Architecture et décisions techniques.
7. Spécialisation GLSI / IADS / hybride.
8. Préparation du dépôt et de l'environnement.
9. Implémentation par incréments verticaux.
10. Tests, qualité et validation.
11. DevSecOps / MLOps et automatisation.
12. Conformité, sécurité des données et éco-conception.
13. Observabilité et exploitation.
14. Livraison, démonstration et soutenance.

## Comment travailler une phase

Pour chaque phase, l'équipe doit suivre la boucle ci-dessous :

1. **Comprendre :** lire l'objectif et les critères de sortie.
2. **Observer :** collecter les faits nécessaires ; distinguer faits, hypothèses et inconnues.
3. **Réaliser :** exécuter les étapes du scénario dans son dépôt.
4. **Adapter :** remplacer les exemples par les informations de son projet.
5. **Vérifier :** exécuter les contrôles et conserver les preuves.
6. **Décider :** consigner les arbitrages importants dans un ADR ou une décision d'équipe.
7. **Faire relire :** demander une revue à un autre membre ou à une autre équipe.

## Dossier de travail conseillé

Créer ces répertoires dès le début du projet :

```text
project/
├── README.md
├── docs/
│   ├── 01-discovery/
│   ├── 02-requirements/
│   ├── 03-state-of-art/
│   ├── 04-project-management/
│   ├── 05-architecture/
│   ├── 06-design-specialty/
│   ├── 07-implementation/
│   ├── 08-quality/
│   ├── 09-operations/
│   └── decisions/
├── src/
├── tests/
├── data/                 # données synthétiques/autorisées seulement
├── scripts/
└── .github/workflows/
```

## Règle de progression

Ne pas passer à la phase suivante uniquement parce que le temps est écoulé. Passer lorsque les critères de sortie sont satisfaits ou lorsque les écarts sont explicitement enregistrés avec un plan de remédiation.

- [Scénario A — CampusFlow (GLSI)](campusflow.md)
- [Scénario B — StudentPulse (IADS)](studentpulse.md)
- [Scénario C — GreenCampus (hybride)](greencampus.md)
