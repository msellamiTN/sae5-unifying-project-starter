# Scénario A — CampusFlow : réservation de salles et disponibilité (GLSI)

## 0. Brief du projet

Une université souhaite permettre aux enseignants et aux responsables pédagogiques de consulter les salles disponibles et de réserver une salle selon des règles explicites. Aujourd'hui, les disponibilités peuvent être dispersées entre des fichiers et des échanges manuels. **Cette situation est un contexte pédagogique à vérifier**, pas un fait établi sur un établissement réel.

**Produit cible :** une application web/API permettant de consulter les disponibilités, créer/annuler une réservation, empêcher les doubles réservations et administrer les ressources.

**Utilisateurs :** enseignant, gestionnaire de salles, administrateur.  
**Périmètre MVP :** salles, créneaux, réservation, rôles, historique, tests et déploiement reproductible.  
**Hors périmètre initial :** paiement, application mobile native, synchronisation avec tous les calendriers institutionnels.

**Stack de référence possible :** Python 3.12 + FastAPI, PostgreSQL, pytest, Docker Compose, OpenAPI, GitHub Actions. Une autre stack est acceptable si elle est justifiée.

## Phase 00 — Orientation et équipe

1. Constituez une équipe de quatre personnes et attribuez les rôles : Product Owner/coordination, architecture/intégration, développement/API, qualité/DevSecOps. Les rôles tournent ou se complètent ; chacun doit contribuer au code et aux preuves.
2. Créez le dépôt Git, ajoutez un README avec le problème provisoire, les membres, les règles de collaboration et la façon de lancer le projet.
3. Créez les dossiers `docs/`, `src/`, `tests/`, `scripts/` et `.github/workflows/`.
4. Configurez les protections de branche si disponibles : Pull Request obligatoire, revue par un pair, CI verte.
5. Définissez une Definition of Done : code relu, tests pertinents, documentation à jour, pas de secret dans Git, démonstration reproductible.
6. **Preuve à conserver :** URL du dépôt, capture ou export du board, rôles et Definition of Done.

**Contrôle :** un autre membre clone le dépôt et retrouve les mêmes instructions de démarrage.

## Phase 01 — Découvrir le problème

1. Rédigez une hypothèse de problème sans imposer de technologie : « Les utilisateurs ne disposent pas d'une information fiable et partagée sur les salles et les créneaux disponibles. »
2. Identifiez les acteurs : demandeur, gestionnaire, administrateur, service informatique. Pour chacun, notez objectifs, irritants, décisions et données manipulées.
3. Préparez au moins huit questions d'entretien : comment une salle est-elle attribuée ? qui peut réserver ? comment gérer une annulation ? que se passe-t-il en cas de conflit ? quelles règles de priorité existent ?
4. Réalisez des entretiens/observations si un commanditaire est accessible. Sinon, marquez chaque réponse comme hypothèse pédagogique et préparez une validation ultérieure.
5. Dessinez le processus actuel (AS-IS) et le processus souhaité (TO-BE). Marquez les points de friction observés, sans inventer de mesures.
6. Définissez le problème en 100–150 mots et faites-le relire par une personne jouant le rôle du commanditaire.

**Exemple de flux :** enseignant → recherche de créneau → demande de réservation → contrôle des règles → confirmation ou refus.

**Livrables :** problem statement, stakeholder map, guide d'entretien, AS-IS/TO-BE, registre faits/hypothèses/inconnues.

**Contrôle :** le problème reste compréhensible sans citer FastAPI, PostgreSQL ou une autre solution.

## Phase 02 — Exigences vérifiables

