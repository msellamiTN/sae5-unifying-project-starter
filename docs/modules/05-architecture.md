# 05 — Conception architecturale et arbitrages (AA2)

## Partir des drivers

Une architecture répond aux exigences fonctionnelles, mais aussi aux attributs qualité : sécurité, performance, disponibilité, évolutivité, maintenabilité, coût, portabilité, observabilité et impact environnemental.

Transformer les qualités en scénarios :
- Source : acteur ou système.
- Stimulus : événement.
- Contexte : conditions normales ou dégradées.
- Réponse : comportement attendu.
- Mesure : critère d'acceptation.

## Vues minimales à produire

1. Contexte : utilisateurs et systèmes externes.
2. Conteneurs/composants : responsabilités et interactions.
3. Déploiement : unités exécutables, réseau et dépendances.
4. Séquence : scénario critique de bout en bout.
5. Données : provenance, flux, stockage, classification et rétention.
6. Sécurité : frontières de confiance, identités, autorisations et secrets.

## Comparer au moins deux alternatives

Exemple de critères possibles : adéquation fonctionnelle, sécurité, résilience, performance, coût, complexité opérationnelle, compétence disponible, réversibilité, impact écologique. Définir l'échelle et les poids avant de noter les alternatives.

Score indicatif :
`Score(A) = Σ poids_i × note(A,i)`

Ce score aide à structurer la discussion ; il ne remplace pas le jugement, les preuves et les contraintes éliminatoires.

## Architecture monolithique modulaire vs services distribués

```mermaid
flowchart TB
  subgraph A[Alternative A — monolithe modulaire]
    U1[Web / API] --> M[Modules métier]
    M --> DB[(Base partagée)]
  end
  subgraph B[Alternative B — services]
    U2[Clients] --> GW[API Gateway]
    GW --> S1[Service métier A]
    GW --> S2[Service métier B]
    S1 --> D1[(Données A)]
    S2 --> D2[(Données B)]
    S1 <--> EV[Bus / événements]
    S2 <--> EV
  end
```

La distribution ajoute des défaillances réseau, cohérence éventuelle, sécurité inter-services, déploiement et supervision. Ne choisir les microservices que si les drivers le justifient.

## ADR

Chaque décision structurante doit documenter : contexte, forces, options, décision, conséquences, risques, statut et date. Utiliser le modèle du dépôt.

## Atelier de conception

Produire deux alternatives, un diagramme de contexte commun, une matrice pondérée, deux ADR, une vue de composants et un diagramme de déploiement. Faire une revue avec un autre groupe.


## Exemple fil rouge — architecture de référence Agentic AI

Une architecture Agentic AI doit rendre visibles les frontières de confiance et séparer raisonnement probabiliste et autorité d'exécution.

~~~mermaid
flowchart TB
  U[Utilisateur] --> UI[Interface / API]
  UI --> AUTH[Identity & Access]
  AUTH --> ORCH[Agent Orchestrator]
  ORCH <--> LLM[LLM adapter]
  ORCH --> TG[Secure Tool Gateway]
  TG --> PE[Policy Engine]
  PE -->|allow / deny / approval| TOOLS[Tools métier limités]
  TOOLS --> SYS[APIs / données métier]
  ORCH --> AUD[Audit & telemetry]
  TG --> AUD
  PE --> AUD
  HUMAN[Approbateur humain] --> PE
~~~

### Instanciation sur les trois projets

- **CampusFlow :** l'orchestrateur appelle search_rooms, puis prépare une proposition ; confirm_booking exige une approbation liée à l'utilisateur, au créneau et à la ressource.
- **StudentPulse :** le moteur RAG applique les ACL avant restitution ; les agents de synthèse ne peuvent pas élargir le périmètre d'accès ; la sortie inclut les références et l'incertitude.
- **GreenCampus :** les tools lisent des télémétries et créent des propositions ; aucun tool d'actionneur n'est exposé dans le MVP.

### Arbitrages d'architecture à documenter

1. Workflow déterministe ou agent autonome limité ?
2. Un agent ou plusieurs agents spécialisés ?
3. Mémoire éphémère ou persistante ? Quelle durée et quel droit d'accès ?
4. RAG avec filtrage ACL à la récupération ou après récupération ? Le filtrage doit empêcher la fuite avant génération.
5. Approbation humaine synchrone ou asynchrone ?
6. Quel comportement en cas d'indisponibilité du LLM ou du Policy Engine ?

**Activité :** produire le diagramme de contexte, composants, séquence nominale, séquence de refus, déploiement et modèle de menace. Ajouter un ADR pour chaque décision structurante. Référence : [architecture Agentic commune](../agentic-engineering/index.md).
