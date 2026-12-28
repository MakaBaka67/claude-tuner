import argparse
import json
import shutil
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CLAUDE_DIR = Path.home() / ".claude"
INSTALL_ROOT = CLAUDE_DIR / "tuner-repos"
REGISTRY_DIR = Path(__file__).parent / "registry"
TEMPLATES_DIR = Path(__file__).parent / "templates"


def load_pack(role: str) -> dict:
    """Load a built-in role pack, if one exists."""
    if not role.replace("-", "").replace("_", "").isalnum():
        return {"role": role, "mcp_servers": [], "git_repos": []}

    pack_path = REGISTRY_DIR / f"{role}.json"
    if not pack_path.is_file():
        return {"role": role, "mcp_servers": [], "git_repos": []}
    return json.loads(pack_path.read_text(encoding="utf-8"))


def search_github_repos(query: str, limit: int = 5) -> list[dict]:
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


def valid_github_clone_url(url: str) -> bool:
    """Allow HTTPS GitHub clone URLs only."""
    parsed = urllib.parse.urlparse(url)
    path_parts = [part for part in parsed.path.strip("/").split("/") if part]
    return (
        parsed.scheme == "https"
        and parsed.netloc.lower() == "github.com"
        and len(path_parts) >= 2
        and all(part not in {".", ".."} for part in path_parts)
    )


def apply_claude_md(role: str, dry_run: bool) -> None:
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
            print(
                f"[CLAUDE.md] Found an old or unclosed '{role}' marker. "
                "Leaving the file unchanged to protect existing content."
            )
            return
        end += len(end_marker)
        updated = current[:start] + new_block + current[end:]
    else:
        separator = "\n\n" if current and not current.endswith("\n") else "\n" if current else ""
        updated = current + separator + new_block + "\n"

    target.write_text(updated, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Preview and configure Claude Code for a development role"
    )
    parser.add_argument(
        "role", help="Role name or custom goal (e.g. coder, gamedev, video)"
    )
    parser.add_argument(
        "--discover",
        action="store_true",
        help="Also search GitHub for additional repositories",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview actions without cloning, registering MCP servers, or editing files",
    )
    args = parser.parse_args()

    role = args.role.strip().lower()
    pack = load_pack(role)
    repos = list(pack.get("git_repos", []))
    mcp_servers = list(pack.get("mcp_servers", []))

    if args.discover or not repos:
        print(f"Searching GitHub for '{args.role}' repositories...")
        discovered = search_github_repos(args.role)
        known = {item.get("name") for item in repos}
        repos.extend(item for item in discovered if item.get("name") not in known)

    print(f"\nFound {len(repos)} repository suggestion(s) for '{args.role}':")
    for index, repository in enumerate(repos, 1):
        stars = f" ({repository['stars']} stars)" if "stars" in repository else ""
        print(
            f"  {index}. {repository.get('name', 'unknown')}{stars} - "
            f"{repository.get('description', '')}"
        )

    if mcp_servers:
        print(f"\nMCP servers to register ({len(mcp_servers)}):")
        for server in mcp_servers:
            print(f"  - {server['name']}: {' '.join(server['command'])}")

    if args.dry_run:
        apply_claude_md(role, dry_run=True)
        print("\nDry run complete. No files were changed and no tools were installed.")
        return

    confirm = input(
        "\nClone repositories, register MCP servers, and update "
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
            subprocess.run(
                ["git", "clone", "--depth", "1", url, str(destination)],
                check=True,
            )
        except (subprocess.CalledProcessError, FileNotFoundError) as exc:
            print(f"Clone failed for {name}: {exc}")

    if shutil.which("claude"):
        for server in mcp_servers:
            command = server.get("command", [])
            server_name = server.get("name", "")
            if (
                not server_name
                or not isinstance(command, list)
                or not command
                or not all(isinstance(part, str) and part for part in command)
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

    apply_claude_md(role, dry_run=False)
    print(
        f"\nSetup attempt finished for '{args.role}'. "
        "Run 'claude mcp list' to inspect registered MCP servers."
    )


if __name__ == "__main__":
    main()
