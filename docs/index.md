# Unifying Capstone Project

## ECUE U5.4.1 — Projet fédérateur | SAÉ 5 | S5 GLSI & IADS

**Concevoir, construire, sécuriser et exploiter une application Agentic AI complète.** Ce cours est orienté projets : trois applications multi-agents sont résolues pas à pas à travers toutes les phases d'ingénierie.

<div class="grid cards" markdown>

- :material-calendar-check: **A — CampusFlow Agent**

  Assistant multi-agent de réservation : intention, recherche, règles métier, confirmation et sécurité des tools.

  [Réaliser le projet](scenarios/campusflow.md)

- :material-chart-box: **B — StudentPulse Agent**

  Agents d'analyse, de recherche documentaire et de préparation de synthèses sourcées avec validation humaine.

  [Réaliser le projet](scenarios/studentpulse.md)

- :material-leaf: **C — GreenCampus EnergyOps**

  Agents de surveillance, détection d'anomalies, investigation et proposition d'actions sous contrôle opérateur.

  [Réaliser le projet](scenarios/greencampus.md)

- :material-shield-lock: **AgentSecOps**

  Sécurité by design, tool gateway, policy engine, tests adversariaux, CI/CD et observabilité.

  [Étudier le référentiel](agentic-engineering/security-devsecops.md)

</div>

## Un cours orienté réalisation

Chaque scénario comprend les 14 phases du projet : découverte, exigences, état de l'art, Scrum, architecture multi-agent, conception des tools, environnement, implémentation, tests, sécurité, CI/CD, conformité, observabilité et soutenance.

Les étudiants suivent les étapes dans leur propre dépôt, exécutent les exemples, produisent les livrables et adaptent les décisions à leur sujet. Les diagrammes Mermaid, les architectures SVG, les contrats d'outils, les exemples de code et les tests servent de support à la réalisation.

## La règle de sécurité fondamentale

> Le modèle propose. L'orchestrateur contrôle le flux. Le Tool Gateway et le Policy Engine décident. Les APIs métier exécutent avec des privilèges minimaux. L'humain approuve les actions à impact.

## Commencer

- [Méthode Agentic AI commune](agentic-engineering/index.md)
- [Catalogue des trois projets](scenarios/index.md)
- [Évaluation et observabilité](agentic-engineering/evaluation-observability.md)
- [Starters exécutables des trois projets](https://github.com/msellamiTN/sae5-unifying-project-starter/blob/main/examples/agentic/README.md)
- [Roadmap 15 semaines](roadmap.md)
- [Guide étudiant](student-handbook.md)
- [Évaluation](assessment.md)

## Boucle d'ingénierie

```mermaid
flowchart LR
  A[Besoin et risques] --> B[Exigences agentiques]
  B --> C[Architecture / trust boundaries]
  C --> D[Agents + tools + policies]
  D --> E[Implémentation]
  E --> F[Tests + red team]
  F --> G[AgentSecOps CI/CD]
  G --> H[Observabilité et exploitation]
  H --> I[Livraison et soutenance]
  F -->|défaut| D
  H -->|incident| C
```

## Pédagogie

Aucun agent n'est ajouté sans valeur métier démontrée. Aucun tool n'est exposé sans contrat, scope et test. Aucune action critique n'est exécutée sur la seule base d'une sortie de modèle. Chaque décision doit être vérifiable et défendable.
