# Concevoir un skill utile

Lire cette référence pour créer, restructurer ou auditer le contenu d'un skill.

## Partir d'une méthode, pas d'un prompt isolé

Un skill devient utile quand une consigne revient, que l'ordre des opérations compte, qu'une norme ou une voix doit rester stable, ou que la tâche exige des contrôles avant d'être déclarée terminée.

Avant d'écrire, expliciter :

- les demandes qui doivent déclencher le skill ;
- les demandes proches qui ne doivent pas le déclencher ;
- les entrées variables et les hypothèses permises ;
- les décisions ou règles métier que l'agent ne peut pas déduire sûrement ;
- les preuves à recueillir et les effets observables ;
- la forme du résultat et la condition d'arrêt ;
- les actions interdites ou soumises à autorisation.

Généraliser les bons prompts existants : retirer les noms, chemins et circonstances propres à une conversation, puis conserver ce qui explique réellement la qualité.

## Écrire les métadonnées

Le nom sert d'identifiant stable : minuscules, chiffres et traits d'union, 64 caractères au maximum, sans trait d'union initial, final ou doublé. Il correspond exactement au nom du dossier.

La description est le principal signal de sélection. Elle doit :

1. nommer l'action ou le résultat ;
2. indiquer les situations où l'utiliser avec le vocabulaire naturel des utilisateurs ;
3. ajouter une exclusion seulement si elle empêche une confusion probable ;
4. laisser les étapes, formats et détails dans le corps du skill.

Exemple faible :

> Aide à créer des skills.

Il ne distingue ni l'action, ni le contexte, ni les demandes voisines.

Exemple plus discriminant :

> Crée, adapte et audite des Agent Skills portables. Utiliser pour formaliser une méthode réutilisable, améliorer un `SKILL.md` ou vérifier son déclenchement. Ne pas utiliser pour de simples instructions globales de projet.

## Structurer par divulgation progressive

Le contenu se charge en trois niveaux :

1. `name` et `description`, visibles lors de la sélection ;
2. le corps entier de `SKILL.md`, chargé après activation ;
3. les références, scripts et assets, consultés au besoin.

Garder dans `SKILL.md` le but, les invariants communs, le workflow, les validations indispensables et le routage vers les ressources. Déplacer les variantes, spécifications, exemples longs et procédures spécialisées dans `references/`.

Éviter les chaînes profondes : une ressource importante doit être accessible directement depuis `SKILL.md`, ou exceptionnellement depuis une référence dont le rôle est explicite.

## Choisir les ressources

- `references/` : règles spécialisées, formats, variantes, grilles d'audit et exemples annotés.
- `scripts/` : logique répétée qui gagne à être déterministe. Le script doit être portable ou documenter clairement ses dépendances et ses messages d'erreur.
- `assets/` : modèles ou fichiers destinés à être copiés dans un résultat, pas instructions à charger dans le contexte.

Ne créer ni dossier vide, ni README, ni changelog, ni exemple décoratif. Chaque ressource doit être citée depuis un fichier que l'agent sait déjà lire. Garder une seule source de vérité pour chaque règle.

## Régler le niveau de prescription

Décrire le résultat et les critères de décision quand plusieurs approches sont valides. Imposer une séquence stricte seulement si l'ordre protège la correction, la sécurité ou une intégration fragile. Les mots « toujours » et « jamais » doivent correspondre à un invariant réel.

Une préférence utilisateur reste une préférence locale. Une exigence de format reste liée au format. Une erreur historique devient une règle seulement si elle révèle un risque reproductible.

## Anti-modèles à corriger

- Périmètre vague ou immense : recentrer sur une famille de tâches cohérente.
- `SKILL.md` fourre-tout : router vers des références ciblées.
- Instructions génériques : supprimer ce que l'agent sait déjà faire.
- Ressource orpheline : la relier ou la retirer.
- Exemple sans explication : ajouter le critère illustré.
- Validation cosmétique : vérifier l'effet observable.
- Auto-mise à jour non supervisée : proposer les changements, puis les relire et les tester avant adoption.
