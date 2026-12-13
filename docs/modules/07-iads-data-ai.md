# 07 — Parcours IADS : données, IA et MLOps (AA5, AA6)

Construire une chaîne de données traçable, définir un problème ML, établir une baseline, évaluer un modèle avec un protocole sans fuite, puis exposer une inférence supervisée.

## Outils
Python 3.12, Pandas, scikit-learn, pytest, FastAPI, Docker. MLflow est recommandé pour le suivi d'expériences. Choisir Spark seulement si les volumes le justifient.

## Architecture
```mermaid
flowchart LR
 S[Sources autorisées] --> I[Ingestion]
 I --> R[(Raw)]
 R --> Q[Data Quality]
 Q --> C[(Curated)]
 C --> F[Features]
 F --> T[Training]
 T --> E[Evaluation vs baseline]
 E -->|approved| M[Model Registry]
 M --> API[Inference API]
 API --> O[Monitoring]
 O -->|investigation| T
```

## Étapes
1. Documenter provenance, propriétaire, licence, schéma, sensibilité et rétention.
2. Profiler valeurs manquantes, doublons, distributions et incohérences.
3. Définir unité d'observation, cible, horizon, usage et coûts d'erreurs.
4. Construire un split adapté, temporel ou par groupe si nécessaire.
5. Mesurer une baseline avant tout modèle candidat.
6. Choisir les métriques avant comparaison.
7. Analyser erreurs, variabilité et sous-groupes pertinents.
8. Versionner code, configuration, versions et artefacts autorisés.
9. Déployer une API d'inférence avec validation des entrées.
10. Surveiller latence, erreurs, volumes, distributions et qualité lorsque les labels sont disponibles.

## Exemple
Cas synthétique : classification d'un besoin potentiel d'accompagnement étudiant, avec revue humaine obligatoire. Comparer DummyClassifier à un modèle simple. Ne pas automatiser de décision académique et ne pas utiliser de données personnelles réelles dans le TP.

## Preuves attendues
Fiche dataset, script reproductible, baseline, rapport d'évaluation, analyse d'erreurs, Model Card, tests API et procédure de rollback.

## Limites
Un score de drift n'est pas une preuve de baisse d'utilité. Un score élevé ne démontre pas une causalité. La validité dépend du protocole, de la population et de l'usage réel.


## Exemple fil rouge IADS — données, RAG et évaluation des agents

Un agent qui produit une réponse plausible n'est pas nécessairement correct. L'équipe doit mesurer la qualité des données, des récupérations documentaires et des réponses générées.

### StudentPulse : chaîne de preuve

~~~mermaid
flowchart LR
  SRC[Sources académiques autorisées] --> ACL[Filtrage d'accès]
  ACL --> ING[Ingestion / validation]
  ING --> IDX[Index documentaire]
  Q[Question conseiller] --> RET[Retriever]
  IDX --> RET
  RET --> EV[Evidence set]
  EV --> AG[Briefing Agent]
  AG --> OUT[Synthèse + citations + limites]
  OUT --> HUMAN[Validation conseiller]
~~~

### Évaluation à séparer

- **Données :** complétude, validité, fraîcheur, doublons, provenance.
- **Récupération :** recall@k, précision des passages, respect des ACL.
- **Génération :** fidélité aux sources, exactitude des citations, pertinence, abstention.
- **Système :** latence, coût, taux d'erreur et stabilité.
- **Sécurité :** fuite inter-cohortes, injection dans documents, extraction de données sensibles.

Comparer une baseline sans LLM (requêtes SQL + modèle de rapport) avec RAG et agent orchestré. Utiliser un jeu d'évaluation versionné, des questions attendues et des sources de référence. Ne pas faire passer une évaluation subjective unique pour une preuve de fiabilité.

**Activité IADS :** créer un jeu de 20 questions synthétiques, annoter les sources attendues, mesurer la récupération, évaluer les citations et tester l'abstention en absence de preuve.

**Livrable :** fiche dataset, pipeline reproductible, rapport d'évaluation, exemples d'erreurs, Model Card ou fiche système et politique de conservation des traces.
