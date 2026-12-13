# Unifying Capstone Project
## ECUE U5.4.1 — SAÉ 5 | S5 GLSI & IADS

> Cours orienté projets Agentic AI : trois applications multi-agents complètes, guidées phase par phase, avec architecture, outils, code, diagrammes, tests, sécurité et AgentSecOps.

[![Deploy course](https://github.com/msellamiTN/sae5-unifying-project-starter/actions/workflows/pages.yml/badge.svg)](https://github.com/msellamiTN/sae5-unifying-project-starter/actions/workflows/pages.yml)

## Ouvrir les projets

- [Cours publié](https://msellamitn.github.io/sae5-unifying-project-starter/)
- [A — CampusFlow Agent (GLSI)](docs/scenarios/campusflow.md) — réservation assistée et contrôlée.
- [B — StudentPulse Agent (IADS)](docs/scenarios/studentpulse.md) — analyse sourcée et préparation d'accompagnement sous supervision.
- [C — GreenCampus EnergyOps (GLSI + IADS)](docs/scenarios/greencampus.md) — investigation énergétique et actions proposées sous approbation.
- [Méthode Agentic AI](docs/agentic-engineering/index.md)
- [Sécurité Agentic AI / AgentSecOps](docs/agentic-engineering/security-devsecops.md)
- [Évaluation et observabilité](docs/agentic-engineering/evaluation-observability.md)
- [Starter code Tool Gateway](examples/agentic/common/README.md)

## Contenu de chaque scénario

Les trois projets sont guidés à travers 14 phases : cadrage, découverte, exigences, état de l'art, Scrum, architecture multi-agent, conception métier et sécurité, environnement, implémentation pas à pas, tests et red team, CI/CD AgentSecOps, conformité, observabilité, livraison et soutenance.

Chaque scénario inclut des diagrammes Mermaid (architecture et séquence), un diagramme d'architecture SVG, des contrats de tools, des exemples de code et des contrôles de validation. Les étudiants doivent adapter les scénarios à leur propre sujet et produire leurs preuves dans leur dépôt.

## Principe d'architecture et de sécurité

**Le modèle propose. L'orchestrateur contrôle le flux. Le Tool Gateway et le Policy Engine décident. Les APIs métier exécutent avec des privilèges minimaux. L'humain approuve les actions à impact.**

## Structure

```text
docs/
├── agentic-engineering/  # architecture, AgentSecOps, évaluation
├── scenarios/            # trois projets complets, 14 phases chacun
├── assets/diagrams/      # SVG d'architecture
├── modules/              # concepts et compétences
├── labs/                 # ateliers
└── templates/            # modèles de livrables

examples/
└── agentic/
    ├── common/            # Tool Gateway Python + tests
    ├── campusflow/        # catalogue de tools
    ├── studentpulse/      # catalogue de tools
    └── greencampus/       # catalogue de tools
```

## Démarrage local

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt
mkdocs serve
```

Tester le starter de sécurité :

```bash
cd examples/agentic/common
python -m unittest -v
```

## Publication GitHub Pages

Le workflow `.github/workflows/pages.yml` construit MkDocs en mode strict et publie le dossier `site/`. La source Pages doit être réglée sur **GitHub Actions**.

## Philosophie pédagogique

Un agent n'est pas ajouté par effet de mode. Sa valeur doit être démontrée face à un workflow déterministe. Les sorties du modèle sont non fiables ; chaque tool doit être typé, autorisé côté serveur et testé. Aucune action critique ne peut être exécutée sur la seule base d'une réponse du modèle.
