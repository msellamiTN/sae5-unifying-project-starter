# LAB 04 — GitHub Actions, tests et quality gates

**Objectif :** automatiser les vérifications à chaque PR. **Durée :** 2 h.

## Prérequis et outils
Dépôt applicatif avec tests locaux sans secrets, Git, GitHub Actions, pytest/JUnit, linter, Gitleaks/secret scanning, Trivy selon stack.

## Exemple workflow Python
```yaml
name: application-ci
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  verify:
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
Pour un contexte sensible, épingler les actions sur SHA et verrouiller les dépendances.

## Étapes
1. Créer une branche feature.
2. Ajouter un test qui échoue avant correction.
3. Corriger le code.
4. Ouvrir une PR.
5. Observer le workflow et télécharger les rapports.
6. Provoquer un échec contrôlé dans une branche de test.
7. Corriger et obtenir le pipeline vert.
8. Expliquer les quality gates.

## Captures obligatoires
PR et checks, détail des jobs, résumé tests, rapport sécurité si disponible. Associer chaque capture au commit concerné.

## Critères
Pipeline déclenché sur PR, tests bloquants, permissions minimales, aucun secret commité, échec diagnostiqué et correction prouvée.
