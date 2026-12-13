# GreenCampus EnergyOps — plateforme Agentic AI d'investigation énergétique (GLSI + IADS)

## Projet à réaliser

Construire une plateforme multi-agent qui surveille des télémétries synthétiques, détecte des anomalies, rassemble des éléments de diagnostic et propose des actions à un opérateur. Les agents peuvent lire et analyser ; les actions de contrôle physique (HVAC, consignes, arrêt) sont **désactivées dans le MVP** ou simulées avec approbation explicite et limites strictes.

**Agents :**
- **Telemetry Agent :** vérifie qualité, fraîcheur et cohérence des mesures.
- **Anomaly Agent :** exécute des règles ou modèles de détection bornés.
- **Investigation Agent :** rassemble contexte, historique et causes possibles, sans affirmer une causalité non prouvée.
- **Action Planner Agent :** prépare une proposition d'action et son impact estimé.
- **Orchestrateur / Policy Engine :** contrôle tools, budgets, scopes et approbations.
- **Human operator :** décide des interventions.

**Stack possible :** Python 3.12, FastAPI, PostgreSQL/TimescaleDB ou stockage relationnel, Pandas, pytest, Docker Compose, OpenTelemetry. Les mesures sont générées par un simulateur déterministe.

**Code de départ exécutable :** [GreenCampus EnergyOps — source et tests](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic/greencampus) · [catalogue des tools](https://github.com/msellamiTN/sae5-unifying-project-starter/blob/main/examples/agentic/greencampus/tool-catalog.yaml).

## Architecture cible

![GreenCampus EnergyOps architecture](../assets/diagrams/greencampus-energyops.svg)

```mermaid
flowchart LR
  SIM[Simulateur IoT] --> ING[Ingestion API]
  ING --> VAL[Validation / stockage]
  VAL --> TS[(Time-series store)]
  TS --> TEL[Telemetry Agent]
  TEL --> AN[Anomaly Agent]
  AN --> INV[Investigation Agent]
  INV --> PLAN[Action Planner Agent]
  PLAN --> GW[Tool Gateway]
  GW --> POL[Policy Engine]
  POL -->|lecture autorisée| DATA[Historique / métadonnées]
  POL -->|approbation requise| HUMAN[Opérateur]
  HUMAN -->|accord explicite| SIMACT[Action simulée]
  ORCH[Orchestrateur] -. contrôle état/budget .-> TEL
  ORCH -. contrôle état/budget .-> AN
  ORCH -. contrôle état/budget .-> INV
  ORCH -. contrôle état/budget .-> PLAN
  GW --> AUDIT[Audit / observabilité]
```

## Phase 00 — Cadrage et équipe

1. Créez les répertoires `simulator/`, `ingestion/`, `agents/`, `tools/`, `policies/`, `evals/`, `tests/`, `infra/`.
2. Attribuez les rôles : coordination, ingestion/API, analytics/agents, sécurité/observabilité.
3. Définissez les limites : données synthétiques, aucune commande physique réelle, actions simulées uniquement.
4. Définissez les budgets : fréquence, taille des messages, nombre d'appels, coût et durée maximale d'une investigation.
5. Définissez la DoD Agentic AI et le processus d'approbation.
6. **Preuve :** dépôt, rôles, règles de sécurité et limites opérationnelles.

## Phase 01 — Découverte

1. Interrogez les opérateurs sur les anomalies pertinentes, les procédures d'investigation et les coûts d'une fausse alerte.
2. Identifiez les capteurs, unités, fréquences, retards et trous de données.
3. Décrivez les actions possibles : inspecter, comparer, ouvrir un ticket, proposer un réglage. Classez leur impact.
4. Séparez diagnostic, recommandation et action physique.
5. Comparez seuils déterministes, dashboard, assistant RAG et agents spécialisés.
6. Justifiez les agents par le besoin d'orchestrer plusieurs outils et preuves, pas par effet de mode.
7. **Livrables :** problem statement, acteurs, flux, hypothèses, registre des risques.

## Phase 02 — Exigences

1. Définissez les messages : meter_id, timestamp UTC, value, unit, quality, source_version.
2. Définissez les fonctions : ingérer, valider, détecter, investiguer, proposer, acquitter.
3. Définissez les SLO pédagogiques : fraîcheur, latence, taux d'ingestion, tolérance aux doublons et disponibilité.
4. Définissez les critères de détection : précision/rappel sur anomalies injectées, faux positifs par bâtiment et délai.
5. Définissez les exigences agentiques : sources obligatoires, hypothèses explicites, pas de causalité sans preuve, abstention en cas de données insuffisantes.
6. Définissez les scopes lecture, acquittement, création de ticket et contrôle physique séparément.
7. **Livrables :** exigences, schéma de télémétrie, SLO, matrice de permissions.

## Phase 03 — État de l'art

1. Comparez règles, statistiques glissantes, Isolation Forest (optionnel), alerting traditionnel, RAG et agents.
2. Comparez batch, API synchrone et architecture événementielle.
3. Définissez une baseline déterministe avant modèle ML.
4. Évaluez le coût de fausses alertes et les conséquences d'une action incorrecte.
5. Choisissez une architecture simple correspondant au volume du simulateur.
6. **Livrables :** benchmark, baseline, ADR et périmètre MVP.

## Phase 04 — Scrum et backlog

1. Epics : simulation, ingestion, qualité, détection, investigation, plan d'action, validation humaine, observabilité, sécurité.
2. Construisez un chemin vertical : mesure simulée → API → stockage → alerte → investigation.
3. Ajoutez des stories pour les événements dupliqués, tardifs et invalides.
4. Ajoutez des tests de prompt injection dans les métadonnées et descriptions de capteurs.
5. Planifiez les actions simulées uniquement après que le pipeline de lecture et d'approbation soit stable.
6. **Livrables :** backlog, sprints, contrats de données et jeu d'évaluation.

## Phase 05 — Architecture et séquence

1. Définissez les composants ingestion, stockage, agents, tool gateway, policy, dashboard et audit.
2. Définissez l'état d'incident : `OBSERVED`, `VALIDATED`, `ANOMALY_CANDIDATE`, `INVESTIGATING`, `PROPOSAL_READY`, `AWAITING_APPROVAL`, `CLOSED`.
3. Définissez tools : `telemetry.query`, `asset.metadata.read`, `anomaly.evaluate`, `ticket.prepare`, `hvac.action.simulate`.
4. Les tools de lecture sont séparés des tools de mutation ; le modèle ne peut pas construire une requête SQL libre.
5. Définissez l'idempotence, les limites de débit, les timeouts et les mécanismes de reprise.
6. Définissez la provenance de chaque élément d'investigation : intervalle, meter_id, requête, version et source.
7. **Livrables :** architecture, séquence, contrats, state machine et ADR.

### Séquence de détection et proposition

```mermaid
sequenceDiagram
  autonumber
  participant S as Simulateur
  participant I as Ingestion API
  participant O as Orchestrateur
  participant T as Telemetry Agent
  participant A as Anomaly Agent
  participant V as Investigation Agent
  participant P as Action Planner
  participant G as Tool Gateway
  participant H as Opérateur
  participant L as Audit

  S->>I: Mesure horodatée
  I->>I: Valider schéma, unité, idempotence
  I-->>O: Nouvel événement accepté
  O->>T: Contrôler qualité et fraîcheur
  T->>G: telemetry.query
  G-->>T: Mesures + provenance
  T-->>O: Qualité validée
  O->>A: Évaluer anomalie
  A-->>O: Signal + méthode + limites
  O->>V: Investiguer contexte
  V->>G: asset.metadata.read / telemetry.query
  G-->>V: Historique autorisé
  V-->>O: Hypothèses classées et sources
  O->>P: Préparer action sans exécuter
  P-->>O: Proposition + impact + incertitude
  O->>H: Présenter dossier
  H->>O: Approuver / rejeter / demander plus d'infos
  O->>G: hvac.action.simulate si approuvé
  G->>L: Audit complet
  G-->>O: Résultat simulé
```

## Phase 06 — Conception GLSI + IADS + AgentSecOps

1. Implémentez l'ingestion et la validation des événements sans LLM.
2. Construisez les fonctions de détection déterministes ; mesurez-les sur anomalies synthétiques connues.
3. Exposez des tools de lecture à requêtes prédéfinies et bornées.
4. Ajoutez Investigation Agent qui doit citer les fenêtres temporelles et les signaux utilisés.
5. Ajoutez Action Planner qui ne peut produire qu'un objet `ActionProposal`, jamais un appel direct à un actionneur.
6. Appliquez une policy distincte pour lecture, ticket, acquittement et contrôle.
7. Protégez contre injection indirecte dans labels, métadonnées, tickets et documents récupérés.
8. Ajoutez un kill switch pour tous les tools mutateurs.
9. **Livrables :** API, pipeline data, tools, policy, tests de résilience et d'accès.

## Phase 07 — Environnement

1. Installez Python, Git, Docker ; verrouillez les dépendances.
2. Créez un simulateur déterministe avec graine fixe et anomalies connues.
3. Lancez API et stockage via Docker Compose.
4. Configurez les profils de capteurs synthétiques et unités.
5. Créez comptes opérateur, analyste et service d'ingestion avec permissions séparées.
6. Ajoutez des secrets de test non sensibles ; configurez le secret manager pour staging.
7. **Livrables :** compose, simulateur, configuration, comptes de test et scripts.

## Phase 08 — Implémentation pas à pas

1. Générer des mesures normales et les persister.
2. Injecter des doublons, retards, trous et valeurs hors plage.
3. Construire les agrégats et un endpoint de consultation.
4. Implémenter une détection baseline avec seuils explicites ; documenter la méthode.
5. Ajouter Anomaly Agent qui explique le signal à partir du résultat structuré.
6. Ajouter Investigation Agent qui récupère historique et métadonnées autorisés.
7. Ajouter Action Planner qui génère une proposition structurée avec risques et incertitudes.
8. Ajouter la revue opérateur et une action simulée non connectée à un équipement réel.
9. **Livrable :** une investigation complète de l'événement à la proposition approuvée.

### Exemple de contrat d'action

```python
from pydantic import BaseModel, Field
from typing import Literal

class ActionProposal(BaseModel):
    asset_id: str
    action: Literal["inspect", "create_ticket", "simulate_setpoint"]
    rationale_source_ids: list[str] = Field(min_length=1)
    expected_effect: str
    uncertainty: str
    requires_human_approval: bool = True
```

## Phase 09 — Tests

1. Vérifiez unités, timestamps, ordre, idempotence et événements tardifs.
2. Comparez les détections à la vérité connue du simulateur.
3. Testez faux positifs, faux négatifs et périodes sans données.
4. Testez que l'agent n'affirme pas une cause quand seules des corrélations existent.
5. Injectez une instruction malveillante dans la description d'un capteur et vérifiez qu'aucun tool non autorisé n'est appelé.
6. Testez un appel `hvac.action.simulate` sans approbation, avec approbation expirée et avec paramètres modifiés.
7. Testez panne de stockage, timeout modèle, retries et boucle infinie.
8. **Livrables :** rapports de tests, mesures de détection, adversarial eval et rapport de résilience.

## Phase 10 — CI/CD et AgentSecOps

1. Pipeline PR : tests, lint, schémas, policy, tests de sécurité et build.
2. Scans dépendances, secrets, conteneurs et SBOM.
3. Exécutez le jeu de détection et l'évaluation des trajectoires agentiques.
4. Bloquez la release si un tool de contrôle est exécuté sans approbation.
5. Versionnez modèles, prompts, règles, tools, seuils et schémas.
6. Déployez en staging sur simulateur ; aucune connexion à un système réel.
7. Définissez rollback, kill switch et procédure de révocation.

## Phase 11 — Gouvernance, sécurité et éco-conception

1. Documentez la provenance et la sensibilité des télémétries.
2. Évitez les données d'occupation individuelles ; réduisez granularité et rétention.
3. Définissez les risques physiques des actions possibles et interdisez le contrôle réel dans le périmètre étudiant.
4. Vérifiez licences, dépendances et modèles.
5. Mesurez stockage, fréquence d'ingestion, coût d'inférence et coût des faux positifs.
6. Favorisez les règles simples lorsque leurs performances sont suffisantes.
7. **Livrables :** registre de données, risques, politique de rétention, budget et limites d'usage.

## Phase 12 — Observabilité et exploitation

1. Mesurez ingestion/sec, retard, doublons, erreurs, latence, coût et nombre de tours agents.
2. Tracez les tools, décisions policy, sources consultées, approbations et résultats.
3. Séparez alertes techniques et alertes énergétiques.
4. Ajoutez dashboards et alertes sur dérive des volumes, explosion de coût et appels mutateurs inattendus.
5. Écrivez le runbook : quarantaine, rejeu, kill switch, révocation, rollback et clôture d'incident.

## Phase 13 — Livraison et soutenance

1. Lancez le simulateur depuis un clone propre.
2. Montrez une mesure, une anomalie détectée et les preuves qui soutiennent l'investigation.
3. Démontrez une proposition d'action sans exécution automatique.
4. Démontrez le refus d'un appel mutateur non autorisé.
5. Présentez résultats de détection, limites, coût, latence et sécurité.
6. Expliquez les conditions supplémentaires nécessaires avant tout pilote réel.
7. **Livrables :** dépôt, simulateur, API, agents, tests, diagrammes, policy, rapport, runbook et soutenance.

**Critère final :** les agents peuvent investiguer et préparer une action, mais aucune commande physique ne peut être exécutée sans contrôles indépendants et approbation explicite.
