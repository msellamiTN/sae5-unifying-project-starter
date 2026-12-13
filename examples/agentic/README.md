# Trois starters applicatifs Agentic AI

Chaque dossier contient un vertical slice déterministe exécutable sans clé de modèle. Le but est de faire construire et tester les règles métier et les contrôles avant d'ajouter un fournisseur LLM.

## Lancer les tests

Depuis la racine du dépôt :

```bash
python -m unittest discover -s examples/agentic/common -p 'test_*.py' -v
python -m unittest discover -s examples/agentic/campusflow -p 'test_*.py' -v
python -m unittest discover -s examples/agentic/studentpulse -p 'test_*.py' -v
python -m unittest discover -s examples/agentic/greencampus -p 'test_*.py' -v
```

## Progression pédagogique

1. Lire le scénario correspondant dans `docs/scenarios/`.
2. Exécuter le vertical slice et comprendre chaque fonction.
3. Ajouter les tests demandés dans chaque phase.
4. Remplacer les données en mémoire par un adaptateur persistant.
5. Brancher les tools via le Secure Tool Gateway.
6. Ajouter l'orchestrateur et une interface de modèle derrière un contrat.
7. Rejouer tous les tests, y compris adversariaux, avant d'activer un modèle.

Ces exemples ne sont pas des systèmes de production et ne contiennent pas de connexion à un LLM, une base réelle, un service institutionnel ou un actionneur physique. Les étudiants doivent ajouter ces intégrations dans un environnement sandbox avec une politique de sécurité vérifiée.
