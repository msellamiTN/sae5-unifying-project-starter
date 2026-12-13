# Scénario B — StudentPulse : analyse des besoins d'accompagnement (IADS)

## 0. Brief du projet

Une équipe pédagogique souhaite mieux comprendre certains facteurs associés aux difficultés rencontrées par les étudiants et disposer d'indicateurs fiables pour organiser un accompagnement humain. Le projet **ne doit jamais automatiser une décision académique** (admission, exclusion, note, sanction ou orientation).

**Produit cible :** pipeline reproductible sur données synthétiques/autorisées, tableau d'indicateurs et, si les données et la justification le permettent, prototype expérimental de repérage de situations à examiner par un humain.

**MVP :** dictionnaire de données, validation qualité, analyse exploratoire, baseline, protocole d'évaluation, rapport d'erreurs, API ou rapport de restitution.  
**Stack possible :** Python 3.12, Pandas, scikit-learn, pytest, Jupyter, FastAPI et MLflow optionnel.

## Phase 00 — Orientation et équipe

1. Formez quatre rôles complémentaires : coordination/produit, data engineering, data science/évaluation, qualité/industrialisation.
2. Créez le dépôt et les dossiers `data/raw`, `data/processed`, `notebooks`, `src`, `tests`, `reports`, `models`, `docs`.
3. Ajoutez une règle stricte : aucune donnée nominative réelle dans Git, notebooks, issues ou captures.
4. Définissez la Definition of Done : provenance documentée, pipeline reproductible, baseline, métriques interprétées, limites, revue de code et rapport.
5. Choisissez un canal de décision pour les hypothèses concernant la cible et les usages.
6. **Preuve :** dépôt, rôles, règles de données et DoD.

## Phase 01 — Découvrir le besoin

1. Formulez le problème sans supposer qu'un modèle ML est nécessaire : « Les équipes ne disposent pas toujours d'indicateurs consolidés pour comprendre les besoins d'accompagnement. »
2. Identifiez les utilisateurs et décideurs : étudiant, enseignant, responsable pédagogique, service d'accompagnement, DPO ou référent données.
3. Interrogez les acteurs sur les décisions réellement prises, les signaux disponibles, les erreurs coûteuses et les interventions possibles.
4. Définissez les usages acceptables et interdits. L'aide doit rester explicable, contestable et supervisée par une personne habilitée.
5. Identifiez les données nécessaires, leurs propriétaires, leur provenance et les autorisations d'usage. Si aucun jeu réel n'est autorisé, utilisez un jeu synthétique explicitement marqué comme tel.
6. Écrivez le problème, les utilisateurs, la valeur attendue et les inconnues. Ne confondez pas corrélation et cause.

**Livrables :** problem statement, stakeholder map, usage policy, inventaire initial des sources et inconnues.

**Contrôle :** l'équipe peut expliquer pourquoi une simple analyse descriptive peut être préférable à un modèle.

## Phase 02 — Exigences et critères de réussite

1. Définissez les besoins fonctionnels : importer un jeu de données, valider son schéma, produire des indicateurs, comparer des périodes, générer un rapport.
2. Définissez le besoin expérimental éventuel : estimer une cible clairement définie à une date donnée, avec une action humaine en aval.
3. Définissez l'unité d'observation (étudiant-période, par exemple), la cible, l'horizon temporel et la population concernée. Ne laissez aucun de ces éléments implicites.
4. Définissez les critères de qualité : taux de valeurs manquantes, doublons, cohérence, fraîcheur, provenance et règles de validation.
5. Choisissez les métriques avant de comparer les modèles : selon l'usage, précision, rappel, F1, PR-AUC, calibration et coût des faux positifs/faux négatifs. Justifiez les seuils.
6. Définissez des exigences de reproductibilité, explicabilité, protection des données, temps de traitement et audit.
7. Reliez chaque exigence à un test ou une preuve.

**Exemple d'acceptation :** Given un fichier avec une colonne obligatoire absente, When le pipeline démarre, Then il s'arrête avec un message qui identifie le champ manquant et ne produit pas de dataset silencieusement incomplet.

**Livrables :** exigences, dictionnaire de données, définition de cible, protocole d'évaluation préliminaire.

## Phase 03 — État de l'art et choix méthodologiques

1. Comparez au moins cinq approches : reporting descriptif, règles métier explicites, régression/logistique, arbre de décision, modèles plus complexes si justifiés.
2. Recherchez des références scientifiques et documentations reconnues sur l'évaluation, les biais, la calibration et les usages décisionnels sensibles.
3. Évaluez chaque approche selon interprétabilité, besoin de données, coût, robustesse, facilité de validation et risque de mauvaise utilisation.
4. Définissez une baseline naïve (DummyClassifier ou règle majoritaire) avant tout modèle candidat.
5. Documentez pourquoi un modèle plus complexe pourrait apporter une valeur mesurable ; sinon, restez sur l'analyse descriptive.
6. Produisez une synthèse avec références, limites et date de consultation.