1. Transformez les besoins en exigences avec identifiant, acteur, priorité MoSCoW, source, justification et test d'acceptation.
2. Définissez les exigences fonctionnelles minimales : consulter les salles, filtrer par capacité, voir les créneaux, réserver, annuler selon les droits, administrer une salle.
3. Définissez les règles métier : intervalles horaires, durée, capacité, statut, délai d'annulation et prévention du chevauchement. Si une règle n'est pas fournie, écrivez une hypothèse à faire valider.
4. Ajoutez les exigences non fonctionnelles : contrôle d'accès, audit, temps de réponse cible, disponibilité attendue, maintenabilité et sauvegarde. Les seuils doivent être décidés et justifiés par l'équipe.
5. Écrivez des critères Given/When/Then. Exemple : Given une salle réservée de 10:00 à 11:00, When un utilisateur demande la même salle de 10:30 à 11:30, Then le système refuse la réservation et explique le conflit.
6. Reliez chaque exigence à au moins un test ou une preuve dans une matrice de traçabilité.

**Livrables :** backlog priorisé, registre d'exigences, règles métier, critères d'acceptation, matrice de traçabilité.

**Contrôle :** un testeur peut décider objectivement si chaque exigence Must est satisfaite.

## Phase 03 — État de l'art

1. Recherchez au moins cinq produits ou approches comparables : outils de réservation, modules d'emploi du temps, calendriers partagés, développement sur mesure.
2. Pour chaque solution, collectez les mêmes critères : fonctions, rôles, intégration, sécurité, coût/licence si disponible, limites et date de consultation.
3. Séparez les informations vérifiées des hypothèses marketing et des informations indisponibles.
4. Construisez une matrice comparative et identifiez les fonctions indispensables, les différenciateurs et les risques de dépendance.
5. Déduisez ce que CampusFlow doit réellement implémenter pour son MVP ; ne reproduisez pas tout le marché.
6. Ajoutez les références consultées et la date d'accès.

**Livrables :** tableau comparatif, synthèse argumentée, périmètre MVP révisé.

**Contrôle :** chaque affirmation importante est sourcée ou explicitement présentée comme hypothèse.

## Phase 04 — Scrum et pilotage

1. Transformez les exigences Must en Epics, puis en User Stories. Exemple : « En tant qu'enseignant, je veux consulter les salles libres afin de choisir un créneau adapté. »
2. Ajoutez à chaque story des critères d'acceptation et une estimation relative.
3. Organisez le backlog par valeur et dépendances. Réservez une story technique pour la CI, les migrations et les tests.
4. Planifiez des sprints courts avec un objectif démontrable. Le premier sprint doit produire une tranche verticale, pas seulement des maquettes.
5. Tenez un board avec colonnes To do / In progress / Review / Done et une limite de travail en cours.
6. À chaque revue, montrez une fonctionnalité qui marche et ses tests ; à chaque rétrospective, retenez une action mesurable.

**Livrables :** backlog, sprint plan, board, comptes rendus de review et retrospective.

**Contrôle :** chaque tâche Done correspond à un incrément intégré et vérifiable.

## Phase 05 — Architecture et arbitrages

1. Dessinez le diagramme de contexte : utilisateurs, CampusFlow, fournisseur d'identité éventuel, base de données, systèmes externes futurs.
2. Comparez au minimum deux options : (A) monolithe modulaire avec PostgreSQL ; (B) plusieurs services indépendants. Évaluez complexité, coût opérationnel, cohérence, sécurité et capacité d'évolution.
3. Pour un MVP étudiant, le monolithe modulaire est souvent une baseline plus simple ; ne retenez cette option que si la matrice de décision le confirme.
4. Définissez les modules métier : Identity/Access, Rooms, Availability, Reservations, Audit. Définissez qui possède chaque donnée.
5. Modélisez les entités et contraintes : Room, Reservation, User, Role. Prévoyez une contrainte transactionnelle ou d'exclusion adaptée pour empêcher les chevauchements, et expliquez la stratégie retenue.
6. Rédigez un ADR pour le style architectural, le stockage et la stratégie d'authentification. Produisez diagrammes de composants, déploiement et séquence de réservation.

