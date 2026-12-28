---
name: game-development
description: Implements gameplay systems in an existing engine or custom runtime. Use when building mechanics, scenes, UI, physics, AI, or game tools.
---

# Game Development

## Purpose

Build playable systems that fit the project's engine, assets, and architecture.

## Workflow

1. Inspect engine version, project settings, scenes, prefabs or nodes, input maps, physics layers, assets, and scripts.
2. Define states, input, transitions, edge cases, and tunable parameters.
3. Implement modular components using engine-native conventions and keep frame-time work bounded.
4. Connect animation, audio, UI, physics, save state, and AI through clear interfaces.
5. Run the project, inspect console output, test in editor or build, and document playtest steps.

## Quality checklist

- [ ] Existing scene conventions respected
- [ ] state transitions covered
- [ ] input and physics consistent
- [ ] expensive per-frame work controlled
- [ ] feature actually tested or marked untested.

## Guardrails

Inspect the real project before proposing changes. State assumptions and platform limitations. Preserve source files and user data. Ask before destructive, external, or privileged actions. Report what was changed and verified. Do not invent capabilities, test results, or media rights.
