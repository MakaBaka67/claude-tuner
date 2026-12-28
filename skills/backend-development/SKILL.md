---
name: backend-development
description: Builds and maintains server-side application logic. Use when creating services, background jobs, authentication flows, or backend integrations.
---

# Backend Development

## Purpose

Deliver reliable, secure server-side behavior consistent with project architecture.

## Workflow

1. Inspect runtime, framework, routing, service boundaries, persistence, configuration, and deployment model.
2. Define request contracts, authorization rules, validation, idempotency, failures, and data ownership.
3. Implement cohesive services, typed inputs, safe configuration, structured logs, and centralized error handling.
4. Consider timeouts, retries, rate limits, transactions, concurrency, background jobs, and graceful shutdown.
5. Add unit and integration tests, validate migrations, and document operational assumptions.

## Quality checklist

- [ ] Server-side permissions enforced
- [ ] contracts explicit
- [ ] failures safe and actionable
- [ ] retries and transactions deliberate
- [ ] tests cover error and duplicate-request cases.

## Guardrails

Inspect the real project before proposing changes. State assumptions and platform limitations. Preserve source files and user data. Ask before destructive, external, or privileged actions. Report what was changed and verified. Do not invent capabilities, test results, or media rights.
