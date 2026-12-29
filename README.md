# claude-tuner

**A role-based setup toolkit for Claude Code. Discover tools, preview them, and configure Claude for the work you do.**

[![Validate](https://github.com/mrdecomantre-hash/claude-tuner/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/mrdecomantre-hash/claude-tuner/actions/workflows/validate.yml)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Python%20stdlib-blue)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Tell `claude-tuner` what kind of work you do—software engineering, game development, video creation, or a custom role. It selects a matching role pack, discovers relevant public GitHub projects when needed, previews the proposed setup, and can clone selected repositories, register MCP servers, and apply role-specific instructions to your Claude Code configuration.

> **Important:** claude-tuner configures Claude Code; it does not fine-tune or retrain the underlying Claude model.

## Contents

- [Why claude-tuner?](#why-claude-tuner)
- [Features](#features)
- [Included role packs](#included-role-packs)
- [Requirements](#requirements)
- [Installation](#installation)
- [PyPI package](#pypi-package)
- [Quick start](#quick-start)
- [Skill library](#skill-library)
- [Skill marketplace](#skill-marketplace)
- [List and install skills](#list-and-install-skills)
- [Use the /tune skill](#use-the-tune-skill)
- [What happens during installation?](#what-happens-during-installation)
- [Configuration locations](#configuration-locations)
- [Safety and limitations](#safety-and-limitations)
- [Security metrics](#security-metrics)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Why claude-tuner?

Setting up Claude Code for a new kind of project can mean searching for MCP servers, cloning useful tools, and writing role-specific project instructions by hand. claude-tuner brings those steps into one small Python command-line utility.

It is intentionally lightweight: it uses Python's standard library, keeps role packs in readable JSON files, and asks before it changes your local setup. It does **not** download every tool on GitHub or install every result from a search.

## Features

- **Role-based packs:** 13 built-in profiles for software engineering, game development, video creation, data analysis, research, writing, marketing, study, DevOps, security, automation, product management, and UX design.
- **GitHub discovery:** search GitHub's public repository API for tools related to a role or custom task.
- **Preview mode:** use `--dry-run` to inspect a proposed setup before making changes.
- **Confirmation before changes:** asks before cloning repositories, registering MCP servers, or editing Claude instructions.
- **Claude Code MCP registration:** configured MCP commands are added through the `claude mcp add` CLI when available.
- **Role instructions:** matching templates are added to `~/.claude/CLAUDE.md`.
- **25 reusable skills:** focused workflows for software, games, video, AI, research, data, writing, learning, and marketing.
- **Skill installer:** list, preview, install all, or select individual skills.
- **Skill marketplace:** search bundled skills and browse a curated community catalogue; install skills with validation and overwrite protection.
- **Safe installation:** preserves existing customized skills and never executes skill instructions.
- **Claude Code slash command:** the included skill exposes a `/tune` workflow.
- **No Python package dependencies:** the CLI uses the Python standard library.

## Included role packs

| Role | Registry | Instruction template | Intended workflow |
|---|---|---|---|
| Software engineer | `registry/coder.json` | `templates/coder.CLAUDE.md` | Code navigation, documentation, GitHub workflows, testing |
| Game developer | `registry/gamedev.json` | `templates/gamedev.CLAUDE.md` | Game design and development workflows |
| Video creator | `registry/video.json` | `templates/video.CLAUDE.md` | Video editing, production and rendering |
| Data analyst | `registry/data-analyst.json` | `templates/data-analyst.CLAUDE.md` | Data cleaning, SQL, analysis, visualization and reporting |
| Researcher | `registry/researcher.json` | `templates/researcher.CLAUDE.md` | Evidence gathering, source evaluation and synthesis |
| Writer | `registry/writer.json` | `templates/writer.CLAUDE.md` | Drafting, editing and publishing |
| Marketer | `registry/marketer.json` | `templates/marketer.CLAUDE.md` | Audience research, messaging and campaigns |
| Student | `registry/student.json` | `templates/student.CLAUDE.md` | Learning, revision and academic research |
| DevOps engineer | `registry/devops.json` | `templates/devops.CLAUDE.md` | CI/CD, deployment, reliability and infrastructure |
| Security engineer | `registry/security.json` | `templates/security.CLAUDE.md` | Secure code review and application security |
| Automation engineer | `registry/automation.json` | `templates/automation.CLAUDE.md` | Scripting, integrations and repeatable workflows |
| Product manager | `registry/product-manager.json` | `templates/product-manager.CLAUDE.md` | Product discovery, requirements and prioritization |
| UX designer | `registry/designer.json` | `templates/designer.CLAUDE.md` | User flows, interface design and accessibility |

Role packs are editable JSON. Third-party repositories and MCP servers are suggestions, not security-reviewed endorsements. Check their documentation, maintenance status, requirements, and licenses before use.

## Requirements

- Python 3.9 or later.
- Git for cloning repositories.
- Claude Code CLI for MCP registration.
- Optional runtimes required by the MCP servers you choose.

Git, Claude Code, and other runtimes are not installed automatically.

## Installation

### macOS / Linux

```bash
git clone https://github.com/mrdecomantre-hash/claude-tuner.git
cd claude-tuner
python3 --version
```

### Windows PowerShell

```powershell
git clone https://github.com/mrdecomantre-hash/claude-tuner.git
Set-Location claude-tuner
py -3 --version
```

## PyPI package

A PyPI distribution is being prepared. After the first successful publication, install it with:

```bash
python -m pip install claude-tuner
```

The PyPI upload is not available until the maintainer completes the one-time Trusted Publisher setup and publishes a GitHub Release. See [docs/PUBLISHING.md](docs/PUBLISHING.md).

## Quick start

Preview a role setup before applying it:

```bash
python3 tuner.py coder --dry-run
python3 tuner.py gamedev --dry-run
python3 tuner.py video --dry-run
```

Apply a selected role after reviewing the preview:

```bash
python3 tuner.py coder
```

Search GitHub for tools related to a custom goal:

```bash
python3 tuner.py "rust backend development" --discover --dry-run
```

On Windows, use `py -3` instead of `python3`.

## Skill library

The repository includes 25 task-focused Claude Code skills. Each skill is stored in its own folder with a `SKILL.md` file and a short trigger description.

See [skills/README.md](skills/README.md) for the complete catalogue and authoring instructions.

## Skill marketplace

Browse the bundled library and community submissions:

```bash
python3 marketplace.py list
python3 marketplace.py search "game development"
python3 marketplace.py info code-review
python3 marketplace.py install code-review
```

The marketplace includes bundled skills plus a curated community index at
`marketplace/community-skills.json`. Community maintainers can propose entries
through pull requests. Review a third-party skill and its license before installing.
The marketplace downloads Markdown skill instructions only; it does not execute
commands from those files. It rejects invalid names, unsafe paths, invalid
frontmatter, and oversized files, and it never overwrites an existing skill.

See [marketplace/README.md](marketplace/README.md) for the catalogue format and
community submission process.

## List and install skills

```bash
python3 tuner.py --list-skills
python3 tuner.py --install-skills --dry-run
python3 tuner.py --install-skills
python3 tuner.py --install-skills --skill code-review --skill game-development
```

Skills are installed to `~/.claude/skills/<skill-name>/SKILL.md`. Existing
customized skills are preserved.

## Use the /tune skill

Install `skill/SKILL.md` to `~/.claude/skills/tune/SKILL.md`, then invoke
`/tune I am a game developer` in Claude Code. The skill previews the setup and
asks for confirmation before installation.

## What happens during installation?

1. Reads the matching role pack from `registry/`.
2. Displays repository and MCP recommendations.
3. Searches GitHub when requested or when no curated repositories exist.
4. Stops without changing files in dry-run mode.
5. Requests confirmation before applying changes.
6. Clones approved repositories into `~/.claude/tuner-repos/`.
7. Registers configured MCP servers when Claude Code is available.
8. Adds or refreshes the role instructions in `~/.claude/CLAUDE.md`.

## Configuration locations

| Item | Location |
|---|---|
| Role packs | `registry/*.json` |
| Community skill index | `marketplace/community-skills.json` |
| Role templates | `templates/*.CLAUDE.md` |
| Tune skill | `skill/SKILL.md` |
| Bundled skills | `skills/<skill-name>/SKILL.md` |
| Installed skills | `~/.claude/skills/<skill-name>/SKILL.md` |

## Safety and limitations

- Use dry-run before applying a role setup.
- Review third-party repositories and skills before installing.
- Marketplace entries are curated, not guaranteed safe or compatible.
- Marketplace installation downloads Markdown only and never executes it.
- Skill files are limited to 256 KiB and must pass frontmatter validation.
- Existing skill directories are never overwritten.
- GitHub discovery is subject to public API rate limits.
- MCP servers may launch external programs when used; understand their commands.

## Security metrics

The repository runs [OpenSSF Scorecard](.github/workflows/scorecard.yml) to
assess security practices and publish machine-readable results to GitHub code
scanning. See [docs/SECURITY-METRICS.md](docs/SECURITY-METRICS.md) for how to
inspect results and why Scorecard is different from OpenSSF Criticality Score.

## Troubleshooting

**Python is not recognized on Windows:** use `py -3`.

**A marketplace skill is not found:** check its exact name in `python3 marketplace.py list`.

**A community skill fails validation:** verify its public repository, exact SKILL.md path, YAML frontmatter name, and UTF-8 encoding.

**GitHub discovery fails:** check internet access and retry after API rate limits reset.

## Contributing

Contributions are welcome: new role packs, skills, community marketplace entries,
tests, safer installation behavior, and documentation improvements. Read
[CONTRIBUTING.md](CONTRIBUTING.md), [marketplace/README.md](marketplace/README.md),
and [docs/PUBLISHING.md](docs/PUBLISHING.md) before opening a pull request.

## License

Released under the [MIT License](LICENSE). Third-party skills and projects retain
their own licenses and terms.

---

Built for developers who want a repeatable, inspectable way to prepare Claude Code
for different workflows.