**Livrables :** vues d'architecture, modèle de données, matrice de décision, ADR.

**Contrôle :** chaque composant a une responsabilité, chaque flux une direction et chaque choix une justification.

## Phase 06 — Spécialisation GLSI

1. Définissez le contrat OpenAPI avant ou en parallèle du code. Décrivez routes, schémas, erreurs, pagination et codes HTTP.
2. Implémentez d'abord les opérations de lecture : `GET /rooms`, `GET /rooms/{id}/availability`.
3. Ajoutez `POST /reservations` avec validation serveur et contrôle d'autorisation. Ne faites jamais confiance au rôle transmis dans le corps de requête.
4. Ajoutez `DELETE /reservations/{id}` avec règles de propriété ou de rôle gestionnaire.
5. Implémentez le contrôle anti-conflit dans la transaction de base de données ; un contrôle uniquement côté interface est insuffisant.
6. Ajoutez idempotence ou protection contre les soumissions répétées si le scénario le nécessite ; documentez le comportement en cas de timeout.
7. Ajoutez des tests de contrat et des tests d'accès horizontal/vertical.

**Livrables :** OpenAPI, endpoints, règles d'autorisation, tests de contrat et ADR de résilience.

**Contrôle :** deux requêtes concurrentes pour la même salle et le même intervalle ne créent jamais deux réservations valides.

## Phase 07 — Préparer l'implémentation

1. Installez Python, Git, Docker et un éditeur ; consignez les versions réellement utilisées.
2. Créez un environnement virtuel : `python -m venv .venv`, activez-le puis installez FastAPI, Uvicorn, SQLAlchemy/Alembic et pytest selon le choix d'équipe.
3. Créez un `pyproject.toml` ou fichier de dépendances verrouillé ; évitez les versions flottantes en livraison.
4. Écrivez un `docker-compose.yml` pour l'application et PostgreSQL, avec volume local et healthcheck.
5. Ajoutez un fichier `.env.example` sans valeur secrète et documentez les variables requises.
6. Écrivez `scripts/dev-check.sh` ou son équivalent PowerShell pour vérifier versions, variables et disponibilité de la base.

**Livrables :** environnement reproductible, compose, configuration exemple, instructions de setup.

**Contrôle :** un étudiant qui n'a jamais travaillé sur le dépôt peut démarrer le squelette en suivant uniquement le README.

## Phase 08 — Implémenter par incréments verticaux

1. Incrément 1 : démarrer l'application, exposer `/health`, connecter la base et vérifier la migration.
2. Incrément 2 : créer et lister les salles ; valider les champs et les erreurs.
3. Incrément 3 : calculer les disponibilités à partir des réservations existantes.
4. Incrément 4 : créer une réservation avec transaction et règle anti-chevauchement.
5. Incrément 5 : authentifier les utilisateurs et appliquer les rôles.
6. Incrément 6 : annuler une réservation et conserver une trace d'audit.
7. Pour chaque incrément : branche dédiée, tests, Pull Request, revue, merge et démonstration.
8. Gardez une version exécutable à la fin de chaque sprint ; ne développez pas toutes les couches séparément avant intégration.

**Livrables :** code, migrations, endpoints, historique Git, démonstrations d'incréments.

**Contrôle :** le parcours utilisateur principal fonctionne de bout en bout sur une base fraîche.

## Phase 09 — Tests et qualité

1. Écrivez des tests unitaires pour les règles de créneau, capacité et autorisation.
2. Écrivez des tests API pour les cas valides, invalides et non autorisés.
3. Écrivez des tests d'intégration avec PostgreSQL réel en environnement de test.
4. Testez les limites : créneaux adjacents, chevauchement partiel, réservation passée, salle inactive, double clic et deux requêtes concurrentes.
5. Mesurez la couverture, mais ne considérez pas un pourcentage comme preuve suffisante ; ciblez les règles métier et risques critiques.
6. Exécutez formatteur, linter, analyse de dépendances et tests avant chaque merge.
7. Produisez un rapport de tests avec environnement, version, résultats et défauts connus.

