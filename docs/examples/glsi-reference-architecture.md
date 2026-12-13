# Architecture de référence — GLSI

Architecture illustrative, non imposée. Justifier le besoin de distribution avant de retenir des microservices.

```mermaid
flowchart TB
 U[Utilisateur] --> WEB[Web frontend]
 WEB --> GW[API Gateway / BFF]
 GW --> AUTH[Identity Provider]
 GW --> S1[Academic Service]
 GW --> S2[Catalog Service]
 GW --> S3[Reporting Service]
 S1 --> DB1[(Academic DB)]
 S2 --> DB2[(Catalog DB)]
 S3 --> MART[(Read Model)]
 S1 --> BUS[Event Bus]
 S2 --> BUS
 BUS --> S3
 GW -.-> OTEL[OpenTelemetry]
 S1 -.-> OTEL
 S2 -.-> OTEL
 S3 -.-> OTEL
```

## Décisions à défendre
Frontières métier, ownership des données, flux sync/async, cohérence éventuelle, sécurité interservices, observabilité, coût opérationnel et stratégie de déploiement.

Exporter Mermaid en SVG ou redessiner dans draw.io. Conserver la source versionnée et vérifier l'alignement avec le système livré.