**Livrables :** matrice comparative, références, choix de baseline et justification.

**Contrôle :** aucune architecture ML n'est retenue uniquement parce qu'une bibliothèque la rend disponible.

## Phase 04 — Pilotage Scrum

1. Décomposez le travail en Epics : gouvernance des données, ingestion, qualité, EDA, baseline, évaluation, restitution, industrialisation.
2. Créez des User Stories avec critères d'acceptation et jeux de tests.
3. Ajoutez des tâches de validation de provenance et de prévention des fuites de données comme tâches bloquantes.
4. Planifiez les sprints par incréments démontrables : import/validation, rapport descriptif, baseline, évaluation, packaging.
5. Tenez un journal d'expériences : hypothèse, données/version, split, paramètres, métriques, résultat et décision.
6. En revue, présentez les résultats négatifs et les limites aussi clairement que les résultats positifs.

**Livrables :** backlog, sprint plan, journal d'expériences, décisions.

## Phase 05 — Architecture Data & AI

1. Dessinez le flux : sources autorisées → zone brute → validation → données préparées → analyse/features → expérimentation → rapport/API.
2. Comparez une solution simple locale/batch à une plateforme distribuée. Pour un petit jeu de données pédagogique, privilégiez le choix le plus simple qui satisfait les exigences.
3. Définissez la séparation entre code, données, configuration, modèles et rapports.
4. Documentez les transformations et la provenance de chaque variable.
5. Définissez le versionnement des datasets/échantillons et des modèles sans publier de données sensibles.
6. Rédigez des ADR sur le stockage, l'outillage, le split d'évaluation et la décision d'utiliser ou non du ML.
7. Produisez diagrammes de flux, composants et déploiement.

**Livrables :** architecture, data lineage, ADR, stratégie de versionnement.

## Phase 06 — Spécialisation IADS : données, expérimentation et modèle

1. Créez un schéma de données explicite avec types, unités, valeurs autorisées, sensibilité et règles de qualité.
2. Construisez un script d'ingestion déterministe ; gardez la donnée source inchangée et écrivez les sorties préparées dans un répertoire séparé.
3. Profilez valeurs manquantes, doublons, distributions, catégories rares, incohérences et valeurs extrêmes.
4. Faites une EDA qui répond à des questions métier ; ajoutez des graphiques lisibles et commentez les limites de chaque observation.
5. Définissez le split avant le training. Utilisez un split temporel ou par groupe si les observations d'une même personne ou période risquent de se retrouver dans train et test.
6. Construisez une baseline simple ; mesurez les métriques choisies et enregistrez le résultat.
7. Construisez un seul modèle candidat à la fois. Comparez-le à la baseline sur le même protocole.
8. Analysez la matrice de confusion, les faux positifs/faux négatifs, la calibration et les sous-groupes pertinents lorsque les données et le cadre le permettent.
9. Documentez l'incertitude, les biais possibles et les limites de généralisation.
10. Si le modèle ne bat pas la baseline de façon utile et robuste, concluez qu'il n'est pas justifié.

**Livrables :** pipeline, notebook/script EDA, baseline, rapport d'évaluation, Model Card.

**Contrôle :** aucun prétraitement appris sur l'ensemble complet avant le split ; pas de fuite de cible.

## Phase 07 — Préparer l'environnement reproductible

1. Installez Python et Git ; consignez les versions.
2. Créez un environnement virtuel et verrouillez les dépendances.
3. Organisez les modules dans `src/` ; gardez les notebooks pour l'exploration, pas pour cacher toute la logique métier.
4. Créez `config.yaml` ou variables explicites pour chemins, colonnes, graine aléatoire et seuils.
5. Créez un dataset synthétique déterministe avec un script ; marquez clairement qu'il ne représente pas une population réelle.
6. Ajoutez un Makefile ou scripts équivalents : `make setup`, `make data`, `make test`, `make report`.
7. Vérifiez qu'un clone propre reproduit les mêmes sorties à configuration égale.

**Livrables :** environnement, script de génération, configuration, commandes reproductibles.

## Phase 08 — Implémentation par incréments

