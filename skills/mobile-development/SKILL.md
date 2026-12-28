---
name: mobile-development
description: Builds and troubleshoots Android, iOS, Flutter, React Native, and Expo apps. Use when implementing mobile screens, features, or release workflows.
---

# Mobile Development

## Purpose

Deliver mobile experiences that respect platform conventions and device constraints.

## Workflow

1. Inspect stack, supported OS versions, navigation, state management, permissions, build configuration, and release pipeline.
2. Define interactions and data flow, including offline behavior, weak networks, permissions, lifecycle, and accessibility.
3. Implement platform-appropriate UI and architecture; keep secrets on trusted servers and use secure local storage.
4. Test screen sizes, OS versions, lifecycle transitions, network states, and permission settings.
5. Run release builds and signing checks without exposing keystores; document store submission requirements.

## Quality checklist

- [ ] Platform conventions respected
- [ ] permissions minimized
- [ ] interrupted and offline states handled
- [ ] sensitive data stored safely
- [ ] release artifacts verified.

## Guardrails

Inspect the real project before proposing changes. State assumptions and platform limitations. Preserve source files and user data. Ask before destructive, external, or privileged actions. Report what was changed and verified. Do not invent capabilities, test results, or media rights.
