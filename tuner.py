import argparse
import json
import re
import shutil
import sys
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
_INSTALLED_DATA_DIR = Path(sys.prefix) / "share" / "claude-tuner"
if not (BASE_DIR / "registry").is_dir() and (_INSTALLED_DATA_DIR / "registry").is_dir():
    BASE_DIR = _INSTALLED_DATA_DIR
CLAUDE_DIR = Path.home() / ".claude"
INSTALL_ROOT = CLAUDE_DIR / "tuner-repos"
SKILL_INSTALL_ROOT = CLAUDE_DIR / "skills"
REGISTRY_DIR = BASE_DIR / "registry"
TEMPLATES_DIR = BASE_DIR / "templates"
SKILLS_DIR = BASE_DIR / "skills"
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def load_pack(role):
    """Load a built-in role pack, or return an empty custom-role pack."""
    if not role.replace("-", "").replace("_", "").isalnum():
        return {"role": role, "mcp_servers": [], "git_repos": [], "skills": []}
    pack_path = REGISTRY_DIR / f"{role}.json"
    if not pack_path.is_file():
        return {"role": role, "mcp_servers": [], "git_repos": [], "skills": []}
    return json.loads(pack_path.read_text(encoding="utf-8"))


def parse_skill_frontmatter(content):
    """Read name and description from a skill's YAML frontmatter."""
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip("'").strip('"')
    return fields


def discover_skills():
    """Return valid skill folders shipped with this repository."""
    discovered = []
    if not SKILLS_DIR.is_dir():
        return discovered
    for folder in sorted(SKILLS_DIR.iterdir()):
        if folder.is_symlink() or not folder.is_dir():
            continue
        if not SKILL_NAME_RE.fullmatch(folder.name):
            continue
        skill_file = folder / "SKILL.md"
        if skill_file.is_symlink() or not skill_file.is_file():
            continue
        content = skill_file.read_text(encoding="utf-8")
        metadata = parse_skill_frontmatter(content)
        name = metadata.get("name", folder.name)
        description = metadata.get("description", "").strip()
        if name != folder.name or not description or not content.strip():
            continue
        discovered.append({
            "name": name,
            "description": description,
            "path": skill_file,
            "content": content,
        })
    return discovered


def print_skills():
    """Print the available skill catalogue."""
    available = discover_skills()
    if not available:
        print("No valid skills were found in skills/.")
        return
    print(f"Available Claude Code skills ({len(available)}):\n")
    for skill in available:
        print(f"  /{skill['name']}")
        print(f"    {skill['description']}")


def install_skills(names=None, dry_run=False):
    """Install skills to ~/.claude/skills without overwriting existing content."""
    available = {skill["name"]: skill for skill in discover_skills()}
    selected_names = sorted(set(names)) if names else sorted(available)
    stats = {"installed": 0, "current": 0, "skipped": 0, "missing": 0}

    for name in selected_names:
        if not SKILL_NAME_RE.fullmatch(name):
            print(f"Skipping invalid skill name: {name!r}")
            stats["missing"] += 1
            continue
        skill = available.get(name)
        if skill is None:
            print(f"Skill not found: {name}")
            stats["missing"] += 1
            continue

        destination = SKILL_INSTALL_ROOT / name
        destination_file = destination / "SKILL.md"
        if destination.exists() or destination.is_symlink():
            if destination.is_symlink():
                print(f"Preserved existing symlink: {destination}")
                stats["skipped"] += 1
                continue
            if destination_file.is_file() and not destination_file.is_symlink():
                try:
                    existing = destination_file.read_text(encoding="utf-8")
                except OSError:
                    existing = None
                if existing == skill["content"]:
                    print(f"Already up to date: /{name}")
                    stats["current"] += 1
                else:
                    print(f"Preserved customized skill: {destination}")
                    stats["skipped"] += 1
            else:
                print(f"Preserved existing path conflict: {destination}")
                stats["skipped"] += 1
            continue

        if dry_run:
            print(f"Would install /{name} -> {destination}")
            stats["installed"] += 1
            continue

        try:
            destination.mkdir(parents=True, exist_ok=False)
            destination_file.write_text(skill["content"], encoding="utf-8")
            print(f"Installed: /{name}")
            stats["installed"] += 1
        except OSError as exc:
            print(f"Could not install /{name}: {exc}")
            try:
                destination.rmdir()
            except OSError:
                pass
            stats["skipped"] += 1
    return stats


