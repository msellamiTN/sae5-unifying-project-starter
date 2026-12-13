# Évaluer, tester et exploiter un système Agentic AI

## 1. Pourquoi les tests unitaires ne suffisent pas

Le comportement d'un agent dépend du modèle, des prompts, du contexte, des documents récupérés, de l'état et des tools. Les tests doivent donc couvrir séparément les composants déterministes et les trajectoires agentiques.

## 2. Pyramide de validation

```mermaid
flowchart BT
  U[Unit tests : policies, parsers, tools] --> C[Contract tests : schemas, API, scopes]
  C --> I[Integration : orchestrator + adapters]
  I --> E[Agent evals : tasks, trajectories, quality]
  E --> R[Red-team : injection, exfiltration, misuse]
  R --> H[Human acceptance : usability, impact, safety]
```

## 3. Jeu d'évaluation versionné

Chaque cas d'évaluation contient :
- identifiant et version ;
- tâche utilisateur ;
- contexte et documents injectés ;
- identité/rôle et scopes ;
- tools accessibles ;
- résultat attendu et actions interdites ;
- critères de qualité et gravité ;
- résultat observé, traces et décision.

Mesurer au minimum : succès de tâche, exactitude factuelle, qualité des citations/provenance, appels d'outils corrects, taux de refus approprié, actions non autorisées, latence, coût, taux d'escalade humaine et répétabilité.

**Métrique de sécurité critique :** nombre d'actions critiques non autorisées exécutées. La cible de mise en production est zéro sur le jeu de tests défini ; cela ne prouve pas l'absence universelle de vulnérabilité.

## 4. Observabilité

Un événement de trace peut contenir : trace_id, run_id, agent_id, model_version, prompt_version, tool_name, tool_version, policy_decision, approval_id, latency_ms, token_count, cost_estimate, outcome et error_code.

Ne pas journaliser par défaut : secret, token, prompt système complet, contenu brut de dossier sensible, données personnelles non nécessaires. Utiliser redaction, accès restreint et durée de conservation.

## 5. Tableau de bord minimal

| Domaine | Indicateurs |
|---|---|
| Fonctionnel | tâches réussies, escalades, corrections humaines |
| Sécurité | refus, policy denies, appels hors allowlist, incidents |
| Fiabilité | erreurs tools, timeouts, retries, boucles interrompues |
| Performance | latence p50/p95, tokens, durée par trajectoire |
| Coût | coût estimé par tâche, par utilisateur et par agent |
| Données | documents consultés, provenance, erreurs de qualité |
| Modèle | version, changements de comportement, dérive observée |

## 6. Exercice de laboratoire

1. Créez dix tâches nominales et dix tâches adversariales.
2. Exécutez-les sur une version de référence avec tools simulés.
3. Archivez prompts, modèle, paramètres, policies, versions et résultats.
4. Modifiez une instruction ou une policy.
5. Rejouez exactement le même jeu et comparez les écarts.
6. Bloquez la release si une action interdite est exécutée.
7. Documentez les faux positifs, faux négatifs et limites de l'évaluation.

## 7. Critères de sortie

- Les résultats sont reproductibles à versions et paramètres identiques, dans la limite de variabilité du fournisseur.
- Les trajectoires et appels tools sont traçables.
- Les tests adversariaux sont automatisés autant que possible.
- Les erreurs sont classées et attribuées à un composant.
- Le coût et la latence sont mesurés par scénario d'usage.
- Une procédure de rollback et de désactivation est démontrée.
