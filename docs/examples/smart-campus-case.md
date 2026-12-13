# Cas fil rouge — Smart Campus

## Situation pédagogique
Une université souhaite améliorer la visibilité sur ses activités pédagogiques et administratives. Des informations sont dispersées dans plusieurs applications et fichiers ; les rapports demandent des consolidations manuelles. Volumes, interfaces, règles d'accès et indicateurs exacts restent à découvrir.

Les éléments non fournis sont des inconnues ou hypothèses, pas des faits. L'équipe doit investiguer avant de figer le périmètre.

## Questions
Quelles décisions sont prises à partir des indicateurs ? Quelles sources sont officielles ? Quels délais et écarts sont observés ? Quels rôles accèdent à quelles données ? Qui définit les indicateurs ? Quels traitements sont autorisés ?

## Pistes GLSI
Portail/API sécurisé, services métier, intégration SI, traçabilité, résilience et tests de contrat.

## Pistes IADS
Pipeline et indicateurs fiables. Un cas IA est envisageable après validation de la valeur, des données, du risque de biais et de l'usage. Une aide humaine au repérage de besoins d'accompagnement est un exemple ; aucune décision académique automatisée.

## Périmètre minimal possible
Authentification/rôles, import dataset synthétique, validation, calcul d'indicateurs, API/dashboard, fraîcheur des données, tests et CI.

## Données
Utiliser uniquement données synthétiques ou explicitement autorisées. Ne jamais déposer de données nominatives d'étudiants dans un dépôt public.