1. Incrément 1 : valider le schéma et rejeter les fichiers invalides.
2. Incrément 2 : calculer les statistiques descriptives et produire un rapport.
3. Incrément 3 : construire le split et la baseline ; enregistrer les métriques.
4. Incrément 4 : entraîner un modèle candidat dans un pipeline qui évite les fuites.
5. Incrément 5 : générer le rapport d'erreurs et la Model Card.
6. Incrément 6 (optionnel) : exposer une API de score avec validation d'entrée et message de non-usage décisionnel.
7. Versionnez les données synthétiques, la configuration et le code ; ne versionnez pas de données personnelles.
8. Pour chaque incrément, ajoutez tests, documentation et revue.

**Livrables :** code source, scripts, artefacts expérimentaux autorisés, API optionnelle.

## Phase 09 — Tests et qualité

1. Testez le schéma, les types, valeurs interdites, doublons et cas manquants.
2. Testez les transformations avec petits exemples dont le résultat attendu est connu.
3. Testez le split pour vérifier l'absence de chevauchement interdit entre train et test.
4. Testez la reproductibilité des résultats à graine et versions fixes.
5. Ajoutez des tests de non-régression sur métriques ou distributions avec tolérances justifiées.
6. Vérifiez l'API si elle existe : entrées invalides, champs manquants, réponses, erreurs et accès.
7. Produisez un rapport distinguant tests logiciels, qualité des données et validité scientifique.

**Contrôle :** le rapport ne présente pas un score de test comme preuve de validité sur toute population.

## Phase 10 — MLOps et CI/CD

1. Construisez un pipeline CI : installation, format/lint, tests, validation de données synthétiques, exécution baseline.
2. Ajoutez l'enregistrement des paramètres, versions et métriques ; MLflow est optionnel si sa complexité est justifiée.
3. Séparez entraînement expérimental et promotion d'un modèle.
4. Définissez des gates : schéma valide, tests verts, métriques minimales pré-définies, revue humaine et Model Card.
5. Ne déployez jamais automatiquement un modèle uniquement parce que le pipeline a réussi.
6. Si API : construisez une image reproductible, scannez les dépendances et stockez les secrets hors du dépôt.
7. Documentez comment retirer un modèle et revenir à une version précédente.

**Livrables :** workflow CI, journal d'expériences, critères de promotion, procédure rollback.

## Phase 11 — Gouvernance, conformité et éco-conception

1. Inventoriez chaque variable, sa source, sa finalité, sa sensibilité, sa base d'autorisation et sa durée de conservation.
2. Utilisez des données synthétiques ou explicitement autorisées ; pseudonymisation ne signifie pas anonymisation.
3. Évaluez les risques de biais, d'exclusion, de stigmatisation et de réutilisation hors contexte.
4. Définissez une supervision humaine réelle : accès au contexte, possibilité de contester, pas de décision automatique.
5. Documentez licences des données, du code et des modèles.
6. Réduisez les calculs inutiles : baseline d'abord, échantillonnage raisonné, arrêt des entraînements inutiles, suivi des ressources.
7. Produisez une fiche de risques et une Model Card avec usages prévus/interdits.

**Contrôle :** l'équipe peut expliquer les conséquences possibles d'un faux positif et d'un faux négatif.

## Phase 12 — Observabilité et exploitation

1. Surveillez les erreurs d'ingestion, volumes, valeurs manquantes, distributions et durée du pipeline.
2. Si modèle en service, mesurez latence, taux d'erreur et dérive des entrées ; ne confondez pas drift et perte de performance.
3. Mesurez la performance réelle uniquement lorsque les labels fiables sont disponibles et que le délai d'observation est écoulé.
4. Définissez les seuils d'alerte, les responsables et les actions associées.
5. Documentez le traitement des données invalides, l'arrêt du service et la reprise.
6. Écrivez un runbook et un plan de retrait du modèle.

**Livrables :** tableau de bord ou rapport de monitoring, alertes, runbook, procédure de retrait.

## Phase 13 — Livraison et soutenance

1. Rejouez le pipeline depuis un clone propre avec le jeu synthétique fourni.
2. Présentez le problème, les sources, la qualité, les hypothèses et les décisions.
3. Montrez les résultats de la baseline avant le modèle candidat.
4. Expliquez le protocole de split, les métriques, les erreurs, les limites et les usages interdits.
5. Démontrez la reproductibilité et les tests.
6. Présentez les preuves de gouvernance, sécurité, licences et sobriété.
7. Chaque membre doit expliquer une décision et une limite.

**Livrables finaux :** dépôt tagué, pipeline, dataset synthétique, rapport EDA, rapport d'évaluation, Model Card, runbook, rapport et slides.

**Critère final :** le jury peut reproduire l'expérience et comprendre pourquoi les résultats ne justifient pas (ou justifient sous conditions) un usage limité et supervisé.
