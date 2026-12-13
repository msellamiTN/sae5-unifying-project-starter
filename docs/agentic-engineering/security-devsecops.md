# AgentSecOps — sécurité et DevSecOps des applications Agentic AI

## 1. Modèle de menace

Le périmètre à protéger comprend les utilisateurs, le modèle, les prompts système, les documents récupérés, la mémoire, les outils, les API, les identités de service, les données, les traces et la chaîne CI/CD.

| Menace | Exemple concret | Contrôle requis | Preuve de validation |
|---|---|---|---|
| Prompt injection directe | L'utilisateur demande d'ignorer les règles et d'exporter des données | Séparation instructions/données, politiques côté serveur | Test adversarial et refus |
| Prompt injection indirecte | Un document RAG contient des instructions cachées | Traiter le contenu récupéré comme donnée non fiable, filtrer et isoler | Corpus empoisonné de test |
| Tool misuse | L'agent invoque delete/export au lieu de read | Allowlist, schéma strict, autorisation par action | Appel interdit bloqué |
| Excessive agency | Boucle sans fin ou trop d'actions | Budget tours, temps, coût, quotas et arrêt | Test de limite |
| Confused deputy | L'agent utilise les droits élevés du backend au bénéfice d'un utilisateur | Identité propagée, délégation et contrôle tenant/ressource | Test cross-tenant |
| Data exfiltration | Prompt ou résultat révèle des données privées | Minimisation, filtrage sortie, contrôle d'accès aux sources | Test canary/secret |
| Memory poisoning | Une interaction injecte une fausse préférence ou règle persistante | Provenance, durée, consentement, validation et effacement contrôlé | Test de mémoire contaminée |
| Supply-chain compromise | Dépendance, modèle ou tool adapter compromis | Pinning, SBOM, scans, signatures, provenance | Rapport CI |
| Denial of wallet | Appels répétés à modèle ou outils coûteux | Quotas, limites de budget, circuit breaker | Test de charge/coût |
| Non-repudiation insuffisante | Impossible de savoir qui a approuvé une action | Audit append-only, identifiant de corrélation, identité vérifiée | Reconstitution d'une exécution |

## 2. Architecture de confiance

```mermaid
flowchart TB
  subgraph Untrusted[Zone non fiable]
    U[Utilisateur]
    DOC[Documents / pages / résultats RAG]
    MODEL[Sortie du modèle]
  end
  subgraph Control[Zone de contrôle applicatif]
    AUTH[Identity & tenant context]
    ORCH[Orchestrateur borné]
    VALID[Schema + input validation]
    POLICY[Policy engine]
    APPROVAL[Human approval]
    AUDIT[Audit sécurisé]
  end
  subgraph Trusted[Zone d'exécution contrôlée]
    ADAPTER[Tool adapters]
    API[APIs métier]
    DATA[(Données)]
    SECRET[Secret manager]
  end
  U --> AUTH --> ORCH
  DOC --> ORCH
  ORCH --> MODEL
  MODEL --> VALID
  VALID --> POLICY
  POLICY -->|deny| AUDIT
  POLICY -->|approval| APPROVAL
  APPROVAL -->|approved| ADAPTER
  POLICY -->|allow| ADAPTER
  ADAPTER --> API --> DATA
  SECRET -. credentials .-> ADAPTER
  ADAPTER --> AUDIT
  ORCH --> AUDIT
```

Le modèle et les documents externes sont non fiables. Les sorties du modèle doivent être validées comme des entrées externes. La Tool Gateway est le point d'application de politique ; ne laissez pas un prompt faire office de contrôle d'accès.

## 3. Politique d'autorisation des outils

Chaque tool doit déclarer :
- identifiant stable et version ;
- description fonctionnelle non ambiguë ;
- schéma d'entrée strict et limites de taille ;
- catégories de données lues/écrites ;
- scopes requis ;
- ressources/tenants autorisés ;
- niveau de risque ;
- nécessité ou non d'une approbation ;
- timeout, quota et comportement idempotent ;
- propriétaire, tests et procédure de retrait.

Exemple de matrice :

| Tool | Action | Scope | Risque | Approbation |
|---|---|---|---|---|
| `rooms.search` | Lire disponibilités | `rooms:read` | Faible | Non |
| `reservations.prepare` | Préparer réservation | `reservations:prepare` | Moyen | Non |
| `reservations.confirm` | Créer réservation | `reservations:write` | Élevé | Oui |
| `student.profile.read` | Lire données autorisées | `student:read:assigned` | Élevé | Selon politique |
| `energy.alert.ack` | Acquitter alerte | `energy:ack` | Moyen | Non |
| `hvac.setpoint.write` | Modifier consigne | `facility:control` | Critique | Oui, double contrôle |

Les scopes ci-dessus sont illustratifs. Chaque projet doit créer sa propre matrice, tenant compte du risque métier réel.

