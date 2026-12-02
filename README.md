# Agent Skill Creator

Un Agent Skill généraliste pour créer, adapter, auditer et évaluer d'autres skills selon la spécification ouverte Agent Skills.

Le skill sépare :

- la méthode principale dans `SKILL.md` ;
- les principes de conception ;
- l'évaluation du déclenchement et du résultat ;
- l'hébergement optionnel sur GitHub ;
- la validation déterministe de la structure.

## Installation avec GitHub CLI

```bash
gh skill install SixCamille/skill-creator agent-skill-creator
```

Les commandes `gh skill` sont actuellement en préversion publique. Pour une installation manuelle, copiez le dossier `skills/agent-skill-creator` dans le répertoire de skills reconnu par votre agent.

## Validation

```bash
python skills/agent-skill-creator/scripts/validate_skill.py skills/agent-skill-creator
```

Le contenu s'appuie sur la spécification Agent Skills et sur des recommandations récentes d'OpenAI, GitHub et Anthropic.
