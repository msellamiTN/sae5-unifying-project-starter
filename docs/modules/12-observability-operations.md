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


## Exemple fil rouge — observabilité d'une application Agentic AI

Une trace doit permettre de reconstruire le parcours sans enregistrer inutilement le contenu sensible des prompts ou des documents.

~~~mermaid
flowchart LR
  R[Request ID] --> O[Orchestration span]
  O --> M[Model call span]
  O --> T[Tool call span]
  T --> P[Policy decision]
  T --> S[Service response]
  O --> F[Final outcome]
  P --> AU[Audit event]
~~~

### Indicateurs à suivre

- **Système :** latence par étape, disponibilité, erreurs, saturation et retries.
- **Agent :** nombre d'étapes, boucles interrompues, taux d'abstention, appels tools par tâche.
- **Sécurité :** refus policy, tentatives hors allowlist, erreurs d'authentification, approbations en attente.
- **Qualité :** réussite tâche, fidélité aux sources, taux de citations valides, taux d'anomalies pertinentes.
- **Coût :** tokens, coût estimé par tâche, appels modèles, temps CPU et stockage.

### Alertes propres aux scénarios

- CampusFlow : hausse des réservations refusées, doublons détectés ou approbations expirées.
- StudentPulse : échec du filtrage ACL, citations non résolues ou données trop anciennes.
- GreenCampus : hausse des capteurs manquants, dérive des alertes ou propositions répétitives.

**Activité :** instrumenter une requête de bout en bout, créer un dashboard avec indicateurs techniques et métier, puis simuler une tentative d'accès refusée et vérifier que l'audit ne révèle pas les données confidentielles.

**Règle de confidentialité :** ne pas journaliser par défaut les prompts complets, tokens, secrets, dossiers personnels ou documents sources. Utiliser des identifiants de corrélation et des métadonnées minimisées.