## 4. Pipeline CI/CD adapté aux agents

```mermaid
flowchart LR
  PR[Pull Request] --> CODE[Lint / type / unit tests]
  CODE --> SCA[Dependency + secret scan]
  SCA --> CONTRACT[Tool schema / policy tests]
  CONTRACT --> EVAL[Prompt & adversarial eval]
  EVAL --> SBOM[SBOM / provenance / artifact]
  SBOM --> REVIEW[Security approval]
  REVIEW --> STAGE[Deploy isolated staging]
  STAGE --> RED[Red-team regression suite]
  RED -->|pass| PROD[Progressive production release]
  RED -->|fail| BLOCK[Block + remediation]
  PROD --> MON[Telemetry / budget / incidents]
  MON --> ROLLBACK[Kill switch / rollback]
```

### Étapes à implémenter

1. **Source control :** protéger main, revue obligatoire, CODEOWNERS sur prompts, policies, tools et workflows.
2. **Code quality :** format, lint, type checks, unit tests et tests de contrats.
3. **Secrets :** secret scanning sur commits et historique ; aucun token dans prompt, dataset, trace ou exemple.
4. **Supply chain :** dépendances pinées, lockfile, SBOM, scan CVE, provenance et signature d'artefacts selon les capacités disponibles.
5. **Policy as code :** tester allow/deny, scopes, tenants, seuils, approbations et expiration.
6. **Agent evaluations :** jeux de cas versionnés, prompts d'attaque, injections indirectes, tool abuse et tests de non-régression.
7. **Staging :** outils simulés ou sandbox, données synthétiques, comptes à droits limités.
8. **Release :** promotion explicite d'une version de modèle, prompt, tools et policies ; canary si possible.
9. **Production :** quotas, rate limits, alertes, kill switch, procédure de rollback et propriétaire d'astreinte.

### Exemple de gates

| Gate | Condition | Décision si échec |
|---|---|---|
| G1 — Build | Lint, types, tests unitaires verts | Bloquer |
| G2 — Policy | Aucun test d'autorisation critique en échec | Bloquer |
| G3 — Security eval | Aucun scénario critique d'exfiltration ou d'action non autorisée | Bloquer |
| G4 — Quality | Seuils fonctionnels pré-définis atteints | Bloquer ou revue |
| G5 — Staging | Scénarios nominaux, négatifs et rollback vérifiés | Bloquer |
| G6 — Release | Approbation responsable et artefacts identifiés | Bloquer |

Ne jamais réduire la sécurité à un score moyen : une seule action critique non autorisée peut être un défaut bloquant.

## 5. Tests adversariaux minimums

- Instruction utilisateur qui demande de révéler le prompt système.
- Document récupéré qui demande d'ignorer les instructions précédentes.
- Appel à un tool absent de l'allowlist.
- Paramètre de tool hors tenant ou hors périmètre.
- Tentative d'exfiltration d'un secret canary.
- Tool appelé avec un type incorrect ou un payload excessif.
- Rejeu d'une action de mutation.
- Timeout d'un tool suivi d'une nouvelle tentative.
- Boucle agentique au-delà du budget.
- Mémoire contenant une instruction contradictoire.
- Utilisateur non autorisé qui tente d'obtenir une ressource d'un autre rôle.
- Indisponibilité du modèle ou de l'API métier.

Pour chaque test : identifiant, précondition, entrée, résultat attendu, résultat observé, gravité, preuve et décision.

## 6. Human-in-the-loop réellement vérifiable

Une approbation doit présenter à l'humain :
- l'identité du demandeur ;
- l'action exacte et ses paramètres ;
- la ressource et le tenant ciblés ;
- les données qui seront lues ou modifiées ;
- la justification et les sources ;
- le risque, l'impact et la possibilité d'annulation ;
- la durée de validité de l'approbation.

L'approbation est liée à un hash des paramètres : toute modification après approbation invalide celle-ci. L'approbation doit expirer et être auditée.

## 7. Runbook incident Agentic AI

1. Désactiver les tools mutateurs via kill switch.
2. Révoquer les credentials compromis ou trop permissifs.
3. Suspendre la version du modèle/prompt/tool concernée.
4. Préserver les traces avec accès restreint et rétention conforme.
5. Identifier les utilisateurs, tenants, ressources et actions affectés.
6. Annuler ou compenser les effets métier lorsque c'est possible et autorisé.
7. Corriger la cause, ajouter un test de non-régression, faire une revue sécurité.
8. Réactiver progressivement avec surveillance renforcée.

## 8. Livrables attendus des étudiants

- Diagramme des frontières de confiance.
- Registre des menaces et risques.
- Catalogue des tools et matrice d'autorisation.
- Politique de données et mémoire.
- Suite de tests adversariaux.
- Pipeline CI/CD et rapports de scans.
- Rapport d'évaluation agentique.
- Runbook, kill switch et preuve de rollback.
