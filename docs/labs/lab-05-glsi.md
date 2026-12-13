# LAB 05 — GLSI : API distribuée, contrat et résilience

**Objectif :** implémenter deux services qui communiquent via contrat documenté et gérer une panne. **Durée :** 3 h.

## Outils
FastAPI ou Spring Boot, OpenAPI, Docker Compose/Podman, pytest/JUnit, curl ou Bruno, OpenTelemetry optionnel.

## Scénario
`catalog-service` expose un catalogue fictif ; `academic-service` consulte ce catalogue pour construire un résumé. Données synthétiques.

## Étapes
1. Définir le contrat OpenAPI.
2. Implémenter un endpoint de lecture.
3. Valider entrées et erreurs.
4. Ajouter un timeout côté client.
5. Ajouter retry borné uniquement pour opérations idempotentes.
6. Simuler l'indisponibilité du service dépendant.
7. Vérifier l'erreur contrôlée et les logs.
8. Ajouter tests de contrat et intégration.

## Séquence
```mermaid
sequenceDiagram
 participant C as Client
 participant A as Academic API
 participant K as Catalog API
 C->>A: GET /summary
 A->>K: GET /catalog/{id}
 alt réponse valide
  K-->>A: 200 + payload
  A-->>C: 200 + summary
 else service indisponible
  K--xA: timeout
  A-->>C: erreur contrôlée
 end
```

## Livrables et preuves
OpenAPI, code des deux services, tests nominaux/négatifs, capture d'une panne contrôlée, logs corrélés, ADR sur communication synchrone/asynchrone.

## Critères
Contrat documenté, timeout borné, retry justifié, pas de retry aveugle des commandes non idempotentes, comportement dégradé expliqué.
