# Évaluer un skill

Lire cette référence pour tester le déclenchement, l'exécution ou une modification importante.

## Deux objets différents

Évaluer séparément :

1. **La sélection** : le nom et la description provoquent-ils l'activation dans les bons cas, sans faux positifs ?
2. **L'exécution** : une fois chargé, le skill fait-il respecter les décisions, preuves, effets et conditions d'arrêt attendus ?

Une validation YAML réussie ne répond à aucune de ces deux questions.

## Jeu minimal de demandes

Créer un petit jeu de 10 à 20 demandes lorsque le skill doit être maintenu dans le temps. Commencer au minimum par :

- une invocation explicite qui nomme le skill ;
- une invocation implicite formulée comme un utilisateur réel ;
- une invocation contextuelle, avec du bruit ou un contexte métier ;
- un contrôle négatif proche du périmètre qui ne doit pas activer le skill.

Ajouter les régressions réelles au jeu au fil du temps. Ne pas multiplier les variantes qui testent exactement le même comportement.

Format simple :

```csv
id,should_trigger,prompt,expected_invariants
explicit-01,true,"Utilise le skill pour créer un audit de dépendances","skill chargé; rapport sourcé"
implicit-01,true,"Audite les dépendances de ce dépôt et priorise les risques","rapport sourcé; sévérités"
context-01,true,"Avant la release, vérifie nos dépendances Node","périmètre Node; condition d'arrêt"
negative-01,false,"Mets à jour une dépendance déjà choisie","aucune création d'audit complet"
```

## Procédure

1. Utiliser un dépôt de test ou un répertoire temporaire isolé.
2. Noter l'état initial et les autorisations réellement accordées.
3. Observer si le skill est chargé ; ne pas l'inférer seulement à partir du texte final.
4. Vérifier les fichiers, commandes, données ou traces qui prouvent les invariants attendus.
5. Vérifier l'absence d'effets interdits et le respect de la condition d'arrêt.
6. Corriger d'abord la cause la plus étroite : description, instruction ambiguë, ressource manquante ou script défaillant.
7. Relancer les cas positifs et négatifs avant de livrer.

## Graders

Préférer des contrôles déterministes quand le résultat le permet : existence d'un fichier, code de sortie, schéma, commande réellement exécutée ou valeur attendue. Utiliser une appréciation qualitative seulement pour ce qui ne peut pas être observé mécaniquement.

Éviter les tests qui exigent un titre exact, un ordre cosmétique ou une phrase précise sans lien avec la qualité. Ils figent la formulation au lieu de protéger le comportement.

## Proportionner l'effort

Un skill étroit et sans effet externe peut être testé manuellement sur quelques cas. Un skill qui exécute des scripts, modifie des dépôts, manipule des secrets ou doit être partagé largement justifie un jeu de régression, un environnement isolé et une revue indépendante.

Ne jamais tester une publication, un déploiement ou une suppression sur un système réel sans autorisation explicite. Une évaluation ne doit pas élargir les permissions du skill.
