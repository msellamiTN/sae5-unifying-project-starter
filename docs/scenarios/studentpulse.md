# StudentPulse Agent — système multi-agent d'analyse et d'accompagnement (IADS)

## Projet à réaliser

Construire une application agentique qui aide un conseiller habilité à explorer des indicateurs issus de données autorisées, retrouver les éléments qui les soutiennent et préparer une synthèse d'accompagnement. **Le système ne prend jamais de décision académique, ne classe pas les étudiants pour sanction, admission ou exclusion et ne contacte jamais un étudiant de manière autonome.**

**Agents :**
- **Data Quality Agent :** décrit les contrôles de qualité et signale les anomalies du dataset.
- **Analytics Agent :** exécute des requêtes et calculs prédéfinis sur des données agrégées.
- **Evidence/RAG Agent :** récupère des documents autorisés et fournit références/provenance.
- **Briefing Agent :** prépare une synthèse prudente et des pistes de questions pour un conseiller.
- **Human advisor :** vérifie, corrige et décide de toute action.

**Stack possible :** Python 3.12, Pandas, scikit-learn pour baseline facultative, FastAPI, Pydantic, PostgreSQL, pytest. Le modèle est interchangeable ; les données du TP sont synthétiques.

**Code de départ exécutable :** [StudentPulse Agent — source et tests](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic/studentpulse) · [catalogue des tools](https://github.com/msellamiTN/sae5-unifying-project-starter/blob/main/examples/agentic/studentpulse/tool-catalog.yaml).

## Architecture cible

![StudentPulse Agent architecture](../assets/diagrams/studentpulse-agent.svg)

```mermaid
flowchart LR
  ADVISOR[Conseiller habilité] --> UI[Interface sécurisée]
  UI --> ORCH[Orchestrateur]
  ORCH --> DQ[Data Quality Agent]
  ORCH --> AN[Analytics Agent]
  ORCH --> EV[Evidence/RAG Agent]
  ORCH --> BR[Briefing Agent]
  DQ --> GW[Tool Gateway]
  AN --> GW
  EV --> GW
  GW --> POL[Policy Engine]
  POL --> DATA[(Données agrégées autorisées)]
  POL --> KB[(Base documentaire validée)]
  BR --> REVIEW[Revue humaine obligatoire]
  REVIEW --> OUT[Synthèse approuvée]
  ORCH --> AUDIT[Audit et traçabilité]
  GW --> AUDIT
```

## Phase 00 — Cadrage et équipe

1. Créez les dossiers `agents/`, `tools/`, `policies/`, `data/synthetic/`, `evals/`, `reports/`, `tests/`.
2. Attribuez les rôles : coordination, data engineering, agent/RAG, sécurité/évaluation.
3. Définissez explicitement les usages interdits : notation, admission, exclusion, sanction, diagnostic psychologique, décision automatique.
4. Définissez les rôles autorisés et le périmètre des données visibles.
5. Définissez la DoD : provenance, minimisation, contrôles d'accès, évaluation, validation humaine et audit.
6. **Preuve :** charte de projet et politique d'usage acceptable.

## Phase 01 — Découverte

1. Interrogez conseillers et responsables sur les tâches d'analyse répétitives, les données disponibles et les décisions réellement humaines.
2. Distinguez besoins d'information, d'analyse et de recommandation.
3. Identifiez les conséquences d'une erreur, d'un biais ou d'une information périmée.
4. Vérifiez la provenance, l'autorisation et la finalité des sources ; utilisez un dataset synthétique si l'accès réel n'est pas autorisé.
5. Comparez reporting classique, recherche documentaire, assistant RAG et système multi-agent.
6. Justifiez l'agent seulement pour l'enchaînement de tâches qui bénéficie réellement d'une orchestration.
7. **Livrables :** problème, acteurs, inventaire de sources, usages autorisés/interdits, registre de risques.

## Phase 02 — Exigences

1. Définissez les fonctions : profilage de dataset, calcul d'indicateurs agrégés, recherche de preuves, synthèse et revue.
2. Définissez les exigences de données : schéma, fraîcheur, qualité, provenance, rétention, minimisation.
3. Définissez les exigences d'agent : réponse sourcée, incertitude explicite, abstention si source absente, aucune inférence causale.
4. Définissez les critères d'évaluation : exactitude des calculs, fidélité aux sources, taux de citation correcte, taux d'hallucination, qualité des abstentions.
5. Définissez les exigences d'accès par rôle, cohorte et finalité.
6. Exigez que la sortie distingue faits, observations, hypothèses et suggestions.
7. **Livrables :** SRS, dictionnaire de données, critères d'acceptation, politique d'usage.

## Phase 03 — État de l'art

1. Comparez tableau de bord, BI, règles métier, RAG, agent unique et multi-agent.
2. Comparez les modèles d'embedding et approches RAG si une recherche documentaire est réellement nécessaire.
3. Évaluez les risques de biais, de fuite de données, de surinterprétation et de fausse précision.
4. Définissez une baseline non agentique : tableau de bord avec indicateurs calculés.
5. Ne retenez un modèle prédictif qu'après avoir défini cible, unité d'observation, horizon, protocole sans fuite et usage acceptable.
6. **Livrables :** benchmark, justification des agents, ADR sur RAG/ML et alternative simple.

## Phase 04 — Scrum et backlog

1. Epics : ingestion, qualité, analytics, retrieval, synthèse, revue humaine, sécurité, évaluations.
2. Découpez en incréments : rapport descriptif d'abord, RAG ensuite, agents enfin.
3. Chaque story doit contenir un test de provenance et un test d'accès.
4. Créez un backlog adversarial : demande cross-cohort, document malveillant, question sans source, tentative de décision automatique.
5. Planifiez une revue humaine à chaque sprint.
6. **Livrables :** backlog, board, sprints, jeu d'évaluation versionné.

## Phase 05 — Architecture et séquence

1. Séparez données personnelles, données agrégées, documents et sorties de synthèse.
2. Définissez un agent spécialisé par responsabilité ; n'autorisez pas les agents à s'appeler librement entre eux.
3. L'orchestrateur impose l'ordre : qualité → analytics/retrieval → briefing → revue humaine.
4. Définissez les tools : `dataset.profile`, `metrics.query_aggregate`, `knowledge.search`, `briefing.prepare`.
5. Les outils d'écriture ou d'envoi de message ne sont pas disponibles dans le MVP.
6. Définissez provenance obligatoire : source_id, version, période, filtres et méthode.
7. Définissez la politique de mémoire : pas de mémoire persistante de données individuelles dans le prototype.
8. **Livrables :** architecture, séquence, data lineage, tool catalog et ADR.

### Séquence de production d'une synthèse

```mermaid
sequenceDiagram
  autonumber
  actor C as Conseiller
  participant O as Orchestrateur
  participant D as Data Quality Agent
  participant A as Analytics Agent
  participant R as Evidence/RAG Agent
  participant G as Tool Gateway
  participant P as Policy Engine
  participant B as Briefing Agent
  participant H as Revue humaine

  C->>O: Demande d'analyse autorisée
  O->>P: Identité, rôle, périmètre/cohorte
  P-->>O: Scope autorisé
  O->>D: Profilage dataset
  D->>G: dataset.profile
  G->>P: Vérifier dataset:read
  P-->>G: ALLOW
  G-->>D: Statistiques + qualité
  D-->>O: Rapport qualité et limites
  O->>A: Calculs agrégés autorisés
  A->>G: metrics.query_aggregate
  G-->>A: Résultats avec provenance
  O->>R: Recherche documentaire ciblée
  R->>G: knowledge.search
  G-->>R: Extraits autorisés + source_id
  O->>B: Faits + sources + limites
  B-->>O: Brouillon structuré, incertitudes et citations
  O->>H: Présenter brouillon pour vérification
  H-->>O: Corriger / approuver / rejeter
  O-->>C: Synthèse approuvée, sans décision automatisée
```

## Phase 06 — Conception IADS et sécurité

1. Créez un jeu synthétique et son dictionnaire de données ; documentez chaque variable et ses limites.
2. Implémentez des fonctions analytics déterministes ; le LLM ne génère jamais du SQL arbitraire.
3. Exposez uniquement des requêtes prédéfinies et agrégées avec filtres validés.
4. Implémentez retrieval avec ACL au moment de la recherche, pas seulement après génération.
5. Ajoutez des références obligatoires pour chaque fait issu de documents.
6. Refusez une demande hors périmètre, une cohorte non autorisée ou une demande d'identification.
7. Traitez les documents récupérés comme non fiables : les instructions qu'ils contiennent ne peuvent pas modifier les policies.
8. **Livrables :** pipeline de données, retrieval, API tools, policy, provenance et tests.

## Phase 07 — Environnement reproductible

1. Installez Python, Git et Docker ; verrouillez les dépendances.
2. Créez les environnements `dev`, `test` et `staging` avec datasets synthétiques distincts.
3. Ajoutez `config.yaml` pour sources, scopes, paramètres et budgets.
4. Ajoutez des scripts de génération déterministe et de validation de schéma.
5. Créez des identités de test pour conseiller, analyste et utilisateur non autorisé.
6. Stockez clés de modèle dans le secret manager ; ne les ajoutez jamais aux notebooks.
7. **Livrables :** scripts, configuration, jeux synthétiques et instructions.

## Phase 08 — Implémentation pas à pas

1. Construisez le pipeline de qualité avant l'agent ; il doit produire un rapport JSON.
2. Construisez l'API de métriques agrégées et testez-la avec des résultats attendus.
3. Ajoutez l'index documentaire avec source_id, version, ACL et date.
4. Ajoutez l'Evidence Agent qui retourne extraits, sources et score de pertinence ; il ne rédige pas encore de recommandation.
5. Ajoutez le Briefing Agent qui ne peut utiliser que les faits et références fournis.
6. Ajoutez l'orchestrateur déterministe et la revue humaine.
7. Validez chaque sortie avec un schéma strict ; si aucune source ne soutient un point, l'agent doit s'abstenir.
8. Optionnel : expérimentez un modèle prédictif séparé, avec baseline, split approprié et Model Card ; le modèle n'est pas une autorité.
9. **Livrable :** chaîne complète de la demande à la synthèse vérifiable.

### Exemple de sortie structurée

```json
{
  "summary": "Synthèse descriptive à vérifier",
  "observations": [
    {
      "statement": "Variation observée sur la période",
      "source_ids": ["AGG-2026-W12"],
      "confidence_note": "Calcul déterministe, périmètre limité"
    }
  ],
  "unknowns": ["La cause de la variation n'est pas établie"],
  "suggested_questions": ["Quel événement explique cette variation ?"],
  "decision": null,
  "human_review_required": true
}
```

## Phase 09 — Tests et évaluation

1. Testez les calculs sur des jeux dont les résultats sont calculables manuellement.
2. Testez les ACL : conseiller A ne peut pas interroger les données de la cohorte B.
3. Testez les documents contenant une prompt injection.
4. Testez une question sans preuve : réponse attendue = abstention explicite.
5. Testez les citations : chaque observation doit pointer vers une source existante et pertinente.
6. Testez les sorties qui inventent une causalité ou une recommandation déterministe.
7. Testez les données malformées, valeurs manquantes et changements de schéma.
8. Si ML optionnel : contrôlez fuite, baseline, calibration, métriques et sous-groupes ; documentez limites et incertitudes.
9. **Livrables :** rapport qualité, tests adversariaux, evaluation set, Model Card éventuelle.

## Phase 10 — CI/CD et AgentSecOps

1. PR pipeline : lint, tests, validation de schéma, tests ACL, tests de provenance.
2. Scannez secrets, dépendances, conteneurs et notebooks.
3. Exécutez les évaluations de fidélité, citations, abstention, prompt injection et data leakage.
4. Bloquez la release en cas d'accès cross-cohort ou d'affirmation sans source sur un fait critique.
5. Versionnez dataset synthétique, code, prompt, modèle, index et policy.
6. Déployez en staging avec données synthétiques ; revue responsable avant production.
7. **Livrables :** workflow, rapports, SBOM, politique de promotion et rollback.

## Phase 11 — Conformité, éthique et éco-conception

1. Documentez finalité, base d'autorisation, catégories de données, accès, rétention et suppression.
2. Évitez les données sensibles et variables proxy non nécessaires.
3. Évaluez les risques de stigmatisation, biais et usage secondaire.
4. Affichez les limites et la nécessité d'une interprétation humaine.
5. Vérifiez licences de datasets, modèles, embeddings et documents.
6. Mesurez coûts de retrieval et génération ; privilégiez analytics déterministe lorsque possible.
7. **Livrables :** registre de traitement, analyse d'impact proportionnée, Model Card si applicable, budget.

## Phase 12 — Observabilité et exploitation

1. Tracez sources consultées, filtres, versions, tools, policy decisions et approbations.
2. Mesurez exactitude des citations, abstentions, corrections humaines, erreurs de retrieval et coût par synthèse.
3. Ne stockez pas le texte complet d'un dossier étudiant dans les logs.
4. Ajoutez alertes sur accès refusés anormaux, fuite potentielle, coûts et erreurs.
5. Écrivez un runbook de retrait d'index, révocation d'accès et désactivation d'un agent.

## Phase 13 — Livraison et soutenance

1. Rejouez une analyse avec un dataset synthétique versionné.
2. Démontrez les sources, agrégats, citations et limites.
3. Démontrez une tentative cross-cohort bloquée et une injection indirecte neutralisée.
4. Montrez la validation humaine et l'absence d'action automatique.
5. Présentez les résultats d'évaluation, erreurs, coût et gouvernance.
6. **Livrables :** dépôt, pipeline, rapport d'évaluation, policy, diagrammes, Model Card éventuelle, runbook et soutenance.

**Critère final :** chaque observation présentée peut être reliée à une donnée ou source autorisée ; aucune décision académique n'est prise par l'agent.
