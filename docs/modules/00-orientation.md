# 00 — Orientation du projet fédérateur

## Pourquoi ce capstone ?

Le projet fédérateur est une situation intégratrice : les étudiants mobilisent les acquis antérieurs et les ressources de S5 pour analyser un problème ouvert, concevoir une solution complète, la réaliser et la valider, puis piloter et défendre le projet.

## Organisation

- Équipe : quatre étudiants de la même option.
- Régime : projet, contrôle continu.
- Charge indicative de la fiche : 105 h, dont 45 h projet et 60 h travail personnel.
- Durée pédagogique : 15 semaines.
- Jalons : semaines 3, 6, 10 et 15.
- Options : GLSI ou IADS.

## Acquis d'apprentissage

- AA1 : analyser un problème ouvert.
- AA2 : concevoir une solution et défendre les arbitrages.
- AA3 : réaliser et valider la solution.
- AA4 : GLSI — architecture distribuée résiliente et sécurisée.
- AA5 : IADS — développer et évaluer un modèle d'IA.
- AA6 : IADS — déployer et superviser le modèle.
- AA7 : piloter le projet et communiquer.

## Ce que signifie « qualité industrielle »

Cela ne signifie pas construire un système à l'échelle d'une grande entreprise. Cela signifie adopter des pratiques professionnelles adaptées au périmètre : exigences vérifiables, architecture documentée, code relu, tests automatisés, sécurité proportionnée, exploitation préparée, limites déclarées et livraison reproductible.

## Premier exercice

En 90 secondes, expliquez :
1. le problème auquel votre équipe veut répondre ;
2. les utilisateurs affectés ;
3. la conséquence observable du problème ;
4. les preuves dont vous disposez ;
5. ce que vous ignorez encore.

Ne présentez pas encore la pile technologique.


## Fil rouge du cours — trois applications Agentic AI

Les modules alimentent trois projets développés tout au long du semestre.

| Projet | Problème métier | Agents principaux | Garde-fou essentiel |
|---|---|---|---|
| **CampusFlow** (GLSI) | Rechercher et réserver une salle | Intake, Availability, Booking | Confirmation explicite avant réservation |
| **StudentPulse** (IADS) | Préparer une synthèse académique sourcée | Data Quality, Analytics, Evidence/RAG, Briefing | Accès au périmètre autorisé et validation humaine |
| **GreenCampus** (GLSI + IADS) | Détecter des anomalies énergétiques et proposer des actions | Telemetry, Anomaly, Investigation, Action Planner | Aucune commande physique exécutée par l'agent |

À chaque module, les équipes travaillent sur leur scénario attribué et observent les deux autres pour comparer les choix d'ingénierie. Les trois projets suivent la même démarche, mais leurs données, risques, critères de réussite et architectures diffèrent.

**Règle commune :** le LLM interprète et propose ; les composants déterministes vérifient les droits et les règles métier ; les outils n'exécutent que les opérations autorisées ; une validation humaine est exigée pour toute action à impact.

Parcours : [Scénarios complets](../scenarios/index.md) · [Méthode Agentic Engineering](../agentic-engineering/index.md) · [Sécurité AgentSecOps](../agentic-engineering/security-devsecops.md) · [Code de démarrage](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic).
