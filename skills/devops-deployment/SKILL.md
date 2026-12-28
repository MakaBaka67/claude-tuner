---
name: devops-deployment
description: Builds CI/CD, deployment, and operations workflows. Use when configuring GitHub Actions, containers, cloud deployment, monitoring, or releases.
---

# Devops Deployment

## Purpose

Make deployments repeatable, secure, observable, and recoverable.

## Workflow

1. Inspect architecture, build process, environment stages, secrets, hosting target, and current release flow.
2. Define artifacts, configuration boundaries, promotion, permissions, health checks, and rollback.
3. Build least-privilege pipelines with explicit triggers and protected secrets.
4. Configure health checks, logs, metrics, alerts, backups, and runbooks.
5. Test in non-production, verify deployment, and exercise rollback where safe.

## Quality checklist

- [ ] Secrets protected
- [ ] CI permissions minimal
- [ ] deploy traceable
- [ ] health checks and rollback defined
- [ ] production changes authorized.

## Guardrails

Use evidence from the actual project or supplied data. Clearly label assumptions. Preserve originals and private information. Ask before destructive or production operations. Never invent results, permissions, sources, or performance claims.
