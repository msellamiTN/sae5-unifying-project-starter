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


## Exemple fil rouge — découvrir le besoin d'une application Agentic AI

Ne commencez pas par « nous allons créer trois agents ». Commencez par vérifier si le problème justifie une automatisation assistée par agents.

| Scénario | Problème à investiguer | Questions terrain | Indicateur de valeur |
|---|---|---|---|
| CampusFlow | Recherche et réservation de salles fragmentées | Qui tient le planning ? Comment gérer conflits et annulations ? | Temps de traitement, conflits de réservation |
| StudentPulse | Synthèses académiques longues à préparer | Quelles sources sont autorisées ? Qui valide une synthèse ? | Temps de préparation, exactitude des références |
| GreenCampus | Alertes énergétiques difficiles à investiguer | Quelles télémétries existent ? Qui peut agir sur les équipements ? | Délai d'investigation, pertinence des alertes |

### Mini-cas : GreenCampus

Un opérateur reçoit des alertes issues de capteurs. L'équipe vérifie les faux positifs, la fréquence des alertes, la disponibilité des données et le processus actuel d'investigation. Elle détermine si une chaîne d'agents apporte une valeur supérieure à un simple tableau de bord avec règles déterministes.

**Activité :** conduire au moins deux entretiens simulés ou réels, dresser une carte des acteurs (opérateur, responsable énergie, équipe IT, responsable bâtiment), puis écrire une problématique sans présupposer l'usage d'un LLM.

**Livrables supplémentaires :** carte des acteurs et processus actuel, hypothèses sur l'autonomie acceptable, liste des actions interdites à l'agent, critères de succès mesurables.

**Point de vigilance :** identifier dès la découverte les actifs sensibles, les décisions à impact, les personnes responsables et les frontières de confiance. Voir [le threat modeling AgentSecOps](../agentic-engineering/security-devsecops.md).
