# Scénario C — GreenCampus : suivi énergétique et détection d'anomalies (hybride GLSI + IADS)

## 0. Brief du projet

Un campus veut mieux comprendre la consommation énergétique de certains bâtiments et détecter des comportements inhabituels afin d'aider les équipes techniques à investiguer. Le projet simule des capteurs ou compteurs ; il ne prétend pas représenter des mesures réelles.

**Produit cible :** générateur de télémétrie synthétique, ingestion, stockage de séries temporelles, API/tableau de bord, détection de règles ou anomalies et alertes destinées à un opérateur humain.

**MVP :** trois bâtiments simulés, plusieurs points de mesure, ingestion horodatée, validation, agrégations, visualisation et détection d'anomalies simples.  
**Stack possible :** Python, FastAPI, PostgreSQL/TimescaleDB ou stockage simple, Pandas, scikit-learn optionnel, Docker Compose, pytest et GitHub Actions.

## Phase 00 — Orientation et équipe

1. Constituez quatre rôles : coordination produit, backend/ingestion, data/analytics, qualité/DevSecOps.
2. Créez le dépôt et les répertoires `simulator/`, `ingestion/`, `api/`, `analytics/`, `tests/`, `docs/`, `infra/`.
3. Définissez les règles de données : télémétrie synthétique, horodatage UTC, unités explicites, aucun identifiant personnel.
4. Définissez la DoD : message ingéré, validé, persisté, visible et testé ; alerte expliquée ; pipeline reproductible.
5. Créez le board et attribuez les responsabilités.
6. **Preuve :** dépôt, structure, rôles, DoD.

## Phase 01 — Découverte

1. Écrivez le problème : « Les équipes ne disposent pas toujours d'une vue consolidée et exploitable de la consommation et des événements inhabituels. »
2. Identifiez opérateur, responsable énergie, direction, équipe IT et propriétaire des bâtiments.
3. Préparez les questions : quelles décisions sont prises ? à quelle fréquence ? quelles unités ? quelle granularité ? quels événements expliquent les pics ? quelles interventions sont possibles ?
4. Distinguez mesure réelle, donnée simulée, estimation et hypothèse.
5. Décrivez le flux actuel et le flux cible : capteur/compteur → collecte → validation → stockage → indicateur → investigation.
6. Définissez la valeur attendue : visibilité, délai de détection ou réduction d'investigations inutiles ; ne promettez pas une économie d'énergie non mesurée.

**Livrables :** problem statement, acteurs, flux AS-IS/TO-BE, hypothèses, risques.

## Phase 02 — Exigences

1. Définissez les entités : Building, Meter, Reading, Alert, Acknowledgement.
2. Spécifiez les champs : meter_id, timestamp UTC, value, unit, quality/status et source_version.
3. Définissez les règles de validation : unité connue, timestamp valide, valeur non négative si le domaine le justifie, doublons et retard.
4. Définissez les fonctions : ingérer, consulter une période, agréger par bâtiment, afficher un événement, acquitter une alerte.
5. Définissez les exigences qualité : fraîcheur, débit attendu, latence, disponibilité, perte tolérée et conservation. Choisissez des seuils pédagogiques mesurables.
6. Définissez les critères d'anomalie : règle métier ou écart statistique ; l'alerte est une aide à l'investigation, pas un diagnostic automatique.
7. Reliez chaque exigence à un test.

**Exemple :** Given une mesure déjà reçue avec le même meter_id et timestamp, When le même message est rejoué, Then le système applique la règle d'idempotence et ne double pas l'agrégat.

**Livrables :** exigences, dictionnaire, contrat de message, critères d'acceptation.

## Phase 03 — État de l'art

1. Comparez au moins cinq approches : tableur, supervision bâtiment, base relationnelle, base time-series, plateforme IoT, règles statiques et détection statistique.
2. Comparez protocoles d'ingestion, stockage, visualisation, gestion des retards, coût et complexité opérationnelle.
3. Évaluez règles métier, seuils saisonniers, moyenne glissante et modèles d'anomalie simples.
4. Identifiez les besoins qui ne sont pas couverts par les outils existants et les intégrations nécessaires.
5. Justifiez le périmètre du MVP ; ne déployez pas de broker distribué si un générateur batch suffit pour démontrer les exigences.
6. Référencez les sources et date de consultation.

