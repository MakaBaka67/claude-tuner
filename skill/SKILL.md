---
name: tune
description: Discovers and installs Claude Code role packs and reusable skills. Use when a user wants Claude configured for coding, games, video, or another kind of work.
---

# Tune Claude Code for a role

1. Identify the closest built-in role pack: coder, gamedev, or video.
2. Explain that the pack adds role instructions and installs listed skills; it does not fine-tune or retrain Claude.
3. Preview first with python3 tuner.py <role> --dry-run.
4. Show the proposed GitHub repositories, MCP commands, instruction template, and role-specific skills.
5. Ask for confirmation before installation.
6. After approval, run python3 tuner.py <role> and report exactly what installed or was skipped.
7. Check installed skill folders under ~/.claude/skills/ and run claude mcp list when the Claude Code CLI is available.
8. For custom goals, use --discover --dry-run and review public repository results before installing.

Use python3 tuner.py --list-skills to show the entire catalogue.
Use python3 tuner.py --install-skills --dry-run to preview all skills.
Use python3 tuner.py --install-skills to install all bundled skills.
Use repeated --skill arguments to install selected skills, for example --install-skills --skill code-review --skill game-development.

Never overwrite a customized personal skill. Never claim a tool or skill was installed unless the destination was verified.
