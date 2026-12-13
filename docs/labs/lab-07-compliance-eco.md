# LAB 07 — Compliance, licences et eco-design

**Objectif :** réaliser une revue des données, licences, risques et impacts mesurables. **Durée :** 2 h.

## Outils
Registre données/licences, GitHub dependency graph, SBOM tool, Trivy ou équivalent, tableur de mesures.

## Étapes
1. Inventorier données, code, packages, modèles et services externes.
2. Identifier propriétaire, finalité, droits, sensibilité et rétention.
3. Vérifier licences des dépendances, modèles et datasets.
4. Identifier flux, acteurs et droits d'accès.
5. Définir contrôles et questions à faire valider par les responsables compétents.
6. Mesurer référence : durée job, CPU/mémoire, stockage, transferts, taille image.
7. Proposer trois optimisations.
8. Mesurer à nouveau dans des conditions comparables.
9. Documenter compromis et risques résiduels.

## Flux de données
```mermaid
flowchart LR
 SRC[Source autorisée] --> ING[Ingestion]
 ING --> CLASS[Classification]
 CLASS --> PROC[Traitement minimal]
 PROC --> STORE[(Stockage contrôlé)]
 STORE --> ACCESS[Accès par rôle]
 STORE --> RET[Politique rétention]
 AUD[Audit] -.-> ACCESS
```

## Livrables
Matrice données/licences, registre de risques, mesures avant/après, décisions d'optimisation, questions de conformité et validations requises.

## Limite
Le TP identifie et documente les enjeux ; il ne remplace pas un avis juridique, DPO ou validation réglementaire du contexte réel.
