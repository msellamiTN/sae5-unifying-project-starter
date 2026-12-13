# 01 — Découverte et analyse du problème (AA1)

## Objectifs

À l'issue du module, l'équipe sait distinguer problème, besoin et solution ; identifier les parties prenantes ; conduire une investigation ; expliciter hypothèses, contraintes et risques.

## 1. Problème, besoin, solution

- **Problème :** situation actuelle observable qui crée une difficulté.
- **Besoin :** changement ou capacité attendue par un acteur.
- **Solution :** réponse envisagée, qui doit être comparée à des alternatives.

Exemple de formulation faible : « Nous devons faire une application IA de gestion des absences. »

Formulation plus utile : « Les responsables ne disposent pas d'une vue consolidée et actualisée des absences ; les écarts entre sources rendent les rapports lents et difficiles à vérifier. »

La deuxième formulation reste à confirmer par entretiens et éléments factuels.

## 2. Investigation terrain

Préparer un guide d'entretien :
- Comment l'activité est-elle réalisée actuellement ?
- Quels outils et fichiers sont utilisés ?
- Où se produisent les erreurs ou délais ?
- Quelle décision dépend de cette information ?
- Quelle donnée est disponible, qui en est propriétaire ?
- Quelles règles métier s'appliquent ?
- Quelles données sont sensibles ?
- Comment la réussite serait-elle mesurée ?

Trianguler : entretien, observation, documents, journaux, échantillons de données et mesures. Distinguer faits, interprétations et inconnues.

## 3. Parties prenantes

Construire un registre avec rôle, attente, influence, disponibilité, données et mode de consultation. Ne pas supposer que le commanditaire représente tous les utilisateurs.

## 4. Contraintes, hypothèses et risques

- Hypothèse : proposition à confirmer.
- Contrainte : condition imposée et vérifiable.
- Risque : événement incertain et impact potentiel.

Exemple : « Une API source sera accessible » est une hypothèse tant qu'un accès et un test n'ont pas été réalisés.

## 5. Atelier en classe

Pour le cas Smart Campus, produire :
1. une problématique de 100 à 150 mots ;
2. une carte des parties prenantes ;
3. dix questions d'entretien ;
4. cinq faits prouvés et cinq inconnues ;
5. cinq exigences candidates ;
6. trois risques initiaux.

## Exemple de carte d'investigation

```mermaid
flowchart TD
  P[Problème observé] --> U[Utilisateurs]
  P --> D[Données et sources]
  P --> C[Processus actuel]
  U --> I[Entretiens]
  D --> Q[Profilage / qualité]
  C --> O[Observation]
  I --> E[Éléments probants]
  Q --> E
  O --> E
  E --> S[Problématique validée]
```

## Sortie attendue

Un problem statement relu par le commanditaire, les parties prenantes, les hypothèses, contraintes, risques et la trace des investigations. La solution technique reste ouverte.
