# LAB 01 — Discovery interview & problem framing

**Objectif :** transformer une demande vague en problème investigable. **Durée :** 2 h.

## Outils
GitHub Issues/Projects, Markdown, draw.io ou Mermaid, tableur faits/hypothèses/inconnues.

## Scénario
Un commanditaire dit : « Nous voulons une plateforme intelligente pour améliorer le pilotage de notre université. » Ne choisissez aucune technologie avant l'investigation.

## Étapes guidées
1. Créer une issue « Discovery — questions au commanditaire ».
2. Identifier six parties prenantes et leur pouvoir de décision.
3. Préparer dix questions ouvertes sur processus, données, irritants et décisions.
4. Simuler l'entretien si aucun commanditaire n'est disponible ; marquer les réponses comme hypothèses.
5. Construire un registre faits / hypothèses / inconnues.
6. Écrire un problem statement de 100–150 mots.
7. Identifier trois mesures possibles et leur source de vérité.

## Questions types
Quelle décision est difficile ? Quel délai actuel ? Quelle source fait autorité ? Quels écarts sont observés ? Qui peut consulter quelles informations ? Comment mesurer la réussite ?

## Diagramme
```mermaid
flowchart TD
 CMD[Commanditaire] --> INT[Entretien]
 INT --> ACT[Acteurs et attentes]
 INT --> PROC[Processus actuel]
 INT --> DATA[Sources de données]
 ACT --> PROB[Problème consolidé]
 PROC --> PROB
 DATA --> PROB
 PROB --> VALID[Validation et inconnues]
```

## Captures à fournir
Board GitHub Project, issue d'entretien anonymisée, diagramme Mermaid rendu. Les captures doivent provenir de votre propre exécution.

## Livrables
`docs/discovery/problem-statement.md`, `stakeholders.md`, `evidence-register.csv`.

## Critères de réussite
Le problème ne présuppose pas la solution ; faits et hypothèses sont séparés ; parties prenantes identifiées ; formulation validable.
