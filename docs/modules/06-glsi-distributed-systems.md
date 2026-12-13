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
