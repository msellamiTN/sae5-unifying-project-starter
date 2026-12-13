# Guide enseignant et encadrement

## Posture de l'encadrant

L'encadrant ne se substitue pas à l'équipe. Il questionne, fait expliciter les hypothèses, demande des preuves, challenge les arbitrages et valide la progression des acquis.

Questions récurrentes :
- Quel besoin utilisateur cette fonctionnalité satisfait-elle ?
- Quelle preuve montre que le problème existe ?
- Quelle exigence permet de vérifier le résultat ?
- Quelles alternatives avez-vous écartées et pourquoi ?
- Quelle défaillance avez-vous testée ?
- Quelles données personnelles et licences sont concernées ?
- Quel est le coût d'exploitation et l'impact environnemental ?
- Qui a réalisé et compris cette partie ?

## Structure d'une revue de jalon (30–45 minutes)

1. 5 min — objectif, périmètre, décisions depuis la dernière revue.
2. 10 min — démonstration des artefacts et preuves.
3. 10 min — questions techniques et risques.
4. 10 min — feedback et écarts par rapport aux critères.
5. 5 min — actions, responsable, échéance et preuve attendue.

## Feedback

Un feedback utile est spécifique, factuel et actionnable :
- Observation : élément vérifiable observé.
- Écart : critère non satisfait.
- Impact : conséquence pour le projet ou l'acquis.
- Action : correction proposée.
- Preuve de clôture : artefact ou test attendu.

## Points de vigilance GLSI

Contrats API, frontière des domaines, gestion des erreurs, authentification/autorisation, timeouts, retries avec backoff, idempotence, observabilité distribuée, déploiement reproductible et tests de contrat.

## Points de vigilance IADS

Provenance et qualité des données, fuite de cible, séparation train/validation/test, baseline, métriques pertinentes, incertitude, biais, explicabilité appropriée au cas, versionnage des données/modèles, reproductibilité, monitoring de performance et drift, stratégie de rollback.

## Encadrement équitable

Le niveau technique attendu dépend de l'option, mais la rigueur de raisonnement, la traçabilité, la qualité des preuves, la sécurité, la conformité et la contribution individuelle sont communes. Ne pas comparer directement une métrique IA à un indicateur logiciel ; évaluer chaque option avec les critères adaptés.
