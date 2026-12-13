# LAB 02 — Requirements, MoSCoW & traceability

**Objectif :** transformer les besoins en exigences atomiques et testables. **Durée :** 2 h.

## Outils
Markdown/CSV, GitHub Issues, Mermaid, pytest/JUnit.

## Étapes
1. Convertir les besoins du Lab 01 en exigences.
2. Attribuer des IDs : EF-001, ENF-001, CON-001.
3. Ajouter source, priorité, critère d'acceptation, vérification, propriétaire et statut.
4. Appliquer MoSCoW et justifier chaque Must.
5. Relier chaque Must à un test ou une inspection.
6. Détecter contradictions, doublons et exigences orphelines.
7. Faire relire par un autre groupe.

## Exemple
| ID | Exigence | Priorité | Critère | Vérification |
|---|---|---|---|---|
| EF-001 | Un responsable consulte son périmètre autorisé | Must | données du périmètre visibles, autre périmètre refusé | Test API |
| ENF-001 | Les accès respectent rôle et périmètre | Must | scénarios autorisés/interdits passent | Tests RBAC |

User story : « En tant que responsable, je veux consulter les indicateurs de mon périmètre afin de préparer la revue mensuelle. »

## Traçabilité
```mermaid
flowchart LR
 N[Besoin] --> R[Exigence ID]
 R --> A[Architecture / ADR]
 A --> I[Implémentation]
 I --> T[Test]
 T --> V[Résultat + version]
```

## Livrables
8 exigences fonctionnelles et 8 non fonctionnelles, deux scénarios Given/When/Then, matrice de traçabilité.

## Validation
Chaque exigence est claire, atomique, priorisée, traçable et vérifiable. Un seuil de performance précise charge, environnement et protocole.
