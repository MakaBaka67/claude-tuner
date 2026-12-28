---
name: api-design
description: Designs REST, GraphQL, RPC, webhook, and service interfaces. Use when creating or evolving APIs and integration contracts.
---

# Api Design

## Purpose

Create APIs that are predictable for clients, secure, and compatible over time.

## Workflow

1. Identify consumers, use cases, domain concepts, trust boundaries, and existing API conventions.
2. Define operations or resources, schemas, validation, errors, pagination, filtering, and versioning.
3. Specify authentication, authorization, rate limits, idempotency, retries, timeouts, and webhook verification where relevant.
4. Document compatibility, deprecation, examples, and schema artifacts.
5. Review from a client perspective and add contract tests for success, invalid input, permissions, and failures.

## Quality checklist

- [ ] Consistent semantics
- [ ] stable errors
- [ ] security at boundaries
- [ ] pagination and idempotency defined
- [ ] backward compatibility addressed.

## Guardrails

Inspect the real project before proposing changes. State assumptions and platform limitations. Preserve source files and user data. Ask before destructive, external, or privileged actions. Report what was changed and verified. Do not invent capabilities, test results, or media rights.