def search_github_repos(query, limit=5):
    """Search public GitHub repositories. Results are suggestions, not security-reviewed."""
    params = urllib.parse.urlencode(
        {"q": f"{query} mcp OR claude", "sort": "stars", "order": "desc", "per_page": limit}
    )
    url = f"https://api.github.com/search/repositories?{params}"
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "claude-tuner", "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"GitHub discovery failed: {exc}")
        return []
    return [
        {
            "name": item["full_name"],
            "url": item["clone_url"],
            "stars": item["stargazers_count"],
            "description": item.get("description") or "",
        }
        for item in payload.get("items", [])
    ]


def valid_github_clone_url(url):
    """Allow HTTPS GitHub clone URLs only."""
    parsed = urllib.parse.urlparse(url)
    path_parts = [part for part in parsed.path.strip("/").split("/") if part]
    return (
        parsed.scheme == "https"
        and parsed.netloc.lower() == "github.com"
        and len(path_parts) >= 2
        and all(part not in {".", ".."} for part in path_parts)
    )


def apply_claude_md(role, dry_run):
    template = TEMPLATES_DIR / f"{role}.CLAUDE.md"
    if not template.is_file():
        return
    target = CLAUDE_DIR / "CLAUDE.md"
    start_marker = f"<!-- claude-tuner:{role} -->"
    end_marker = f"<!-- /claude-tuner:{role} -->"
    new_block = (
        f"{start_marker}\n"
        f"{template.read_text(encoding='utf-8').rstrip()}\n"
        f"{end_marker}"
    )
    print(f"[CLAUDE.md] Apply {template.name} -> {target}")
    if dry_run:
        return
    CLAUDE_DIR.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    start = current.find(start_marker)
    if start >= 0:
        end = current.find(end_marker, start)
        if end < 0:
            print(f"[CLAUDE.md] Unclosed '{role}' marker. Leaving the file unchanged.")
            return
        end += len(end_marker)
        updated = current[:start] + new_block + current[end:]
    else:
        separator = "\n\n" if current and not current.endswith("\n") else "\n" if current else ""
        updated = current + separator + new_block + "\n"
    target.write_text(updated, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(
        description="Discover, preview, and install Claude Code role packs and skills"
    )
    parser.add_argument("role", nargs="?", help="Role or custom goal, e.g. coder, gamedev, video")
    parser.add_argument("--discover", action="store_true", help="Also search GitHub for repositories")
    parser.add_argument("--dry-run", action="store_true", help="Preview without changing local files")
    parser.add_argument("--list-skills", action="store_true", help="List all bundled Claude Code skills")
    parser.add_argument(
        "--install-skills", action="store_true",
        help="Install all bundled skills, or only those selected with --skill"
    )
    parser.add_argument(
        "--skill", action="append", default=[],
        help="Skill name to install; repeat this option to select multiple skills"
    )
    args = parser.parse_args()

    if args.list_skills:
        if args.role or args.install_skills or args.skill:
            parser.error("--list-skills cannot be combined with role or install options")
        print_skills()
        return

    if args.install_skills:
        if args.role:
            parser.error("Do not provide a role with --install-skills")
        if args.dry_run:
            print("Previewing skill installation. No files will be changed.\n")
            install_skills(args.skill or None, dry_run=True)
            return
        selection = ", ".join(args.skill) if args.skill else "all bundled skills"
        confirm = input(
            f"Install {selection} into {SKILL_INSTALL_ROOT}? Existing skills will not be overwritten. [y/N]: "
        ).strip().lower()
        if confirm != "y":
            print("Aborted. No skills were installed.")
            return
        stats = install_skills(args.skill or None)
        print(
            f"\nSkill installation summary: {stats['installed']} installed, "
            f"{stats['current']} already current, {stats['skipped']} preserved/skipped, "
            f"{stats['missing']} not found."
        )
        return

    if args.skill:
        parser.error("--skill can only be used with --install-skills")
    if not args.role:
        parser.error("Provide a role, --list-skills, or --install-skills")

    role = args.role.strip().lower()
    pack = load_pack(role)
    repos = list(pack.get("git_repos", []))
    mcp_servers = list(pack.get("mcp_servers", []))
    role_skills = list(pack.get("skills", []))

    if args.discover or not repos:
        print(f"Searching GitHub for '{args.role}' repositories...")
        discovered = search_github_repos(args.role)
        known = {item.get("name") for item in repos}
        repos.extend(item for item in discovered if item.get("name") not in known)

    print(f"\nFound {len(repos)} repository suggestion(s) for '{args.role}':")
    for index, repository in enumerate(repos, 1):
        stars = f" ({repository['stars']} stars)" if "stars" in repository else ""
        print(f"  {index}. {repository.get('name', 'unknown')}{stars} - {repository.get('description', '')}")

    if mcp_servers:
        print(f"\nMCP servers to register ({len(mcp_servers)}):")
        for server in mcp_servers:
            print(f"  - {server['name']}: {' '.join(server['command'])}")

    if role_skills:
        print(f"\nClaude Code skills for this role ({len(role_skills)}):")
        for skill_name in role_skills:
            print(f"  - /{skill_name}")

    if args.dry_run:
        apply_claude_md(role, dry_run=True)
        if role_skills:
            print("\nSkill installation preview:")
            install_skills(role_skills, dry_run=True)
        print("\nDry run complete. No files were changed and no tools were installed.")
        return

    confirm = input(
        "\nClone repositories, register MCP servers, install role skills, and update "
        "~/.claude/CLAUDE.md? [y/N]: "
    ).strip().lower()
    if confirm != "y":
        print("Aborted. No installation actions were performed.")
        return

    INSTALL_ROOT.mkdir(parents=True, exist_ok=True)
    for repository in repos:
        name = repository.get("name", "")
        url = repository.get("url", "")
        if not valid_github_clone_url(url):
            print(f"Skipping invalid or non-GitHub HTTPS clone URL for {name!r}.")
            continue
        destination = INSTALL_ROOT / name.replace("/", "__")
        if destination.exists():
            print(f"Already cloned: {destination}")
            continue
        try:
            subprocess.run(["git", "clone", "--depth", "1", url, str(destination)], check=True)
        except (subprocess.CalledProcessError, FileNotFoundError) as exc:
            print(f"Clone failed for {name}: {exc}")

    if shutil.which("claude"):
        for server in mcp_servers:
            command = server.get("command", [])
            server_name = server.get("name", "")
            if not server_name or not isinstance(command, list) or not command or not all(
                isinstance(part, str) and part for part in command
            ):
                print(f"Skipping invalid MCP server entry: {server!r}")
                continue
            cmd = ["claude", "mcp", "add", server_name, "--", *command]
            print("Registering MCP server:", " ".join(cmd))
            result = subprocess.run(cmd, check=False)
            if result.returncode != 0:
                print(f"MCP registration failed for '{server_name}'")
    elif mcp_servers:
        print("Claude Code CLI not found; MCP registration was skipped.")

    if role_skills:
        stats = install_skills(role_skills)
        print(
            f"\nRole skills: {stats['installed']} installed, {stats['current']} current, "
            f"{stats['skipped']} preserved/skipped, {stats['missing']} missing."
        )
    apply_claude_md(role, dry_run=False)
    print(f"\nSetup attempt finished for '{args.role}'. Run 'claude mcp list' to inspect MCP servers.")


if __name__ == "__main__":
    main()
