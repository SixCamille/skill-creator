# Héberger et distribuer un skill sur GitHub

Lire cette référence seulement lorsque l'utilisateur demande de versionner, partager, installer ou publier le skill avec GitHub.

## Séparer le produit de son hébergement

Le skill reste un Agent Skill généraliste. GitHub apporte le dépôt, l'historique, la revue et éventuellement la distribution ; ses conventions ne doivent pas contaminer la méthode du skill sauf si celui-ci cible réellement GitHub.

Dans un dépôt destiné à GitHub Copilot, un skill propre au projet peut vivre sous :

```text
.github/skills/<nom-du-skill>/SKILL.md
```

GitHub Copilot reconnaît aussi `.agents/skills/` et `.claude/skills/`. Pour un dépôt de distribution multi-hôte, préférer une structure documentée par l'hôte ou le mécanisme de publication visé. Ne pas dupliquer le même skill dans plusieurs emplacements : choisir une source de vérité.

## Socle portable Agent Skills

Le dossier contient au minimum `SKILL.md` avec un frontmatter YAML puis un corps Markdown.

Champs portables :

- `name` requis, identique au dossier ;
- `description` requise, non vide, 1 024 caractères au maximum ;
- `license`, `compatibility` et `metadata` facultatifs ;
- `allowed-tools` expérimental et inégalement pris en charge.

N'ajouter `compatibility` que pour une dépendance réelle. Omettre `allowed-tools` par défaut. Ne pré-approuver `shell` ou `bash` qu'après revue complète du skill et de tous ses scripts ; une pré-approbation peut supprimer une barrière de confirmation face à un contenu malveillant.

## Validation avant hébergement

Exécuter le validateur fourni par ce skill :

```text
python scripts/validate_skill.py <chemin-du-skill>
```

Si `skills-ref` est installé, compléter avec :

```text
skills-ref validate <chemin-du-skill>
```

Vérifier aussi les conventions locales, les liens relatifs, les scripts et les tests comportementaux. Aucun validateur de structure ne prouve que le skill se déclenche au bon moment ou produit un bon résultat.

## GitHub CLI

Les commandes `gh skill` sont en préversion publique et peuvent évoluer. Avant de les prescrire, vérifier la version et l'aide disponibles :

```text
gh --version
gh skill --help
```

Pour un dépôt qui maintient et publie des skills, lancer une validation sans publication :

```text
gh skill publish --dry-run
```

N'utiliser `--fix` qu'après avoir examiné le diff produit. Ne lancer `gh skill publish`, un commit, un push ou la création d'une pull request que si l'utilisateur l'a demandé et après les contrôles locaux.

Pour un skill tiers, l'inspecter avant installation :

```text
gh skill preview OWNER/REPOSITORY SKILL
```

Les skills tiers ne sont pas vérifiés par GitHub. Rechercher les instructions cachées, les scripts inattendus, les accès réseau, les secrets et les permissions trop larges. Épingler une version ou un SHA lorsque la reproductibilité ou la sécurité l'exige.

## Versionnement

- Conserver des changements petits et révisables.
- Expliquer les modifications de méthode, de sécurité ou de périmètre dans la pull request.
- Tester après une mise à jour des outils ou du format.
- Ne pas promettre une auto-mise à jour sans supervision : les changements doivent être relus, comparés et évalués.

## Sources officielles à revérifier

- Spécification Agent Skills : https://agentskills.io/specification
- GitHub Copilot, ajout de skills : https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
- GitHub Copilot, skills sur GitHub et `gh skill` : https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- OpenAI, évaluation des skills : https://developers.openai.com/blog/eval-skills
