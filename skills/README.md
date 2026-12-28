# Claude Code Skill Library

This catalogue contains 25 task-focused Claude Code skills. Each skill lives in its own kebab-case folder and contains a SKILL.md file with YAML frontmatter and task instructions.

## Install

From the repository root:

```bash
python3 tuner.py --list-skills
python3 tuner.py --install-skills --dry-run
python3 tuner.py --install-skills
```

On Windows PowerShell, use `py -3` instead of `python3`.

Install selected skills:

```bash
python3 tuner.py --install-skills --skill code-review --skill game-development
```

The installer copies skills to the personal Claude Code skills directory at `~/.claude/skills/<skill-name>/SKILL.md`. Existing customized skills are never overwritten.

## Catalogue

### Software and engineering
- /project-planning
- /debugging
- /code-review
- /test-engineering
- /security-review
- /git-workflow
- /frontend-development
- /backend-development
- /api-design
- /mobile-development
- /devops-deployment
- /automation-scripting

### Games and creative production
- /game-design
- /game-development
- /video-production
- /video-editing
- /3d-art-animation

### AI, research, and data
- /ai-ml-engineering
- /data-analysis
- /research-fact-checking
- /spreadsheet-analysis

### Writing, learning, and marketing
- /writing-editing
- /learning-tutor
- /marketing-content
- /tune

## Add a skill

Create `skills/<kebab-case-name>/SKILL.md`. Include YAML frontmatter with a matching `name` and a concise `description` that tells Claude when to use the skill. Put the actual procedure in the Markdown body. Keep skills focused and composable, and never claim a dependency or integration that the skill does not provide.
