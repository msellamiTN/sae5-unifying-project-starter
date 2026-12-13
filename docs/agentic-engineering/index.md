# Ingénierie des applications Agentic AI — méthode commune

## Objectif du parcours

Une application Agentic AI est un système logiciel qui combine un ou plusieurs modèles, des instructions, un état de travail, des outils contrôlés, des politiques d'autorisation, des mécanismes de vérification et une supervision opérationnelle. **Un agent n'est pas une autorité autonome** : il ne reçoit que les capacités explicitement accordées par le système.

Les trois projets fil rouge appliquent la même méthode d'ingénierie :

- [CampusFlow Agent — coordination de réservations](../scenarios/campusflow.md)
- [StudentPulse Agent — analyse et préparation d'accompagnement](../scenarios/studentpulse.md)
- [GreenCampus EnergyOps — investigation énergétique](../scenarios/greencampus.md)

## Modèle de référence

```mermaid
flowchart TB
  U[Utilisateur / opérateur] --> UX[Interface et API]
  UX --> ORCH[Orchestrateur déterministe]
  ORCH --> PLAN[Agent / modèle : proposition d'étape]
  PLAN --> GW[Tool Gateway — contrôle obligatoire]
  GW --> POL{Policy Engine}
  POL -->|Refus| AUD[Audit / trace]
  POL -->|Approbation requise| H[Validation humaine]
  H -->|Approuvé| EXEC[Exécution outil]
  H -->|Refusé| AUD
  POL -->|Autorisé| EXEC
  EXEC --> SYS[Services / données / API]
  SYS --> RES[Résultat vérifié]
  RES --> ORCH
  ORCH --> OUT[Réponse avec preuves et limites]
  ORCH --> AUD
  SEC[Identité, secrets, quotas, validation] -. protège .-> ORCH
  SEC -. protège .-> GW
  SEC -. protège .-> EXEC
```

**Principe de sécurité :** le modèle propose une action ; le code de l'application décide si cette action est autorisée. Le LLM ne doit jamais appeler directement une base de données, un shell, un cloud ou un système métier avec les privilèges de l'application.

## Les composants à concevoir

| Composant | Responsabilité | Ne doit pas faire |
|---|---|---|
| Agent | Interpréter une tâche et proposer la prochaine étape | S'octroyer des droits ou contourner les contrôles |
| Orchestrateur | Gérer état, transitions, budgets, limites et arrêt | Exécuter des actions non vérifiées |
| Tool Gateway | Valider identité, schéma, périmètre et autorisation | Faire confiance au nom d'outil proposé par le modèle |
| Policy Engine | Appliquer RBAC/ABAC, règles métier et approbations | Déduire une autorisation d'un texte libre |
| Tool adapter | Appeler une API métier avec identité de service limitée | Accepter du code arbitraire ou des URL arbitraires |
| State store | Persister état minimal, versionné et expirant | Stocker inutilement secrets ou données sensibles |
| Audit/telemetry | Tracer décisions, outils, résultats et corrélation | Journaliser tokens, secrets ou données privées brutes |
| Human review | Approuver les opérations à impact | Être réduit à un bouton décoratif |

## Le cycle d'un appel d'outil

```mermaid
sequenceDiagram
  autonumber
  actor User as Utilisateur
  participant Agent
  participant Orchestrator as Orchestrateur
  participant Gateway as Tool Gateway
  participant Policy as Policy Engine
  participant Human as Approbateur
  participant Tool as API métier
  participant Audit as Audit

  User->>Orchestrator: Demande + identité authentifiée
  Orchestrator->>Agent: Contexte minimisé + outils disponibles
  Agent-->>Orchestrator: Proposition d'appel structuré
  Orchestrator->>Gateway: ToolCall + contexte de sécurité
  Gateway->>Gateway: Valider schéma, taille, types, tenant
  Gateway->>Policy: Vérifier rôle, ressource, action, risque
  Policy->>Audit: Décision et motif
  alt Approbation obligatoire
    Policy-->>Gateway: PENDING_APPROVAL
    Gateway->>Human: Présenter action, paramètres et impact
    Human-->>Gateway: Approbation explicite ou refus
  else Autorisation directe
    Policy-->>Gateway: ALLOW
  end
  alt Autorisé
    Gateway->>Tool: Appel API à privilèges minimaux
    Tool-->>Gateway: Résultat métier
    Gateway->>Audit: Résultat + identifiant de corrélation
    Gateway-->>Orchestrator: Résultat structuré
    Orchestrator->>Agent: Résultat vérifié
  else Refusé
    Gateway-->>Orchestrator: Refus typé, sans exécution
  end
  Orchestrator-->>User: Résultat, état et limites
```

## Déroulement obligatoire en 14 phases

1. **Cadrage Agentic AI :** justifier pourquoi un agent apporte une valeur par rapport à une règle, un workflow ou une interface classique. Définir les usages interdits.
2. **Découverte :** identifier acteurs, décisions, données, risques et conséquences d'une erreur.
3. **Exigences :** formaliser objectifs, critères de réussite, limites, latence, coûts, sécurité et critères d'arrêt.
4. **État de l'art :** comparer workflow déterministe, RAG, agent unique, multi-agent et solution non-LLM.
5. **Pilotage :** construire backlog et jalons avec tests de sécurité comme critères de sortie.
6. **Architecture :** définir agents, orchestrateur, outils, frontières de confiance, mémoire et politiques.
7. **Conception spécialisée :** concevoir les outils métier, contrats, données et mécanismes de supervision.
8. **Environnement :** secrets, environnements isolés, jeux de données synthétiques, versions et comptes à privilèges minimaux.
9. **Implémentation :** construire un chemin vertical avec outils simulés avant les outils réels.
10. **Validation :** tester qualité fonctionnelle, robustesse, injection de prompt, abus d'outils et refus.
11. **AgentSecOps :** intégrer scans, évaluation de prompts, approbation, signature/versionnement et gates de déploiement.
12. **Conformité :** minimisation, rétention, provenance, droits, licences, transparence et éco-conception.
13. **Exploitation :** tracer décisions, coûts, latence, appels outils, incidents, dérive et procédure d'arrêt.
14. **Livraison :** démontrer un cas nominal, un refus, une attaque simulée et une reprise contrôlée.

## Definition of Done Agentic AI

- [ ] Le cas d'usage justifie l'agent par rapport à une alternative plus simple.
- [ ] Chaque outil est déclaré, documenté, typé et autorisé côté serveur.
- [ ] Le modèle ne possède aucun secret ni accès direct aux systèmes métier.
- [ ] Les permissions sont limitées par utilisateur, rôle, ressource et environnement.
- [ ] Les actions sensibles ont une approbation humaine explicite et traçable.
- [ ] Les appels sont idempotents ou protégés contre les répétitions.
- [ ] Les limites de tours, tokens, temps, outils et coût sont configurées.
- [ ] Les prompts, modèles, outils et politiques sont versionnés.
- [ ] Les tests incluent prompt injection, tool misuse, exfiltration et données malformées.
- [ ] Les logs permettent de reconstruire une décision sans exposer les secrets.
- [ ] Un kill switch, un rollback et une procédure d'incident existent.
- [ ] Les limites et usages interdits sont visibles pour les utilisateurs.

## Référentiel technique

Le cours reste indépendant des fournisseurs. Les implémentations peuvent utiliser des API de modèles, frameworks d'agents ou plateformes différentes, à condition de préserver les contrats, les contrôles et la portabilité. Un framework ne remplace jamais le Policy Engine ni la Tool Gateway.

- [Sécurité et DevSecOps des agents](security-devsecops.md)
- [Évaluation, tests adversariaux et observabilité](evaluation-observability.md)
- [Exemple de code : passerelle sécurisée d'outils](../https://github.com/msellamiTN/sae5-unifying-project-starter/blob/main/examples/agentic/common/README.md)
