---
name: frontend-development
description: Builds and improves browser interfaces. Use when implementing React, Vue, Svelte, HTML, CSS, TypeScript, or frontend features.
---

# Frontend Development

## Purpose

Create responsive, accessible interfaces that fit the existing frontend stack.

## Workflow

1. Inspect the framework, routing, state management, design tokens, component library, and current page patterns.
2. Map the user journey and define loading, empty, success, error, disabled, and responsive states.
3. Implement semantic markup, typed data boundaries, reusable components, and styles consistent with existing conventions.
4. Handle forms, validation, focus, keyboard navigation, reduced motion, and screen-reader feedback.
5. Run linting, type checks, relevant tests, and inspect at representative viewport sizes.

## Quality checklist

- [ ] Uses existing stack
- [ ] responsive behavior works
- [ ] keyboard and screen-reader needs considered
- [ ] error and loading states handled
- [ ] no private credentials shipped to the browser.

## Guardrails

Inspect the real project before proposing changes. State assumptions and platform limitations. Preserve source files and user data. Ask before destructive, external, or privileged actions. Report what was changed and verified. Do not invent capabilities, test results, or media rights.
