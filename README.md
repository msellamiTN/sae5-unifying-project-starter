# Unifying Capstone Project
## ECUE U5.4.1 — SAÉ 5 | S5 GLSI & IADS

> Concevoir, construire, industrialiser et valider une solution logicielle ou Data/AI de qualité industrielle, au sein d'une équipe Scrum de quatre étudiants.

[![Deploy course](https://github.com/msellamiTN/sae5-unifying-project-starter/actions/workflows/pages.yml/badge.svg)](https://github.com/msellamiTN/sae5-unifying-project-starter/actions/workflows/pages.yml)

## La plateforme pédagogique

Ce dépôt contient le **cours**, les **ateliers guidés**, les **labs reproductibles**, les **modèles de livrables**, les **diagrammes**, les **exemples de code** et les **grilles d'évaluation** du Projet fédérateur.

- [Ouvrir le cours](https://msellamitn.github.io/sae5-unifying-project-starter/)
- [Parcours 15 semaines](docs/roadmap.md)
- [Guide étudiant](docs/student-handbook.md)
- [Guide enseignant](docs/instructor-handbook.md)
- [Standards d'ingénierie](docs/engineering-standards.md)
- [Référentiel d'évaluation](docs/assessment.md)

> Le dépôt démarre comme une base pédagogique. Les exemples de scénarios, données, seuils non contractuels et architectures sont des supports didactiques à adapter et à faire valider par le commanditaire.

## Structure

```text
.
├── README.md
├── mkdocs.yml
├── requirements.txt
├── docs/
│   ├── index.md
│   ├── roadmap.md
│   ├── student-handbook.md
│   ├── instructor-handbook.md
│   ├── engineering-standards.md
│   ├── assessment.md
│   ├── glossary.md
│   ├── modules/
│   │   ├── 00-orientation.md
│   │   ├── 01-problem-discovery.md
│   │   ├── 02-requirements.md
│   │   ├── 03-state-of-the-art.md
│   │   ├── 04-project-management.md
│   │   ├── 05-architecture.md
│   │   ├── 06-glsi-distributed-systems.md
│   │   ├── 07-iads-data-ai.md
│   │   ├── 08-implementation.md
│   │   ├── 09-testing-quality.md
│   │   ├── 10-devsecops-mlops.md
│   │   ├── 11-compliance-eco-design.md
│   │   ├── 12-observability-operations.md
│   │   └── 13-delivery-defense.md
│   ├── labs/
│   │   ├── index.md
│   │   ├── lab-01-discovery.md
│   │   ├── lab-02-requirements.md
│   │   ├── lab-03-architecture.md
│   │   ├── lab-04-ci-quality.md
│   │   ├── lab-05-glsi.md
│   │   ├── lab-06-iads.md
│   │   └── lab-07-compliance-eco.md
│   ├── templates/
│   │   ├── project-charter.md
│   │   ├── requirements-register.csv
│   │   ├── adr-template.md
│   │   ├── risk-register.csv
│   │   ├── test-plan.md
│   │   ├── model-card.md
│   │   └── sprint-review.md
│   ├── examples/
│   │   ├── smart-campus-case.md
│   │   ├── glsi-reference-architecture.md
│   │   └── iads-reference-architecture.md
│   └── assets/
│       └── diagrams/
├── examples/
│   ├── glsi/
│   └── iads/
├── .github/
│   └── workflows/
│       ├── pages.yml
│       └── docs-check.yml
└── .gitignore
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

## Publication GitHub Pages

1. Push sur la branche `main`.
2. Dans GitHub → Settings → Pages, choisir **GitHub Actions** comme source.
3. Le workflow `pages.yml` construit et publie le site.
4. Vérifier l'URL Pages dans Settings → Pages.

## Philosophie pédagogique

Chaque étape suit la boucle :

**Comprendre → Formaliser → Concevoir → Construire → Vérifier → Exploiter → Défendre.**

Aucun choix d'architecture ou de technologie n'est accepté sans justification traçable. Les étudiants doivent produire des preuves : exigences testables, ADR, commits, tests, rapports CI, mesures, conformité et bilan individuel.