**Livrables :** comparaison, synthèse et choix de l'approche MVP.

## Phase 04 — Scrum et pilotage

1. Créez les Epics : simulateur, ingestion, persistance, API, agrégation, détection, dashboard, observabilité.
2. Priorisez le chemin vertical : générer une mesure → l'ingérer → la stocker → la consulter.
3. Définissez les critères d'acceptation de chaque story.
4. Planifiez les incréments et identifiez les dépendances entre équipes GLSI et IADS.
5. Utilisez des contrats de données partagés pour éviter que chaque sous-équipe invente son format.
6. En Sprint Review, montrez des données réellement traversant le pipeline, et pas seulement des diagrammes.

**Livrables :** backlog, contrats partagés, plan de sprint, board.

## Phase 05 — Architecture

1. Dessinez les contextes : simulateur, ingestion/API, stockage, moteur d'analyse, tableau de bord et opérateur.
2. Comparez architecture simple batch/API et architecture événementielle avec broker.
3. Choisissez selon débit, latence, tolérance à la perte, complexité et compétences disponibles.
4. Définissez les contrats : schéma JSON versionné, clé d'idempotence, timestamp UTC et unités.
5. Définissez la stratégie de persistance et de rétention ; documentez indexation et agrégations.
6. Définissez les frontières de confiance et secrets entre composants.
7. Rédigez les ADR et diagrammes de séquence, composants et déploiement.

**Flux de référence :**
```mermaid
flowchart LR
  SIM[Simulateur] --> ING[Ingestion API]
  ING --> VAL[Validation / idempotence]
  VAL --> TS[(Stockage temporel)]
  TS --> AGG[Agrégations]
  TS --> DET[Détection]
  AGG --> UI[Dashboard]
  DET --> ALERT[Alertes]
  ALERT --> OPS[Opérateur]
```

**Livrables :** diagrammes, contrat, modèle de données, ADR.

## Phase 06 — Conception hybride GLSI + IADS

1. **Partie GLSI :** définissez les endpoints d'ingestion et de consultation, l'authentification des producteurs et la gestion des erreurs.
2. Implémentez la validation de schéma, l'idempotence et le traitement des messages invalides.
3. Définissez les règles de résilience : timeout, retry borné, file de quarantaine ou journal d'erreurs selon l'architecture.
4. **Partie IADS :** définissez les agrégations temporelles, fenêtres, valeurs manquantes et méthode de détection.
5. Commencez par une règle de seuil contextualisée ou une baseline statistique ; ajoutez un modèle uniquement si un protocole de validation existe.
6. Séparez les responsabilités : le moteur produit un signal documenté ; l'opérateur décide de l'action.
7. Définissez les tests de contrat entre producteurs, ingestion, stockage et analytics.

**Livrables :** OpenAPI, schéma de message, pipeline d'analyse, règles/baseline et tests de contrat.

## Phase 07 — Préparer l'environnement

1. Installez Python, Git et Docker ; consignez les versions.
2. Créez l'environnement virtuel et verrouillez les dépendances.
3. Ajoutez Docker Compose pour API et stockage local.
4. Créez un simulateur déterministe avec graine fixe : profils journaliers, variations et quelques anomalies artificielles connues.
5. Marquez ces anomalies comme injections synthétiques destinées à tester le pipeline, pas comme vérités terrain.
6. Créez les commandes `make setup`, `make simulate`, `make up`, `make test`.
7. Vérifiez que le simulateur produit le même jeu avec la même graine.

**Livrables :** environnement, compose, simulateur, documentation.

## Phase 08 — Implémentation par incréments verticaux

1. Incrément 1 : générer un événement JSON valide et le valider localement.
2. Incrément 2 : envoyer l'événement à l'API et vérifier le code de réponse.
3. Incrément 3 : persister et relire une mesure par compteur et période.
4. Incrément 4 : traiter doublons, événements tardifs et données invalides.
5. Incrément 5 : calculer agrégations et indicateurs par bâtiment.
6. Incrément 6 : produire des alertes explicables à partir de règles ou d'une baseline.
7. Incrément 7 : afficher séries temporelles et alertes ; permettre l'acquittement.
8. À chaque étape, garder une démo reproductible avec un jeu synthétique versionné.

