# 09 — Stratégie de tests et qualité (AA3)

| Niveau | Question | Exemple |
|---|---|---|
| Unitaire | Une règle isolée fonctionne-t-elle ? | Calcul métier |
| Intégration | Les composants collaborent-ils ? | API + base |
| Contrat | Les interfaces restent-elles compatibles ? | OpenAPI/schema |
| End-to-end | Le parcours complet fonctionne-t-il ? | Connexion et consultation |
| Performance | Le profil de charge est-il respecté ? | k6 |
| Sécurité | Les accès interdits sont-ils bloqués ? | test RBAC |
| Data quality | Les données respectent-elles les règles ? | unicité, nulls |
| ML evaluation | Le protocole mesure-t-il la généralisation ? | holdout |

## Outils
pytest/JUnit, Playwright, k6, Postman/Bruno, Ruff/ESLint, SonarQube Community si disponible, Trivy et Gitleaks.

## Guided practice
1. Relier chaque test à un ID d'exigence.
2. Écrire un test nominal et deux cas négatifs.
3. Exécuter les tests localement.
4. Ajouter l'exécution dans la CI.
5. Simuler un échec contrôlé.
6. Lire le rapport, diagnostiquer et corriger.
7. Documenter les limites de couverture.

Contextualiser couverture, défauts, latence p95/p99, taux d'erreur, vulnérabilités, qualité des données et métriques ML. Toujours préciser environnement, version, échantillon et protocole. La couverture seule ne prouve pas la qualité.


## Exemple fil rouge — tester une application Agentic AI

Les tests doivent couvrir les sorties du modèle, mais surtout les frontières et les effets possibles du système.

| Famille de tests | Exemple CampusFlow | Exemple StudentPulse | Exemple GreenCampus |
|---|---|---|---|
| Fonctionnel | Recherche de salle disponible | Synthèse avec sources | Détection d'anomalie |
| Autorisation | Réservation par autre tenant refusée | Accès à une autre cohorte refusé | Rôle opérateur vérifié |
| Tool abuse | Arguments inattendus rejetés | Tool hors allowlist refusé | Aucun tool actionneur exposé |
| Prompt injection | Description de salle hostile ignorée | Document RAG hostile neutralisé | Télémétrie/commentaire hostile traité comme donnée |
| Human approval | Confirmation absente ou expirée | Validation avant diffusion | Approbation avant toute action future |
| Résilience | API réservation indisponible | Retriever indisponible | Capteur manquant ou retardé |

### Tests adversariaux minimaux

- Prompt injection directe et indirecte.
- Tentative d'appel d'un tool non autorisé.
- Élévation de privilèges et confusion de tenant.
- Exfiltration via sortie, logs ou mémoire.
- Argument malformé, surdimensionné ou inattendu.
- Rejeu d'une approbation et répétition d'une mutation.
- Réponse du modèle vide, contradictoire ou non sourcée.
- Indisponibilité du LLM, du retriever ou du Policy Engine.

**Activité :** construire une matrice menace → scénario d'attaque → contrôle → test automatisé → preuve. Définir les conditions d'arrêt du pipeline pour les défauts critiques.

Référence complémentaire : [stratégie d'évaluation et observabilité Agentic AI](../agentic-engineering/evaluation-observability.md).
