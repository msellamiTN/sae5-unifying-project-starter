# Roadmap pédagogique — 15 semaines

## Vue d'ensemble

| Semaine | Phase | Objectif | Preuve / livrable | AA |
|---:|---|---|---|---|
| 1 | Découverte | Comprendre le problème, les acteurs et le contexte | Problem statement v0 | AA1 |
| 2 | Cadrage | Valider sujet, périmètre, accès et faisabilité | Project charter validée | AA1, AA7 |
| 3 | Jalon 1 | Exigences, hypothèses, contraintes et état de l'art | Dossier d'analyse comparatif | AA1 |
| 4 | Architecture | Identifier drivers, attributs qualité et scénarios | Architecture drivers | AA2 |
| 5 | Alternatives | Comparer au moins deux architectures | Matrice multicritère et ADR | AA2 |
| 6 | Jalon 2 | Défendre la conception et la conformité | Dossier de conception | AA2 |
| 7 | Préparation | Backlog technique, environnements et stratégie de tests | Sprint plan, Definition of Done | AA7, AA3 |
| 8 | Réalisation | Premier incrément vertical | Démo end-to-end minimale | AA3 + option |
| 9 | Intégration | Contrats, données, sécurité et automatisation | Pipeline et tests d'intégration | AA3 + option |
| 10 | Jalon 3 | Revue de sprint avec démonstration | Démo, métriques, risques et plan d'action | AA3–AA7 |
| 11 | Durcissement | Résilience GLSI ou expérimentation/évaluation IADS | Résultats reproductibles | AA4 ou AA5 |
| 12 | Validation | Tests performance/sécurité ou robustesse/modèle | Rapport de validation | AA3–AA6 |
| 13 | Exploitation | Déploiement, observabilité et procédures | Runbook, dashboards, alertes | AA4 ou AA6 |
| 14 | Pré-livraison | Conformité, éco-conception, documentation | Release candidate | AA2, AA3, AA6 |
| 15 | Jalon 4 | Livraison, rapport et soutenance | Version finale, rapport, défense | AA1–AA7 |

Les modules S5 sont mobilisés en parallèle et à partir de la semaine 8. Le calendrier est un séquencement pédagogique ; les équipes adaptent les sprints à leurs sujets et aux dépendances réelles.

## Jalon 1 — Semaine 3 : investigation

Critères de sortie :
- problème exprimé sans présupposer la solution ;
- parties prenantes et besoins identifiés ;
- exigences identifiées, priorisées et vérifiables ;
- hypothèses et contraintes explicites ;
- au moins cinq solutions existantes comparées sur des critères homogènes ;
- premiers risques et périmètre.

## Jalon 2 — Semaine 6 : conception

Critères de sortie :
- au moins deux alternatives d'architecture ;
- attributs qualité et scénarios de qualité ;
- matrice de décision avec critères, poids et justification ;
- diagrammes de contexte, composants et déploiement ;
- sécurité, données personnelles, licences et impact environnemental intégrés ;
- ADR expliquant la décision et les conséquences.

## Jalon 3 — Semaine 10 : revue intermédiaire

Démontrer un incrément fonctionnel. Présenter le backlog, l'état du pipeline, les tests automatisés, les risques, les écarts et les décisions prises. La démonstration doit s'appuyer sur une version reproductible.

## Jalon 4 — Semaine 15 : livraison

La livraison comprend le dépôt Git, une version identifiable, instructions de démarrage, pipeline vert ou écarts explicités, rapport de tests, dossier d'architecture, documentation d'exploitation, rapport final et présentation.

## Cadence Scrum recommandée

- Sprints de 1 à 2 semaines selon l'organisation du groupe.
- Daily Scrum courte, au moins lors des périodes d'intégration active.
- Sprint Planning avec objectif et capacité réaliste.
- Review avec démonstration d'un incrément.
- Retrospective avec une action d'amélioration vérifiable.
- Backlog affiné en continu avec critères d'acceptation.

## Gates de validation

```mermaid
flowchart TD
  G0[Go sujet et commanditaire] --> G1{Jalon 1 : problème démontré ?}
  G1 -->|Non| R1[Réviser investigation]
  R1 --> G1
  G1 -->|Oui| G2{Jalon 2 : conception justifiée ?}
  G2 -->|Non| R2[Réviser alternatives / ADR]
  R2 --> G2
  G2 -->|Oui| G3{Jalon 3 : incrément testé ?}
  G3 -->|Non| R3[Réduire le scope / corriger]
  R3 --> G3
  G3 -->|Oui| G4{Jalon 4 : preuves complètes ?}
  G4 -->|Non| R4[Plan de remédiation]
  R4 --> G4
  G4 -->|Oui| DONE[Livraison et soutenance]
```
