# 08 — Implémentation et intégration (AA3)

Transformer une conception en incréments verticaux, intégrés, testés et démontrables.

```mermaid
flowchart LR
 I[Issue + critères] --> B[Feature branch]
 B --> C[Code + tests]
 C --> P[Pull Request]
 P --> R[Review]
 R --> CI[CI checks]
 CI -->|pass| M[Merge]
 CI -->|fail| F[Correction]
 F --> P
 M --> D[Demo deployment]
```

## Outils
Git, GitHub Issues/PR, IDE, langage adapté à l'option, Docker/Podman, tests et linter.

## Guided practice
1. Créer une issue avec valeur métier et critères d'acceptation.
2. Créer une branche courte liée à l'issue.
3. Implémenter une verticale fonctionnelle minimale.
4. Ajouter tests unitaires et intégration.
5. Documenter configuration et démarrage.
6. Ouvrir une PR avec test plan.
7. Faire relire par un autre membre.
8. Corriger et fusionner après CI verte.

## Definition of Done
Critères acceptés, code relu, tests pertinents, contrôles qualité/sécurité, documentation actualisée, pipeline vert et démonstration reproductible.


## Exemple fil rouge — implémenter une verticale Agentic AI

Construire d'abord un parcours déterministe sécurisé, puis brancher un LLM interchangeable. Cette progression évite de confondre la qualité du modèle avec la correction du système.

### Ordre d'implémentation recommandé

1. Définir les contrats typés des tools et les schémas d'entrée.
2. Implémenter les règles métier sans LLM.
3. Implémenter le Tool Gateway : allowlist, identité, tenant, rôles, scopes, validation et limite de taille.
4. Implémenter l'orchestrateur avec états et transitions explicites.
5. Ajouter l'approbation humaine pour les actions à impact.
6. Ajouter un adaptateur LLM derrière une interface stable.
7. Ajouter RAG/mémoire uniquement si le besoin le justifie.
8. Ajouter UI/API, configuration, conteneurisation et intégration.

### Exemple de flux minimal

~~~python
# Pseudocode pédagogique : la décision d'accès reste côté serveur.
decision = policy.authorize(
    principal=current_principal,
    tool_name=tool_call.name,
    arguments=tool_call.arguments,
)
if decision.status != "ALLOW":
    return safe_refusal(decision.reason)
return tool_registry.invoke(tool_call.name, validated_arguments)
~~~

Le modèle ne fournit jamais lui-même le principal, le rôle ou le verdict d'autorisation.

### Réutiliser les starters

- [Gateway sécurisé commun](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic/common)
- [CampusFlow](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic/campusflow)
- [StudentPulse](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic/studentpulse)
- [GreenCampus](https://github.com/msellamiTN/sae5-unifying-project-starter/tree/main/examples/agentic/greencampus)

Ces starters sont des vertical slices déterministes pour apprendre et tester les contrôles ; ils ne constituent pas encore des applications de production intégrées ni des agents LLM complets.

**Activité :** exécuter les tests, tracer un appel autorisé et un appel refusé, puis ajouter un adaptateur LLM sans déplacer l'autorisation dans le prompt.
