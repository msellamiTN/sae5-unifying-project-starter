# Standards d'ingénierie et boîte à outils

## Principes communs

- Architecture et code versionnés.
- Environnements reproductibles.
- Automatisation des contrôles.
- Sécurité intégrée dès la conception.
- Observabilité utile et proportionnée.
- Documentation maintenue avec le code.
- Mesure de la qualité et des coûts.
- Données synthétiques ou anonymisées dans les labs.

## Boîte à outils suggérée

| Domaine | Outils possibles | Usage pédagogique | Preuve |
|---|---|---|---|
| Gestion | GitHub Projects, Issues, Milestones | Backlog, sprint, risques | Board, historique |
| Versionning | Git, GitHub | Branches, commits, PR | Graphe Git, PR |
| Exigences | Markdown, CSV, PlantUML/Mermaid | Registre et traçabilité | IDs et liens |
| Diagrammes | Mermaid, draw.io, PlantUML | C4/UML, séquences, déploiement | Sources versionnées + export |
| Backend GLSI | Java/Spring Boot, Python/FastAPI, .NET | API et services | Tests et OpenAPI |
| Data IADS | Python, SQL, Pandas, Spark selon besoin | Ingestion et transformation | Pipeline reproductible |
| ML IADS | scikit-learn ou framework adapté | Baseline, entraînement, évaluation | Rapport expérimental |
| Stockage | PostgreSQL, stockage objet, format Parquet | Persistance adaptée | Schéma et tests |
| API | OpenAPI, Postman/Bruno | Contrats et tests | Spécification + collection |
| Tests | pytest, JUnit, Playwright, k6 | Unitaires, intégration, UI, charge | Rapports |
| Qualité | Ruff, ESLint, Checkstyle, SonarQube Community selon disponibilité | Lint, complexité, couverture | Rapport qualité |
| Sécurité | Gitleaks, Trivy, Dependabot, OWASP ZAP | Secrets, dépendances, image, DAST | Rapports et corrections |
| CI/CD | GitHub Actions | Build, tests, packaging, release | Workflow vert |
| Conteneurs | Docker/Podman | Environnement local | Compose et healthchecks |
| Observabilité | OpenTelemetry, Prometheus, Grafana, Loki | Logs, métriques, traces | Dashboard/runbook |
| MLOps | MLflow ou outil équivalent | Tracking et registre modèle | Expériences et versions |
| Documentation | MkDocs Material | Site pédagogique et docs projet | Site publié |

Ces outils sont des options, non une liste de technologies obligatoires. Le choix doit être motivé par le contexte, la compétence de l'équipe, les contraintes du commanditaire et les coûts.

## Qualité des exigences

Une exigence doit être claire, atomique, cohérente, réalisable, priorisée, traçable et vérifiable. Définir la charge, le jeu de données et le protocole avant d'écrire une exigence de performance.

## Architecture

Documenter au minimum :
- diagramme de contexte ;
- conteneurs ou composants ;
- déploiement ;
- flux de données ;
- séquence d'un scénario critique ;
- frontières de confiance et contrôles de sécurité ;
- ADR pour les décisions structurantes.

## API

- Contrats OpenAPI versionnés.
- Codes HTTP et erreurs documentés.
- Authentification et autorisation explicites.
- Validation des entrées.
- Pagination, timeouts et limites.
- Idempotence pour les commandes qui peuvent être rejouées.
- Tests de contrat et compatibilité.

## CI/CD minimum

1. formatage et lint ;
2. tests unitaires ;
3. tests d'intégration ;
4. vérification de dépendances et secrets ;
5. build reproductible ;
6. packaging ;
7. déploiement sur environnement de démonstration si autorisé ;
8. publication d'artefacts et rapports.

Ne pas confondre CI avec CD : l'intégration continue vérifie chaque changement ; la livraison/déploiement continu automatise la mise à disposition selon les règles de l'équipe.

## Sécurité

Threat modeling proportionné, moindre privilège, secrets hors dépôt, mises à jour de dépendances, validation des entrées, journalisation sans fuite de secrets ou données sensibles, sauvegardes et procédure d'incident.

## Données et IA

- Source, licence, droits et provenance consignés.
- Données personnelles minimisées et protégées.
- Split temporel ou par groupe lorsque le cas l'exige ; éviter le leakage.
- Baseline explicite.
- Métriques adaptées à la tâche et aux coûts d'erreurs.
- Reproductibilité (code, configuration, graine, versions, données autorisées).
- Model Card, limites, biais et surveillance.

## Éco-conception et FinOps

Mesurer plutôt qu'affirmer : volume stocké, ressources utilisées, durée/ fréquence des jobs, latence, taux d'utilisation, rétention des logs, taille des images et coût estimé. Réduire les calculs inutiles, la duplication et la rétention excessive. Les indicateurs dépendent du service et du contexte.
