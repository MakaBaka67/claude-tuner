# Security Policy

## Supported versions

Security reports are currently handled for the latest version on the default branch. There is no formal release support matrix yet.

## Reporting a vulnerability

Please do not disclose credentials, exploit details, or an unpatched vulnerability in a public issue.

Use GitHub's **Report a vulnerability** feature in the repository's Security tab when it is available. Include:

- A clear description of the issue.
- Steps to reproduce, using a safe test environment.
- Potential impact.
- A suggested mitigation, if known.

Do not include real API keys, tokens, passwords, private keys, or personal data in a report.

## Security considerations

claude-tuner can clone third-party repositories and register external MCP commands in a user's Claude Code configuration. Users should:

1. Run `--dry-run` before approving a setup.
2. Inspect repository URLs, licenses, source code, and installation instructions.
3. Understand each MCP command before registering it.
4. Use least-privilege credentials and never store secrets in this repository.
5. Keep Git, Python, Node.js, Claude Code, and external tools updated.

The current release does not provide a malware scanner, comprehensive dependency audit, license compatibility engine, sandbox, or guarantee that a discovered repository is safe. GitHub search results and curated registry entries must be reviewed by the user.

## Secret handling

Never commit API keys, access tokens, passwords, private keys, `.env` files, or personal Claude configuration. If a credential is exposed, revoke or rotate it immediately; deleting it from the latest commit does not necessarily remove it from Git history.
