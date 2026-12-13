# 08 — Implémentation et intégration (AA3)

Transformer une conception en incréments verticaux, intégrés, testés et démontrables.

```mermaid
flowchart LR
 I[Issue + critères] --> B[Feature branch]
 B --> C[Code + tests]
 C --> P[Pull Request]
 P --> R[Review]
 R --> CI[CI checks]
 CI -->|pass| M[Merge]
 CI -->|fail| F[Correction]
 F --> P
 M --> D[Demo deployment]
```

## Outils
Git, GitHub Issues/PR, IDE, langage adapté à l'option, Docker/Podman, tests et linter.

## Guided practice
1. Créer une issue avec valeur métier et critères d'acceptation.
2. Créer une branche courte liée à l'issue.
3. Implémenter une verticale fonctionnelle minimale.
4. Ajouter tests unitaires et intégration.
5. Documenter configuration et démarrage.
6. Ouvrir une PR avec test plan.
7. Faire relire par un autre membre.
8. Corriger et fusionner après CI verte.

## Definition of Done
Critères acceptés, code relu, tests pertinents, contrôles qualité/sécurité, documentation actualisée, pipeline vert et démonstration reproductible.
