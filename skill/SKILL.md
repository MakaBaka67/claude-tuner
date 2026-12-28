---
name: tune
description: Discover, install, and configure GitHub repositories, MCP servers, and CLAUDE.md templates for a user's role (coder, gamedev, video, or a custom goal).
---

# Tune Claude Code for a role

When the user invokes `/tune <role or goal>`:

1. Identify the closest built-in role pack: `coder`, `gamedev`, or `video`.
2. For a custom goal, use the goal as the discovery query.
3. Preview the plan first with `python3 tuner.py "<role or goal>" --discover --dry-run` (or the corresponding built-in role with `--dry-run`).
4. Explain which repositories, MCP commands, and instructions are proposed.
5. Ask for confirmation before installation.
6. Only after approval, run `python3 tuner.py <role>` without `--dry-run`.
7. Run `claude mcp list` when the Claude Code CLI is available and report what was successfully registered.
8. Be transparent about failures, missing prerequisites, and unsupported roles.

Never claim a repository, MCP server, or dependency was installed unless it was verified.
