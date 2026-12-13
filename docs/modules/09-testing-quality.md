# 09 — Stratégie de tests et qualité (AA3)

| Niveau | Question | Exemple |
|---|---|---|
| Unitaire | Une règle isolée fonctionne-t-elle ? | Calcul métier |
| Intégration | Les composants collaborent-ils ? | API + base |
| Contrat | Les interfaces restent-elles compatibles ? | OpenAPI/schema |
| End-to-end | Le parcours complet fonctionne-t-il ? | Connexion et consultation |
| Performance | Le profil de charge est-il respecté ? | k6 |
| Sécurité | Les accès interdits sont-ils bloqués ? | test RBAC |
| Data quality | Les données respectent-elles les règles ? | unicité, nulls |
| ML evaluation | Le protocole mesure-t-il la généralisation ? | holdout |

## Outils
pytest/JUnit, Playwright, k6, Postman/Bruno, Ruff/ESLint, SonarQube Community si disponible, Trivy et Gitleaks.

## Guided practice
1. Relier chaque test à un ID d'exigence.
2. Écrire un test nominal et deux cas négatifs.
3. Exécuter les tests localement.
4. Ajouter l'exécution dans la CI.
5. Simuler un échec contrôlé.
6. Lire le rapport, diagnostiquer et corriger.
7. Documenter les limites de couverture.

Contextualiser couverture, défauts, latence p95/p99, taux d'erreur, vulnérabilités, qualité des données et métriques ML. Toujours préciser environnement, version, échantillon et protocole. La couverture seule ne prouve pas la qualité.
