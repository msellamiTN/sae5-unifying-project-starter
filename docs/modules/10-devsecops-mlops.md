# 10 — DevSecOps, CI/CD et MLOps (AA3, AA4, AA6)

```mermaid
flowchart LR
 PR[Pull Request] --> L[Lint]
 L --> U[Unit tests]
 U --> I[Integration tests]
 I --> S[Secret/dependency/security checks]
 S --> B[Build]
 B --> A[Artifact]
 A --> D[Demo deploy]
 D --> H[Smoke tests]
```

## Exemple GitHub Actions (Python)
```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install pytest ruff
      - run: ruff check .
      - run: pytest -q
```
Exemple pédagogique à adapter. En contexte sensible, épingler les actions sur des SHA vérifiés et verrouiller les dépendances.

## DevSecOps
Contrôler secrets, dépendances, code et images dès la PR. Définir sévérités, responsables, délais et dérogations documentées. Ne scanner que des systèmes autorisés.

## MLOps
Validation données → préparation → entraînement → évaluation → approbation → registre → déploiement → monitoring. La promotion dépend de critères documentés, pas du seul succès d'un job.

## Guided practice
Créer un workflow, observer un échec, corriger, joindre le rapport et expliquer les gates. Pour IADS, ajouter un contrôle de qualité de données et un gate d'évaluation de modèle.
