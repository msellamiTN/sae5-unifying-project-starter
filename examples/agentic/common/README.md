# Agentic AI secure tool gateway — starter code

Ce starter est volontairement déterministe et n'appelle aucun fournisseur LLM. Il permet d'enseigner une règle essentielle : **la sortie du modèle est une proposition non fiable ; le backend authentifié décide si le tool peut être appelé.**

## Lancer les tests

Depuis ce répertoire :

```bash
python -m unittest -v
```

## Lancer la démonstration

```bash
python secure_tool_gateway.py
```

La confirmation d'une réservation retourne `REQUIRE_APPROVAL`. Le gateway ne réalise pas l'action. L'application doit ensuite présenter les paramètres exacts à l'utilisateur, obtenir son approbation, revalider l'identité, les scopes, l'état et le hash de proposition, puis appeler un adaptateur métier.

## Limites pédagogiques

- Les politiques sont codées en dur pour rendre le mécanisme visible.
- Le code ne valide pas encore les formats métier de chaque argument, les timestamps ou les identifiants de ressources.
- Il ne réalise ni authentification, ni persistance, ni exécution d'outil.
- Il ne remplace pas une policy engine de production, un IAM, une validation JSON Schema complète ou une revue sécurité.
- Avant toute utilisation réelle, ajouter validation des ressources, vérification d'approbation signée/expirante, idempotence persistée, audit append-only, quotas, tests d'intégration et gestion des erreurs.

## Exercices étudiants

1. Ajoutez un tool en lecture seule et ses scopes.
2. Ajoutez un test de rôle refusé et un test de scope manquant.
3. Ajoutez un contrôle d'accès à une ressource spécifique.
4. Ajoutez une approbation expirante liée au hash des paramètres.
5. Ajoutez un audit structuré qui n'enregistre aucune donnée secrète.
6. Proposez une policy-as-code équivalente et comparez les tests.
