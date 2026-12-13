# 06 — Parcours GLSI : architecture distribuée, API et résilience (AA4)

## Objectif

Concevoir et mettre en œuvre une architecture distribuée dont le découpage est justifié, avec contrats API, authentification, sécurité et résilience adaptées.

## Exemple de découpage

Pour Smart Campus, les frontières candidates peuvent être : identité/accès, dossier académique, catalogue de cours, reporting. Ce découpage n'est pas une prescription : valider les frontières par cohésion, règles métier, ownership des données et besoins de déploiement indépendant.

```mermaid
flowchart TB
  WEB[Web client] --> GW[API Gateway]
  GW --> ID[Identity adapter]
  GW --> AC[Academic service]
  GW --> CA[Catalog service]
  AC --> DB1[(Academic DB)]
  CA --> DB2[(Catalog DB)]
  AC --> BUS[Event broker]
  CA --> BUS
  OBS[OpenTelemetry Collector] -. telemetry .-> GW
  OBS -. telemetry .-> AC
  OBS -. telemetry .-> CA
```

## Concepts à maîtriser

- API REST : ressources, verbes HTTP, codes, pagination, validation.
- OpenAPI : contrat lisible et testable.
- Authentification : identité du principal.
- Autorisation : droit d'effectuer une action sur une ressource.
- Résilience : timeout, retry borné avec backoff, circuit breaker, bulkhead, idempotence.
- Cohérence : transaction locale, événement, outbox lorsque justifié.
- Observabilité : logs corrélés, métriques, traces distribuées.
- Sécurité : validation, moindre privilège, gestion de secrets, contrôle d'accès.

## Mini-exemple API

```http
GET /api/v1/students/{studentId}/summary
Authorization: Bearer <token>
Accept: application/json
```

Exemple de réponse illustrative :

```json
{
  "studentId": "STU-DEMO-001",
  "period": "2026-S1",
  "creditsValidated": 24,
  "sourceVersion": "demo-1"
}
```

Utiliser uniquement des identifiants synthétiques dans les labs.

## Tests GLSI

- tests unitaires des règles métier ;
- tests API (contrats, validation, erreurs) ;
- tests de contrat entre producteurs/consommateurs ;
- tests d'intégration avec dépendances ;
- tests de résilience : timeout, indisponibilité, doublons ;
- test de charge avec profil documenté ;
- tests sécurité : accès horizontal/vertical, injection, mauvaise configuration.

## Lab recommandé

Créer deux services simples, exposer un contrat OpenAPI, sécuriser un endpoint, injecter une panne du service dépendant, vérifier le comportement, collecter logs/traces et documenter les limites.


## Exemple fil rouge GLSI — orchestration, tools et résilience

Les applications Agentic AI sont des systèmes distribués : UI, API, orchestrateur, fournisseur LLM, bases, services métier et outils peuvent échouer indépendamment.

### Cas CampusFlow : séquence contrôlée

~~~mermaid
sequenceDiagram
  actor User
  participant API
  participant Agent as Orchestrator
  participant Policy as Tool Gateway / Policy
  participant Rooms as Room API
  User->>API: Demande de salle
  API->>Agent: Requête + identité authentifiée
  Agent->>Policy: search_rooms(args)
  Policy->>Policy: Vérifier rôle, scope, schéma
  Policy->>Rooms: Recherche autorisée
  Rooms-->>Agent: Créneaux disponibles
  Agent-->>User: Proposition + demande de confirmation
  User->>API: Confirmation explicite
  API->>Policy: confirm_booking(approval_token)
  Policy->>Policy: Vérifier approbation liée à la demande
  Policy->>Rooms: Créer réservation
  Rooms-->>User: Réservation confirmée
~~~

### Concepts distribués à mettre en pratique

- Timeout borné pour le fournisseur LLM et chaque tool.
- Retry uniquement sur opérations idempotentes ou protégées contre les doublons.
- Clé d'idempotence pour éviter deux réservations lors d'une répétition.
- Corrélation entre requête, exécution d'agent, appel tool et audit.
- Files et tâches asynchrones avec statut explicite si un traitement est long.
- Isolation des tenants et propagation sûre de l'identité.
- Mode dégradé : refuser proprement si l'autorisation ou le contrôle de sécurité est indisponible.

**Activité GLSI :** simuler timeout du LLM, indisponibilité du service métier, réponse dupliquée et refus du Policy Engine. Démontrer que les retries ne créent pas de double mutation.

**Livrable :** contrats OpenAPI, diagrammes de séquence, politique de timeout/retry, tests de résilience et modèle d'identité inter-services.
