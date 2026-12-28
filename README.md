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
- [Quick start](#quick-start)
- [Skill library](#skill-library)
- [List and install skills](#list-and-install-skills)
- [Use the /tune skill](#use-the-tune-skill)
- [What happens during installation?](#what-happens-during-installation)
- [Configuration locations](#configuration-locations)
- [Safety and limitations](#safety-and-limitations)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Keywords and GitHub topics](#keywords-and-github-topics)

## Why claude-tuner?

Setting up Claude Code for a new kind of project can mean searching for MCP servers, cloning useful tools, and writing role-specific project instructions by hand. claude-tuner brings those steps into one small Python command-line utility.

It is intentionally lightweight: it uses Python's standard library, keeps role packs in readable JSON files, and asks before it changes your local setup. It does **not** download every tool on GitHub or install every result from a search.

## Features

- **Role-based packs:** separate registries and instruction templates for coding, game development, and video creation.
- **GitHub discovery:** search GitHub's public repository API for tools related to a role or custom task.
- **Preview mode:** use `--dry-run` to inspect a proposed setup before making changes.
- **Confirmation before changes:** the installer asks before cloning repositories, registering MCP servers, or editing the Claude instructions file.
- **Shallow cloning:** selected repositories are cloned with Git's `--depth 1` option to reduce download size.
- **Claude Code MCP registration:** configured MCP commands are added through the `claude mcp add` CLI when it is available.
- **Role instructions:** matching templates are added to `~/.claude/CLAUDE.md`.
- **Role template updates:** marked template sections can be refreshed without duplicating the same managed block.
- **25 reusable skills:** focused workflows for software, games, video, AI, research, data, writing, learning, and marketing.
- **Skill installer:** list the catalogue, preview installation, install all skills, or select individual skills.
- **Safe installation:** copies skills to your personal Claude Code directory and never overwrites a different existing skill.
- **Claude Code slash command:** the included skill exposes a `/tune` workflow.
- **No Python package dependencies:** the CLI relies on the Python standard library.

## Included role packs

| Role | Registry | Instruction template | Intended workflow |
|---|---|---|---|
| Software engineer | `registry/coder.json` | `templates/coder.CLAUDE.md` | Code navigation, documentation, GitHub workflows, browser testing, reusable skills |
| Game developer | `registry/gamedev.json` | `templates/gamedev.CLAUDE.md` | Unity, Godot, Unreal, Blender, editor integration, game project workflows |
| Video creator | `registry/video.json` | `templates/video.CLAUDE.md` | FFmpeg media workflows, Remotion, video editing and rendering |

Role packs are editable JSON. Repository and MCP entries are recommendations/configuration, not an endorsement or security audit of the third-party projects. Check each project's current documentation, maintenance status, requirements, and license before using it.

## Requirements

| Requirement | Needed for |
|---|---|
| Python 3.9 or later | Running claude-tuner |
| Git | Cloning selected repositories |
| Claude Code CLI (`claude`) | Registering MCP servers |
| Node.js and `npx` | Starting npm-based MCP servers listed in a role pack |
| `uv` / `uvx` | Starting the Blender MCP command in the game-development pack |

Git, Claude Code, Node.js, and uv are not installed automatically by claude-tuner. Install only the tools needed for the role you plan to use.

## Installation

### macOS / Linux

```bash
git clone https://github.com/mrdecomantre-hash/claude-tuner.git
cd claude-tuner
python3 --version
git --version
```

### Windows PowerShell

```powershell
git clone https://github.com/mrdecomantre-hash/claude-tuner.git
Set-Location claude-tuner
py --version
git --version
```

There are no `pip install` steps for the current CLI.

## Quick start

Always preview a pack first.

### 1. Preview a built-in role

macOS / Linux:

```bash
python3 tuner.py coder --dry-run
python3 tuner.py gamedev --dry-run
python3 tuner.py video --dry-run
```

Windows PowerShell:

```powershell
py -3 tuner.py coder --dry-run
py -3 tuner.py gamedev --dry-run
py -3 tuner.py video --dry-run
```

### 2. Apply a role pack

After reviewing the preview, run the selected role without `--dry-run`:

```bash
python3 tuner.py coder
```

Replace `coder` with `gamedev` or `video` as needed. The program asks you to type `y` before it begins the installation actions.

### 3. Discover tools for a custom goal

```bash
python3 tuner.py "rust backend development" --discover --dry-run
python3 tuner.py "AI video generation" --discover --dry-run
```

A custom goal does not automatically create a new instruction template. It searches GitHub for relevant public repositories and previews the results. Review results carefully before approving a run.

### 4. Check registered MCP servers

If Claude Code is installed:

```bash
claude mcp list
```

The exact commands required by a server can change. Follow that server's official installation and configuration documentation if registration fails.

## Skill library

The repository includes 25 task-focused Claude Code skills. Each skill is stored in its own folder with a SKILL.md file and a short trigger description.

| Area | Skills |
|---|---|
| Software and engineering | Planning, debugging, code review, testing, security, Git, frontend, backend, API, mobile, DevOps, automation |
| Games and creative | Game design, game development, video production, video editing, 3D art and animation |
| AI, research, and data | AI/ML engineering, data analysis, research and fact-checking, spreadsheet analysis |
| General work | Writing and editing, learning tutor, marketing content, Claude Code role tuning |

See [skills/README.md](skills/README.md) for the full catalogue and authoring instructions.

## List and install skills

List every bundled skill:

```bash
python3 tuner.py --list-skills
```

Preview installation without changing your computer:

```bash
python3 tuner.py --install-skills --dry-run
```

Install all skills after reviewing the preview:

```bash
python3 tuner.py --install-skills
```

Install only selected skills:

```bash
python3 tuner.py --install-skills --skill code-review --skill game-development --skill video-editing
```

On Windows PowerShell, use `py -3` instead of `python3`.

Skills are installed to `~/.claude/skills/<skill-name>/SKILL.md`, so they are available across Claude Code projects on that machine. Existing customized skills are never overwritten. Start or restart Claude Code after installation, then invoke a skill such as `/code-review` or `/video-editing`.

## Use the /tune skill

The repository includes a Claude Code skill at `skill/SKILL.md`. To install it in your personal Claude Code skills directory:

### macOS / Linux

```bash
mkdir -p ~/.claude/skills/tune
cp skill/SKILL.md ~/.claude/skills/tune/SKILL.md
```

### Windows PowerShell

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills\tune" | Out-Null
Copy-Item "skill/SKILL.md" "$HOME\.claude\skills\tune\SKILL.md"
```

Then open Claude Code and try:

```text
/tune I am a game developer
```

The skill instructs Claude to preview the proposed role setup and request confirmation before installation. The skill calls the local Python script, so keep the repository available at the path from which you intend to run it, or adjust the skill instructions to your installation location.

## What happens during installation?

For a built-in role, the current CLI follows this sequence:

1. Reads the matching JSON file from `registry/`.
2. Displays the repositories and MCP server commands listed in that role pack.
3. Searches GitHub when `--discover` is specified or no curated repositories are present.
4. Stops without making changes when `--dry-run` is enabled.
5. Requests confirmation before continuing.
6. Shallow-clones configured repositories into `~/.claude/tuner-repos/`.
7. Registers configured MCP servers with `claude mcp add` when the Claude Code CLI is on `PATH`.
8. Adds or refreshes the matching instruction template in `~/.claude/CLAUDE.md`.

GitHub discovery currently requests up to five repositories, sorts by stars, and uses GitHub's unauthenticated public search API. Search results are not a guarantee of quality, compatibility, maintenance, licensing, or safety.

## Configuration locations

| Item | Location |
|---|---|
| Curated role packs | `registry/*.json` |
| Role instruction templates | `templates/*.CLAUDE.md` |
| Tune command skill | `skill/SKILL.md` |
| Reusable skills | `skills/<skill-name>/SKILL.md` |
| Cloned repositories | `~/.claude/tuner-repos/` |
| Claude instruction file | `~/.claude/CLAUDE.md` |

The repository layout:

```text
claude-tuner/
├── .github/
│   └── workflows/
│       └── validate.yml
├── registry/
│   ├── coder.json
│   ├── gamedev.json
│   └── video.json
├── skill/
│   └── SKILL.md
├── templates/
│   ├── coder.CLAUDE.md
│   ├── gamedev.CLAUDE.md
│   └── video.CLAUDE.md
├── tuner.py
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

## Safety and limitations

claude-tuner makes local configuration changes, so review the preview and the source repositories before approving an installation.

- **Preview first:** use `--dry-run` before every new role or custom discovery query.
- **Review third-party projects:** the current tool does not perform a full malware scan, license audit, dependency audit, or maintenance assessment.
- **Understand MCP commands:** MCP server commands are stored in Claude Code's configuration and may launch external programs when the server is used.
- **Review role instructions:** templates are added to your personal `~/.claude/CLAUDE.md` file. Back up that file if it contains important custom instructions.
- **Custom role behavior:** custom search terms discover repositories; they do not generate new role templates or guarantee a complete development environment.
- **Network and API limits:** GitHub discovery requires internet access and may be affected by GitHub's unauthenticated API rate limits.
- **No bulk install:** the tool does not clone every result from GitHub. It is designed for deliberate, role-specific setup.

To remove an MCP server, use the Claude Code CLI's supported `claude mcp remove <server-name>` command. To remove cloned repositories, inspect and delete the relevant folder under `~/.claude/tuner-repos/`. To undo role instructions, edit `~/.claude/CLAUDE.md` and remove the section marked for that role.

## Troubleshooting

**`git` is not recognized**

Install Git and make sure it is available in your terminal's `PATH`, then reopen the terminal.

**`python3` is not recognized on Windows**

Use `py -3 tuner.py <role>` instead.

**An MCP server does not start**

Check the server's official README and prerequisites. For npm-based entries, confirm Node.js and `npx` are installed. For the Blender entry, confirm `uv` / `uvx` is installed and the supported Blender setup is available.

**GitHub discovery returns an error or no results**

Check internet connectivity, retry later if the public API rate limit was reached, and try a more specific search phrase.

**A repository was already cloned**

The current CLI detects an existing destination directory and skips cloning it. Update or remove that clone manually if you need a different version.

## Contributing

Contributions are welcome: new role packs, well-maintained MCP servers, useful repository recommendations, safer installation behavior, tests, and documentation improvements.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Please include source links, license information, prerequisites, and a short explanation of why a tool belongs in a role pack.

## License

This project is released under the [MIT License](LICENSE). Third-party repositories, packages, MCP servers, and models retain their own licenses and terms.

## Keywords and GitHub topics

**Search keywords:** Claude Code, Claude Code setup, Claude Code configuration, Claude Code skills, MCP server manager, Model Context Protocol, GitHub repository discovery, AI coding assistant, developer productivity, role-based developer tools, game development AI, video creation workflow, Python CLI, automation.

**Suggested GitHub topics:**  
`claude-code` · `claude-code-tools` · `mcp` · `model-context-protocol` · `developer-tools` · `ai-agents` · `agent-skills` · `github-api` · `python` · `cli` · `automation` · `game-development` · `video-editing` · `developer-productivity`

---

Built for developers who want a repeatable, inspectable way to prepare Claude Code for different workflows.

For copy-ready repository About metadata, the recommended short description, topic tags, and social-preview guidance, see [docs/REPOSITORY-METADATA.md](docs/REPOSITORY-METADATA.md).


## Skill format

Every bundled skill follows Claude Code's folder-based skill format: a separate directory containing SKILL.md with YAML frontmatter and task instructions. Skills are Markdown workflows; they do not by themselves install external programs, grant permissions, or connect paid services.

To add a skill, create `skills/<kebab-case-name>/SKILL.md`, make the frontmatter name match the folder, and write a concise description that tells Claude when to use it. Add the skill to the catalogue and, when appropriate, to a role pack's skills list.
