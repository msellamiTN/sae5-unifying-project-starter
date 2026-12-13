# 02 — Ingénierie des exigences (AA1 → AA2 → AA3)

## Types d'exigences

- Métier : objectif ou résultat recherché.
- Fonctionnelle : service ou comportement attendu.
- Non fonctionnelle : qualité attendue, par exemple performance, sécurité, disponibilité, maintenabilité.
- Contrainte : limite imposée, technique, juridique, organisationnelle ou économique.

## Rédiger de manière vérifiable

Mauvais : « Le système doit être rapide. »

Mieux : « Sous le profil de charge P défini dans le plan de test, le percentile 95 de la latence des opérations de consultation doit être inférieur au seuil T convenu. »

La charge, l'environnement, le seuil et les données doivent être définis avant la validation.

## Modèle de registre

| ID | Exigence | Type | Source | Priorité | Critère d'acceptation | Vérification | Statut |
|---|---|---|---|---|---|---|---|
| EF-001 | Un utilisateur autorisé consulte son dossier | Fonctionnelle | Entretien U1 | Must | Scénario accepté | Test API/UI | À faire |
| ENF-001 | Les accès non autorisés sont refusés | Sécurité | DSI | Must | Cas négatifs refusés | Test d'accès | À faire |

## MoSCoW

Must = indispensable au périmètre minimal ; Should = important ; Could = optionnel ; Won't = exclu de la version actuelle. La priorité doit refléter la valeur et les risques, non le désir du développeur.

## User story et critères d'acceptation

```text
En tant que [rôle],
je veux [capacité],
afin de [valeur / résultat].
```

Exemple :

```gherkin
Feature: Consultation d'un indicateur
  Scenario: utilisateur autorisé
    Given un responsable authentifié
    And autorisé sur le périmètre concerné
    When il demande l'indicateur du semestre
    Then le système retourne les données agrégées du périmètre
    And la source et la date de mise à jour sont visibles
```

## Traçabilité

Une exigence relie : source → besoin → conception → code/configuration → test → résultat → version livrée. Une matrice de traçabilité permet de repérer les exigences non conçues, non testées ou modifiées sans analyse d'impact.

## Atelier

Rédiger au moins huit exigences fonctionnelles et huit non fonctionnelles. Pour chacune : origine, priorité, critère d'acceptation et méthode de vérification. Faire relire par une personne jouant le rôle du commanditaire.


## Exemple fil rouge — exigences d'une application Agentic AI

Les exigences doivent couvrir les agents, les outils et les contrôles autour du modèle. Une exigence « l'agent doit être intelligent » n'est ni testable ni acceptable.

| ID | Scénario | Exigence vérifiable (exemple) | Vérification |
|---|---|---|---|
| CF-SEC-01 | CampusFlow | Une réservation ne peut être créée sans approbation explicite liée à la demande et à son contenu | Test API : absence, expiration et altération de l'approbation |
| SP-DATA-01 | StudentPulse | Une requête hors du périmètre autorisé ne retourne aucune donnée individuelle | Tests d'autorisation négatifs |
| GC-SAFE-01 | GreenCampus | L'agent ne possède aucune capacité d'appel direct aux actionneurs physiques | Inspection des tools + test d'intégration |

### Exigences Agentic AI à ajouter au registre

- **Identité :** chaque utilisateur et service possède une identité vérifiable.
- **Autorisation :** chaque appel d'outil est contrôlé côté serveur selon principal, rôle, scope et ressource.
- **Validation :** arguments d'outils validés par schéma strict ; champs inconnus rejetés.
- **Traçabilité :** chaque appel et décision de policy possède un identifiant de corrélation et une trace d'audit minimisée.
- **Résistance aux entrées hostiles :** les instructions contenues dans des documents récupérés ne peuvent pas modifier les politiques système.
- **Maîtrise des actions :** les mutations sont bloquées ou soumises à approbation selon leur impact.
- **Limites :** l'agent doit pouvoir s'abstenir lorsque les preuves ou permissions manquent.

**Activité :** écrire pour votre scénario 5 exigences fonctionnelles, 5 exigences de sécurité et 3 exigences de qualité spécifiques aux agents. Associer à chacune un critère d'acceptation et un test négatif.

**Livrable :** registre enrichi et matrice de traçabilité exigence → composant → test → preuve. Voir [CampusFlow](../scenarios/campusflow.md), [StudentPulse](../scenarios/studentpulse.md) et [GreenCampus](../scenarios/greencampus.md).
