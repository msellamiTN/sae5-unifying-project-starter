# 11 — Conformité, licences, éthique et éco-conception (AA2)

## Revue de conformité
Inventorier données personnelles, finalités, propriétaires, accès, rétention, sous-traitants, transferts, licences et modèles utilisés. Identifier les questions à faire valider par le DPO/responsable juridique. Cette leçon n'est pas un avis juridique.

| Actif | Source/propriétaire | Finalité | Sensibilité | Licence/droits | Rétention | Contrôle |
|---|---|---|---|---|---|---|
| demo.csv | Dataset synthétique | TP | Non personnel à confirmer | Créé pour le TP | Durée du TP | Accès dépôt |

## Licences
Vérifier code, packages, modèles et datasets. Consigner nom, version, licence, URL, modifications et obligations de redistribution.

## Éco-conception mesurable
Mesurer CPU, mémoire, durée des jobs, stockage, transferts, taille d'images, fréquence de calcul et coût. Comparer avant/après dans des conditions similaires. Réduire recalculs, rétention, duplication, transferts et complexité si le besoin reste satisfait.

## Guided practice
1. Inventorier les actifs.
2. Identifier données, finalités et droits.
3. Lister risques et contrôles.
4. Produire un SBOM si pertinent.
5. Mesurer une baseline de consommation.
6. Proposer trois optimisations.
7. Re-mesurer et documenter les compromis.

```mermaid
flowchart LR
 SRC[Source autorisée] --> ING[Ingestion]
 ING --> CLS[Classification]
 CLS --> PROC[Traitement minimal]
 PROC --> DB[(Stockage contrôlé)]
 DB --> ACC[Accès par rôle]
 DB --> RET[Politique de rétention]
 AUD[Journal d'audit] -.-> ACC
```
