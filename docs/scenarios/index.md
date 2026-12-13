# Trois projets Agentic AI — apprendre en construisant

Le cours est maintenant centré sur la conception et la réalisation de **véritables applications Agentic AI**. Chaque scénario contient une architecture multi-agent, des outils métier contrôlés, un orchestrateur, une policy gateway, des tests adversariaux et une validation humaine adaptée au risque.

> Les agents proposent, analysent et préparent. Le code métier et les politiques serveur autorisent ou refusent. Les actions à impact restent soumises à une approbation explicite.

## Choisir son projet fil rouge

| Projet | Parcours | Application Agentic AI | Agentic capabilities |
|---|---|---|---|
| A — CampusFlow Agent | GLSI | Assistant multi-agent de réservation de salles | extraction d'intention, clarification, recherche d'outils, réservation sous approbation |
| B — StudentPulse Agent | IADS | Assistant d'analyse et de préparation de synthèses d'accompagnement | data quality agent, analytics agent, evidence/RAG agent, briefing sourcé et revue humaine |
| C — GreenCampus EnergyOps | GLSI + IADS | Agents d'investigation énergétique et de proposition d'actions | telemetry agent, anomaly agent, investigation, action planner, validation opérateur |

## Ce que chaque scénario doit produire

- Un produit logiciel exécutable ou une démonstration reproductible.
- Une architecture multi-agent et ses diagrammes de composants.
- Des diagrammes de séquence Mermaid et des diagrammes SVG.
- Un orchestrateur avec états, budgets, limites et mécanisme d'arrêt.
- Un catalogue de tools typés, avec scopes et niveau de risque.
- Un Tool Gateway et un Policy Engine côté serveur.
- Des prompts et sorties structurés, versionnés.
- Des tests unitaires, d'intégration, de sécurité et d'évaluation agentique.
- Un pipeline CI/CD avec gates AgentSecOps.
- Des traces, métriques, coûts, runbook et démonstration.

## Les 14 phases communes

1. Cadrage Agentic AI, équipe et Definition of Done.
2. Découverte du problème, des acteurs et des risques.
3. Exigences fonctionnelles, non fonctionnelles et agentiques.
4. État de l'art et justification de l'approche agentique.
5. Scrum, backlog et planification des incréments.
6. Architecture multi-agent, contrats, état et séquences.
7. Conception métier GLSI / IADS et sécurité.
8. Environnement reproductible, données et secrets.
9. Implémentation pas à pas du premier vertical slice.
10. Tests fonctionnels, robustesse et red team.
11. CI/CD, AgentSecOps et promotion contrôlée.
12. Gouvernance, conformité et éco-conception.
13. Observabilité, coûts et exploitation.
14. Livraison, démonstration et soutenance.

## Méthode de travail par phase

1. Lire le but, les prérequis et le critère de sortie.
2. Exécuter les étapes dans l'ordre dans le dépôt de l'équipe.
3. Étudier les diagrammes et contrats fournis.
4. Implémenter le composant demandé et ses tests.
5. Exécuter le scénario nominal puis les cas négatifs.
6. Conserver les preuves : commits, logs expurgés, tests, décisions et captures utiles.
7. Adapter les choix au sujet réel et justifier toute différence.

## Sécurité by design

- Le modèle n'est jamais une autorité d'accès.
- Les outils sont allowlistés, typés et contrôlés côté serveur.
- Les données récupérées sont non fiables et ne peuvent pas remplacer les politiques.
- Les droits sont limités par utilisateur, rôle, tenant, ressource et environnement.
- Les actions à impact exigent une approbation liée aux paramètres exacts.
- Les budgets, quotas, timeouts et kill switch sont obligatoires.
- Une action critique non autorisée constitue un défaut bloquant.

## Ressources

- [Méthode Agentic AI commune](../agentic-engineering/index.md)
- [Sécurité Agentic AI et AgentSecOps](../agentic-engineering/security-devsecops.md)
- [Évaluation et observabilité](../agentic-engineering/evaluation-observability.md)
- [Starter code — Tool Gateway sécurisé](../https://github.com/msellamiTN/sae5-unifying-project-starter/blob/main/examples/agentic/common/README.md)
- [A — CampusFlow Agent](campusflow.md)
- [B — StudentPulse Agent](studentpulse.md)
- [C — GreenCampus EnergyOps](greencampus.md)
