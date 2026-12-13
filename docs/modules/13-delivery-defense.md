# 13 — Livraison, rapport final et soutenance

## Release checklist
- [ ] Tag de version et commit identifiés.
- [ ] Démarrage vérifié par une autre personne.
- [ ] Configuration exemple sans secret.
- [ ] Pipeline et tests rapportés.
- [ ] Diagrammes conformes au système livré.
- [ ] ADR à jour.
- [ ] Rapport de tests et limites.
- [ ] Déploiement, monitoring et rollback documentés.
- [ ] Conformité, licences et éco-conception documentées.
- [ ] Contributions individuelles traçables.

## Rapport final
1. Résumé et problème.
2. Contexte, commanditaire et parties prenantes.
3. Exigences, hypothèses, contraintes et risques.
4. État de l'art.
5. Alternatives et arbitrages.
6. Architecture détaillée.
7. Réalisation et Scrum.
8. Tests et résultats.
9. Parcours GLSI ou IADS.
10. Sécurité, conformité, licences et éco-conception.
11. Exploitation, observabilité et coûts.
12. Limites et perspectives.
13. Annexes : ADR, traçabilité, preuves et journaux.

Préparer une démo reproductible, un scénario nominal, un scénario d'erreur, les tests, limites et contributions individuelles. Respecter la durée et la séquence officielles, y compris la partie en anglais.


## Exemple fil rouge — démontrer et défendre un projet Agentic AI

La soutenance doit démontrer le comportement du système, y compris ses limites et ses refus. Une démo qui montre uniquement une réponse LLM réussie est insuffisante.

### Scénario de démonstration par projet

1. **CampusFlow :** demande ambiguë → clarification → recherche de créneaux → proposition → confirmation explicite → réservation ; puis montrer un accès non autorisé refusé.
2. **StudentPulse :** requête sur un périmètre autorisé → récupération des sources → synthèse citée → validation humaine ; puis montrer le refus d'une demande hors périmètre et une question sans preuve.
3. **GreenCampus :** télémétrie synthétique → détection → investigation → proposition argumentée ; puis démontrer qu'aucune commande d'actionneur ne peut être exécutée.

### Questions de jury possibles

- Pourquoi un agent plutôt qu'un workflow déterministe ?
- Quelles tâches sont confiées au LLM et lesquelles restent déterministes ?
- Comment l'identité de l'utilisateur est-elle propagée et vérifiée ?
- Où sont appliqués les droits sur les tools et les documents ?
- Comment une injection de prompt est-elle contenue ?
- Que se passe-t-il si le LLM ou le Policy Engine est indisponible ?
- Comment prouvez-vous qu'une mutation nécessite une approbation ?
- Quelles limites d'évaluation et de généralisation subsistent ?
- Quel est le coût par tâche et comment le réduire ?

### Preuves à joindre

- diagrammes conformes à la version livrée ;
- catalogue de tools et policies ;
- rapport de tests fonctionnels et adversariaux ;
- résultats d'évaluation et exemples d'échec ;
- traces d'audit expurgées ;
- workflow CI/CD et historique de release ;
- fiche de données, licences et mesures éco ;
- démonstration de rollback/désactivation.

**Critère de maturité :** l'équipe sait expliquer non seulement ce que son application fait, mais aussi ce qu'elle ne peut pas faire, pourquoi elle refuse certaines demandes et comment le vérifier.
