---
name: automation-scripting
description: Automates repetitive developer and office workflows. Use when writing scripts, batch-processing files, integrating APIs, or scheduling routine tasks.
---

# Automation Scripting

## Purpose

Replace repetitive manual work with a safe, observable, reversible automation.

## Workflow

1. Map the process, inputs, outputs, permissions, failure points, and volume.
2. Choose the simplest suitable tool and check platform support before adding dependencies.
3. Design validation, idempotency, preview mode, logging, retries, and recovery behavior.
4. Implement safe path handling, least privilege, bounded concurrency, timeouts, and clear exit codes.
5. Test on temporary data, simulate failures, and document setup, usage, rollback, and limitations.

## Quality checklist

- [ ] Scope clear
- [ ] repeat runs safe
- [ ] partial failures reported
- [ ] credentials protected
- [ ] dry-run or test mode available.

## Guardrails

Use evidence from the actual project or supplied data. Clearly label assumptions. Preserve originals and private information. Ask before destructive or production operations. Never invent results, permissions, sources, or performance claims.
