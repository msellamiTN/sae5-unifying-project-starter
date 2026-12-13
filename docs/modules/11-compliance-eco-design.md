# 11 — Conformité, licences, éthique et éco-conception (AA2)

## Revue de conformité
Inventorier données personnelles, finalités, propriétaires, accès, rétention, sous-traitants, transferts, licences et modèles utilisés. Identifier les questions à faire valider par le DPO/responsable juridique. Cette leçon n'est pas un avis juridique.

| Actif | Source/propriétaire | Finalité | Sensibilité | Licence/droits | Rétention | Contrôle |
|---|---|---|---|---|---|---|
| demo.csv | Dataset synthétique | TP | Non personnel à confirmer | Créé pour le TP | Durée du TP | Accès dépôt |

## Licences
Vérifier code, packages, modèles et datasets. Consigner nom, version, licence, URL, modifications et obligations de redistribution.

## Éco-conception mesurable
Mesurer CPU, mémoire, durée des jobs, stockage, transferts, taille d'images, fréquence de calcul et coût. Comparer avant/après dans des conditions similaires. Réduire recalculs, rétention, duplication, transferts et complexité si le besoin reste satisfait.

## Guided practice
1. Inventorier les actifs.
2. Identifier données, finalités et droits.
3. Lister risques et contrôles.
4. Produire un SBOM si pertinent.
5. Mesurer une baseline de consommation.
6. Proposer trois optimisations.
7. Re-mesurer et documenter les compromis.

```mermaid
flowchart LR
 SRC[Source autorisée] --> ING[Ingestion]
 ING --> CLS[Classification]
 CLS --> PROC[Traitement minimal]
 PROC --> DB[(Stockage contrôlé)]
 DB --> ACC[Accès par rôle]
 DB --> RET[Politique de rétention]
 AUD[Journal d'audit] -.-> ACC
```


## Exemple fil rouge — gouvernance et sécurité des données d'agents

Les agents peuvent traiter des données personnelles, interroger des sources et conserver des traces. Pour chaque scénario, documenter finalité, base d'accès, minimisation, rétention, droits, provenance et validation responsable. Faire confirmer les obligations applicables par les responsables compétents.

| Projet | Données à inventorier | Risque spécifique | Mesure de conception |
|---|---|---|---|
| CampusFlow | Identité, demandes, planning | Exposition de présence/localisation | Minimiser les attributs et contrôler le périmètre |
| StudentPulse | Résultats et documents académiques | Profilage indu, divulgation inter-cohortes | Agrégation, ACL, validation humaine, rétention courte |
| GreenCampus | Télémétrie bâtiment, événements opérateur | Inférence d'occupation, action physique non autorisée | Minimisation, agrégation, aucune commande directe dans le MVP |

### Gouvernance des composants IA

Documenter fournisseur et version du modèle, conditions d'utilisation, localisation éventuelle des données, paramètres, prompts, sources RAG, outils, évaluations, limites et mécanisme de désactivation. Ne pas envoyer de secrets ou de données personnelles au modèle sans analyse et autorisation explicites.

### Éco-conception Agentic AI

Mesurer les appels LLM par tâche, tokens d'entrée/sortie, latence, coût estimé, appels tools, taille du contexte et taux de répétition. Réduire les appels inutiles, limiter les boucles, choisir le plus petit modèle répondant au besoin et utiliser un workflow déterministe lorsque suffisant.

**Activité :** produire une fiche d'impact et un inventaire des données/outils, définir les durées de conservation et comparer une solution sans LLM à une solution agentique en qualité, coût et consommation.
