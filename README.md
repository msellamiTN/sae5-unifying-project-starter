# Unifying Capstone Project
## ECUE U5.4.1 — SAÉ 5 | S5 GLSI & IADS

> Un cours orienté projets : trois scénarios fil rouge, chacun guidé à travers les 14 phases de l'ingénierie logicielle, Data/AI et systèmes distribués.

[![Deploy course](https://github.com/msellamiTN/sae5-unifying-project-starter/actions/workflows/pages.yml/badge.svg)](https://github.com/msellamiTN/sae5-unifying-project-starter/actions/workflows/pages.yml)

## Accès rapide

- [Ouvrir le cours](https://msellamitn.github.io/sae5-unifying-project-starter/)
- [Choisir un scénario — guide de méthode](docs/scenarios/index.md)
- [A — CampusFlow : réservation de salles (GLSI)](docs/scenarios/campusflow.md)
- [B — StudentPulse : analyse et aide à l'accompagnement (IADS)](docs/scenarios/studentpulse.md)
- [C — GreenCampus : télémétrie et anomalies (hybride)](docs/scenarios/greencampus.md)
- [Roadmap 15 semaines](docs/roadmap.md)
- [Guide étudiant](docs/student-handbook.md)
- [Guide enseignant](docs/instructor-handbook.md)
- [Standards d'ingénierie](docs/engineering-standards.md)
- [Référentiel d'évaluation](docs/assessment.md)

## La méthode

Les trois scénarios traversent les mêmes phases : orientation, découverte, exigences, état de l'art, Scrum, architecture, spécialisation, environnement, implémentation, tests, DevSecOps/MLOps, gouvernance/éco-conception, observabilité, livraison.

Chaque phase donne des actions à exécuter, des artefacts à produire et des critères de vérification. Les étudiants réalisent le travail dans leur propre dépôt, adaptent le scénario à leur sujet et conservent les preuves (commits, tests, ADR, rapports, démonstrations).

Les scénarios sont des supports pédagogiques. Les données, règles métier, seuils et hypothèses illustratifs doivent être validés avant d'être traités comme des faits. StudentPulse et GreenCampus utilisent des données synthétiques ou explicitement autorisées.

## Structure du dépôt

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
│   ├── modules/          # concepts et méthodes par compétence
│   ├── scenarios/        # trois guides complets, 14 phases chacun
│   ├── labs/             # ateliers ciblés
│   ├── templates/        # modèles de livrables
│   └── examples/         # exemples d'architecture et cas
└── .github/workflows/
    ├── pages.yml
    └── docs-check.yml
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

1. Dans GitHub → Settings → Pages, choisir **GitHub Actions** comme source.
2. Le workflow `pages.yml` construit le site MkDocs et publie le dossier `site/`.
3. Vérifier l'état du workflow dans l'onglet Actions et l'URL dans Settings → Pages.

## Philosophie pédagogique

**Comprendre → Observer → Réaliser → Adapter → Vérifier → Décider → Faire relire.**

Aucun choix d'architecture ou de technologie n'est accepté sans besoin identifié, alternative considérée et justification traçable. Aucun livrable n'est terminé sans preuve ou démonstration.
