# LAB 03 — Architecture alternatives, Mermaid & ADR

**Objectif :** comparer des architectures et défendre une décision. **Durée :** 3 h.

## Outils
Mermaid, draw.io/diagrams.net, PlantUML ou C4, Markdown ADR, tableur.

## Étapes
1. Extraire 5 à 8 drivers depuis les exigences.
2. Proposer deux alternatives plausibles.
3. Dessiner contexte et composants pour chaque alternative.
4. Lister risques, dépendances et conséquences.
5. Définir critères et poids avant de noter.
6. Écrire un ADR.
7. Faire une revue croisée.

## Matrice illustrative (notes à remplacer)
| Critère | Poids | Monolithe modulaire | Services |
|---|---:|---:|---:|
| Simplicité exploitation | 3 | 5 | 2 |
| Déploiement indépendant | 2 | 2 | 5 |
| Cohésion métier | 3 | 4 | 4 |
| Résilience par domaine | 2 | 2 | 4 |

Score indicatif : `Σ poids_i × note_i`. Le score éclaire la discussion, il ne remplace pas les contraintes éliminatoires ni les preuves.

## Diagramme
```mermaid
flowchart LR
 U[Utilisateur] --> EDGE[Entrée applicative]
 EDGE --> APP[Application métier]
 APP --> DB[(Stockage)]
 APP --> EXT[Système externe]
```

## Export SVG
Conserver la source Mermaid ou draw.io dans Git. Exporter SVG, vérifier lisibilité, contraste et absence de clipping. Ne pas éditer uniquement le SVG sans mettre à jour la source.

## Livrables
Deux alternatives, matrice pondérée, ADR accepté, diagrammes contexte/composants/déploiement.