**Livrables :** code, API, stockage, analyses, dashboard, scripts.

## Phase 09 — Tests et qualité

1. Testez le schéma, unités, fuseaux horaires et valeurs invalides.
2. Testez l'idempotence en rejouant le même événement.
3. Testez les événements en retard et hors ordre.
4. Testez les agrégations avec un petit jeu dont le résultat attendu est calculable à la main.
5. Testez les règles d'anomalie sur des cas normaux et injectés ; mesurez faux positifs et faux négatifs sur le jeu synthétique.
6. Testez l'indisponibilité du stockage et la reprise de l'ingestion.
7. Mesurez latence, débit et mémoire avec un profil documenté.
8. Distinguez les tests logiciels de la validité de la méthode de détection.

**Livrables :** tests unitaires, intégration, résilience, performance et rapport.

## Phase 10 — DevSecOps / MLOps

1. Ajoutez CI sur Pull Request : lint, tests, validation de schéma et build.
2. Construisez des images versionnées et scannez les dépendances.
3. Versionnez simulateur, configuration, schéma et code ; conservez la traçabilité des règles/modèles.
4. Ajoutez une étape d'évaluation des alertes avant toute promotion d'une nouvelle règle ou version de modèle.
5. Définissez les gates : tests verts, taux de faux positifs mesuré, latence acceptable, revue humaine.
6. Externalisez les secrets et limitez les permissions des workflows.
7. Documentez rollback API, stockage et règles de détection.

**Livrables :** CI/CD, versionnement, rapports de scan et procédure de rollback.

## Phase 11 — Sécurité, conformité et éco-conception

1. Inventoriez les données et vérifiez si une mesure peut révéler une présence ou un comportement individuel.
2. Évitez toute donnée d'occupation nominative dans le MVP ; minimisez granularité et rétention.
3. Sécurisez producteurs, API, base et dashboard ; appliquez moindre privilège.
4. Vérifiez licences des bibliothèques, images et datasets.
5. Mesurez le coût de stockage des événements et définissez agrégation/rétention.
6. Évitez les alertes excessives et le surdimensionnement ; choisissez la fréquence d'échantillonnage utile.
7. Documentez les limites environnementales : les économies ne sont pas démontrées par la seule détection.

**Livrables :** matrice d'accès, inventaire, rétention, risques, mesures de sobriété.

## Phase 12 — Observabilité et exploitation

1. Mesurez débit d'ingestion, erreurs de validation, retard, doublons, latence API et taille du stockage.
2. Mesurez le nombre d'alertes par bâtiment et le taux d'acquittement.
3. Ajoutez logs corrélés et métriques de santé.
4. Simulez panne de stockage, perte de connectivité et reprise après redémarrage.
5. Définissez les alertes techniques séparément des alertes métier.
6. Rédigez un runbook : démarrage, diagnostic, rejouabilité, quarantaine, rétention et restauration.

**Livrables :** dashboards, alertes, runbook et rapport d'incident simulé.

## Phase 13 — Livraison et soutenance

1. Taguez une release et fournissez les instructions de lancement depuis un clone propre.
2. Lancez le simulateur, ingérez des mesures et montrez leur consultation.
3. Injectez un doublon et un événement invalide ; démontrez les protections.
4. Montrez une anomalie connue et expliquez la règle, ses limites et le traitement humain.
5. Présentez les tests, mesures de performance, sécurité et coût de stockage.
6. Expliquez pourquoi le choix d'architecture est adapté au volume démontré et dans quelles conditions il faudrait évoluer.
7. Chaque membre explique une partie de la chaîne et une limite.

**Livrables finaux :** dépôt tagué, simulateur, API, pipeline, dashboard, rapport de tests, ADR, runbook, rapport et slides.

**Critère final :** le jury peut reproduire le flux complet et vérifier la traçabilité d'une mesure jusqu'à l'indicateur ou l'alerte.
