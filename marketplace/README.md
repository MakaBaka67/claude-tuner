# Claude Tuner Skill Marketplace

The marketplace CLI makes Claude Tuner's bundled skills searchable and provides a
curated index for community-contributed Claude Code skills.

## Browse skills

Run these commands from the repository root:

```bash
python3 marketplace.py list
python3 marketplace.py search "game development"
python3 marketplace.py info code-review
python3 marketplace.py install code-review
```

On Windows, use `py -3` instead of `python3`.

Installation always asks for confirmation and preserves an existing skill directory.
Community skills are downloaded as Markdown instructions only; the marketplace does
not execute code from a skill. Review a community skill's contents and source
repository before installing it.

## Community catalogue

Community entries live in `marketplace/community-skills.json`. A catalogue entry
has this shape:

```json
{
  "name": "example-skill",
  "description": "A concise explanation of what the skill does and when to use it.",
  "repo": "OWNER/REPOSITORY",
  "path": "skills/example-skill/SKILL.md",
  "ref": "main"
}
```

The skill's YAML frontmatter name must exactly match the catalogue name. The
description must be non-empty. Use a stable branch or, preferably, a reviewed
release tag. Keep the path within the repository and point it to a SKILL.md file.

## Submit a skill

1. Publish a working Claude Code skill in a public GitHub repository.
2. Confirm that its license permits redistribution and that its instructions are safe.
3. Open a pull request adding one entry to `community-skills.json`.
4. Include the source repository, exact skill path, version/ref, license, and a
   short explanation of the skill's purpose in the pull request description.
5. Keep the skill focused, tested, and free of secrets or hidden installation steps.

Submissions are reviewed before they are added to the shared catalogue. Inclusion
is not a security audit or endorsement. Users should inspect third-party instructions
before installing or running anything they recommend.

## Safety behavior

- Only GitHub owner/repository identifiers and relative SKILL.md paths are accepted.
- Community downloads use HTTPS from raw.githubusercontent.com.
- Files larger than 256 KiB or invalid UTF-8/frontmatter are rejected.
- Skill names must use lowercase kebab-case.
- Existing skill directories are never overwritten.
- No shell commands from a skill are executed by the marketplace.
