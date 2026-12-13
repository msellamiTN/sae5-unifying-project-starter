# LAB 06 — IADS : data pipeline, baseline et model serving

**Objectif :** créer un pipeline reproductible, comparer baseline et modèle, servir une inférence. **Durée :** 3 h.

## Outils
Python, Pandas, scikit-learn, pytest, MLflow optionnel, FastAPI, Docker.

## Étapes
1. Décrire le dataset synthétique, champs et provenance.
2. Valider schéma, types, manquants et doublons.
3. Définir cible, unité, horizon et usage.
4. Construire un split adapté sans leakage.
5. Évaluer une baseline.
6. Évaluer un modèle candidat avec métriques pré-définies.
7. Analyser erreurs et sous-groupes pertinents.
8. Versionner code/configuration/artefact.
9. Exposer une API avec validation d'entrée.
10. Mesurer latence, erreurs et distributions.

## Pipeline
```mermaid
flowchart LR
 D[Dataset documenté] --> V[Validation]
 V --> S[Split]
 S --> B[Baseline]
 S --> M[Modèle candidat]
 B --> E[Comparaison]
 M --> E
 E -->|Critères atteints| REG[Version approuvée]
 E -->|Échec| EXP[Analyse]
 REG --> API[Inference API]
 API --> MON[Monitoring]
```

## Livrables
Fiche dataset, scripts reproductibles, baseline, rapport d'évaluation, analyse d'erreurs, Model Card, tests API, stratégie rollback.

## Critères
Aucune fuite de cible, baseline claire, métriques adaptées au coût des erreurs, protocole reproductible, limites explicites. Une métrique isolée ne prouve pas la validité du modèle.
