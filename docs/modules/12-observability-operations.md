# 12 — Observabilité, exploitation et FinOps

## Trois signaux
Logs : événements contextualisés. Metrics : mesures agrégées. Traces : parcours d'une requête entre composants.

```mermaid
flowchart LR
 APP[Services / jobs / inference] --> OTEL[OpenTelemetry]
 OTEL --> L[Logs]
 OTEL --> M[Metrics]
 OTEL --> T[Traces]
 L --> DASH[Dashboard]
 M --> DASH
 T --> DASH
 DASH --> A[Alert]
 A --> RUN[Runbook / action]
```

## Outils
OpenTelemetry, Prometheus, Grafana, Loki, Jaeger/Tempo. Pour un lab léger, logs structurés et métriques applicatives suffisent.

## Guided practice
1. Ajouter un health endpoint.
2. Émettre des logs structurés avec request ID.
3. Exposer une métrique métier et une métrique technique.
4. Instrumenter une trace si possible.
5. Créer un dashboard.
6. Simuler une panne contrôlée.
7. Créer une alerte et un runbook.

GLSI : disponibilité, latence, taux d'erreur, saturation, retries, files. IADS : latence d'inférence, erreurs, volumes, distributions d'entrées, fraîcheur, performance lorsque labels disponibles, version du modèle.

Runbook : symptôme, impact, diagnostic, commandes sûres, escalade, mitigation, rollback, communication et clôture.

FinOps : associer coût à environnement/fonction, durée, stockage, transfert et rétention. Mesurer les optimisations.
