# Contributing to claude-tuner

Thanks for helping improve `claude-tuner`. Contributions are welcome, including new role packs, high-quality MCP server recommendations, safer installation behavior, tests, and documentation.

## Before opening a pull request

- Check existing role packs and avoid duplicate repositories or MCP server names.
- Prefer projects with clear documentation, an identifiable maintainer, a suitable license, and recent maintenance.
- Verify that the repository URL and installation command are correct.
- Explain prerequisites such as Node.js, Python, `uv`, API keys, operating-system support, or editor versions.
- Never add tokens, passwords, private keys, or personal configuration files.

## Add a repository or MCP server

Edit the relevant JSON file under `registry/`. Entries should follow this general structure:

```json
{
  "role": "coder",
  "description": "Short description of the role pack",
  "mcp_servers": [
    {
      "name": "server-name",
      "command": ["npx", "-y", "package-name"]
    }
  ],
  "git_repos": [
    {
      "name": "owner/repository",
      "url": "https://github.com/owner/repository.git",
      "description": "What the repository contributes to this workflow"
    }
  ]
}
```

Use the actual supported command from the project's documentation. Do not add a command simply because it appears in an example.

## Add a role pack

1. Create `registry/<role>.json`.
2. Create `templates/<role>.CLAUDE.md`.
3. Keep the template concise, specific, and useful.
4. Add the role to the README table.
5. Preview it locally:

   ```bash
   python3 tuner.py <role> --dry-run
   ```

## Validate changes

Run:

```bash
python3 -m py_compile tuner.py
python3 -m json.tool registry/coder.json > /dev/null
python3 -m json.tool registry/gamedev.json > /dev/null
python3 -m json.tool registry/video.json > /dev/null
python3 tuner.py coder --dry-run
```

The GitHub Actions workflow also validates Python syntax, registry structure, and repository URL formats on relevant pushes and pull requests.

## Pull request checklist

- [ ] The change has a clear purpose.
- [ ] New repository links and commands were checked against official documentation.
- [ ] New registry JSON is valid.
- [ ] Matching role template exists, when applicable.
- [ ] No secrets or unrelated generated files are included.
- [ ] README and examples are updated.
- [ ] Local validation commands pass.

Use a descriptive commit or pull request title, for example `feat(registry): add a data-science role pack`.

## Report a security concern

Please do not publish exploitable details in a public issue. Follow [SECURITY.md](SECURITY.md) for responsible reporting.