**Livrables :** plan de tests, suites automatisées, rapport de qualité, liste des anomalies.

**Contrôle :** un défaut anti-conflit ou d'autorisation déclenche un test rouge reproductible.

## Phase 10 — DevSecOps et automatisation

1. Créez une GitHub Action déclenchée sur Pull Request et push sur main.
2. Étapes : checkout, setup Python, installation reproductible, lint, tests, build image si applicable.
3. Ajoutez scan de dépendances et détection de secrets ; documentez les faux positifs.
4. Stockez les secrets dans les secrets du dépôt/environnement, jamais dans le code ou les logs.
5. Publiez une image versionnée uniquement après validation ; utilisez des tags immuables pour les releases.
6. Décrivez rollback : revenir à une image connue et gérer les migrations compatibles.
7. Documentez les permissions minimales du workflow.

**Livrables :** workflow CI/CD, rapports de scan, stratégie de version et rollback.

**Contrôle :** une Pull Request avec test cassé échoue automatiquement et ne peut pas être considérée comme livrable.

## Phase 11 — Sécurité, conformité et éco-conception

1. Faites l'inventaire des données : comptes, rôles, réservations, journaux. Classez sensibilité, finalité, accès et durée de conservation.
2. Utilisez des comptes fictifs dans les tests ; limitez les données personnelles collectées au strict besoin.
3. Définissez qui peut lire, créer, annuler et administrer ; testez chaque frontière de rôle.
4. Vérifiez les dépendances et licences ; conservez un inventaire des composants.
5. Définissez une politique de logs qui n'enregistre ni jetons ni données personnelles inutiles.
6. Réduisez les ressources : une architecture simple, pagination, index adaptés, requêtes mesurées, arrêt des environnements inutilisés.
7. Rédigez un registre de risques et un plan de traitement.

**Livrables :** matrice des accès, inventaire des données, risques, licences, mesures de sobriété.

**Contrôle :** chaque donnée collectée a une finalité, un propriétaire et une règle de conservation.

## Phase 12 — Observabilité et exploitation

1. Ajoutez des logs structurés avec identifiant de corrélation.
2. Mesurez latence API, taux d'erreur, nombre de réservations refusées pour conflit et disponibilité du service.
3. Ajoutez un endpoint de santé technique ; séparez readiness et liveness si le runtime le permet.
4. Définissez des alertes sur des seuils justifiés et non sur chaque événement isolé.
5. Simulez une indisponibilité de la base et vérifiez le message utilisateur, les logs et le retour à la normale.
6. Écrivez un runbook : démarrage, arrêt, migration, sauvegarde, restauration, diagnostic et rollback.

**Livrables :** tableau de bord, alertes, runbook, rapport d'exercice d'incident.

**Contrôle :** un opérateur peut diagnostiquer un échec sans lire le code source.

## Phase 13 — Livraison et soutenance

1. Figez une release candidate avec tag Git et notes de version.
2. Rejouez le démarrage depuis un clone propre et une base vide.
3. Exécutez toute la suite de tests et archivez les rapports.
4. Préparez une démonstration de 5–7 minutes : consulter, réserver, provoquer un conflit, montrer le refus, annuler selon les droits.
5. Présentez les diagrammes, ADR, risques, sécurité, limites et décisions abandonnées.
6. Préparez une démonstration de panne ou de test négatif pour prouver la robustesse.
7. Chaque membre explique une partie technique et une décision collective.

**Livrables finaux :** dépôt tagué, guide utilisateur, guide technique, dossier d'architecture, rapports de tests, runbook, rapport et slides.

**Critère final :** une personne externe peut cloner, lancer, tester et comprendre les limites du produit sans assistance de l'équipe.
