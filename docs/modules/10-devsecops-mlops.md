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


## Exemple fil rouge — pipeline AgentSecOps pour les trois projets

Le pipeline vérifie le code classique, mais aussi les artefacts et configurations propres aux agents : prompts versionnés, catalogues de tools, permissions, jeux d'évaluation et modèles.

~~~mermaid
flowchart TD
  PR[Pull Request] --> L[Lint + tests unitaires]
  L --> D[Dependency / secret scan]
  D --> C[Code + container scan]
  C --> P[Policy & tool-catalog validation]
  P --> A[Adversarial evaluation]
  A --> E[LLM quality / regression gate]
  E --> B[Build signed artifact]
  B --> ST[Staging deployment]
  ST --> SM[Smoke + authorization tests]
  SM --> AP[Manual approval]
  AP --> PROD[Controlled release]
~~~

### Gates concrets par scénario

- **CampusFlow :** bloquer le merge si un tool de mutation est ajouté sans policy, test de rôle et mécanisme d'approbation.
- **StudentPulse :** bloquer si le filtrage ACL avant récupération n'est pas testé, ou si les tests détectent une fuite inter-cohortes.
- **GreenCampus :** bloquer si le catalogue expose un tool d'actionneur dans le périmètre MVP, ou si les tests d'approbation échouent.

### Sécuriser la chaîne

- permissions minimales du workflow CI ;
- secrets dans un gestionnaire dédié, jamais dans le dépôt ou les prompts ;
- dépendances verrouillées et actions CI épinglées sur des versions/SHA vérifiés ;
- SBOM et scan d'images si conteneurs ;
- artefacts versionnés et traçabilité commit → build → déploiement ;
- séparation environnements et approbation de production ;
- procédure de rollback et révocation des credentials.

**Activité :** créer un workflow CI, injecter volontairement une policy invalide et vérifier le blocage. Ajouter un test de non-régression adversarial au pipeline. Pour les modèles, séparer le gate de qualité du gate de sécurité.
