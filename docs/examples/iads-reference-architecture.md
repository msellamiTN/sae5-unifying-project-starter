# Architecture de référence — IADS

Architecture illustrative pour un pipeline data/ML supervisé.

```mermaid
flowchart LR
 SRC[Sources autorisées] --> ING[Ingestion]
 ING --> RAW[(Raw zone)]
 RAW --> QC[Qualité]
 QC --> CUR[(Curated zone)]
 CUR --> FE[Features]
 FE --> TRAIN[Training]
 TRAIN --> EVAL[Evaluation vs baseline]
 EVAL --> REG[Model registry]
 REG --> SERV[Inference API]
 SERV --> OBS[Performance / drift]
 OBS --> DEC{Investigation}
 DEC -->|Approved retraining| TRAIN
 DEC -->|Maintain / rollback| REG
```

## Choix à documenter
Batch/streaming, formats, partitionnement, contrôles qualité, split expérimental, métriques, promotion du modèle, monitoring, labels disponibles, intervention humaine et usages interdits.

Conserver la source Mermaid et l'export SVG. Un signal de drift déclenche une investigation définie, pas automatiquement un réentraînement.
