#!/usr/bin/env python3
"""Browse and install built-in and community Claude Code skills."""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import tuner

BASE_DIR = Path(__file__).resolve().parent
_INSTALLED_DATA_DIR = Path(sys.prefix) / "share" / "claude-tuner"
if not (BASE_DIR / "marketplace").is_dir() and (_INSTALLED_DATA_DIR / "marketplace").is_dir():
    BASE_DIR = _INSTALLED_DATA_DIR
COMMUNITY_INDEX = BASE_DIR / "marketplace" / "community-skills.json"
INSTALL_ROOT = Path.home() / ".claude" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_SKILL_BYTES = 256 * 1024


def load_community_skills():
    """Load and validate community catalogue entries without executing them."""
    if not COMMUNITY_INDEX.is_file():
        return []
    try:
        data = json.loads(COMMUNITY_INDEX.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read community catalogue: {exc}") from exc
    if not isinstance(data, list):
        raise ValueError("Community catalogue must be a JSON array.")
    entries = []
    seen = set()
    for item in data:
        if not isinstance(item, dict):
            continue
        name = item.get("name", "")
        description = item.get("description", "")
        repo = item.get("repo", "")
        path = item.get("path", "")
        ref = item.get("ref", "main")
        if (not isinstance(name, str) or not NAME_RE.fullmatch(name)
                or not isinstance(description, str) or not description.strip()
                or not isinstance(repo, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo)
                or not isinstance(path, str) or not path.endswith("SKILL.md")
                or path.startswith("/") or ".." in Path(path).parts
                or not isinstance(ref, str) or not ref or "/" in ref):
            continue
        if name in seen:
            continue
        seen.add(name)
        entries.append({
            "name": name, "description": description.strip(),
            "repo": repo, "path": path, "ref": ref,
            "source": "community",
        })
    return entries


def catalogue():
    """Combine repository-bundled skills with reviewed community submissions."""
    result = []
    for item in tuner.discover_skills():
        result.append({
            "name": item["name"], "description": item["description"],
            "source": "bundled",
        })
    names = {item["name"] for item in result}
    for item in load_community_skills():
        if item["name"] not in names:
            result.append(item)
    return sorted(result, key=lambda item: item["name"])


def search_skills(query):
    terms = [term for term in query.casefold().split() if term]
    matches = []
    for item in catalogue():
        haystack = (item["name"] + " " + item["description"]).casefold()
        if all(term in haystack for term in terms):
            matches.append(item)
    return matches


def fetch_community_skill(item):
    url = (
        "https://raw.githubusercontent.com/"
        + item["repo"] + "/"
        + urllib.parse.quote(item["ref"], safe="")
        + "/"
        + urllib.parse.quote(item["path"], safe="/")
    )
    request = urllib.request.Request(
        url, headers={"User-Agent": "claude-tuner-marketplace", "Accept": "text/plain"}
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            content = response.read(MAX_SKILL_BYTES + 1)
    except (urllib.error.URLError, TimeoutError) as exc:
        raise ValueError(f"Could not download skill from GitHub: {exc}") from exc
    if len(content) > MAX_SKILL_BYTES:
        raise ValueError("Skill file is larger than the 256 KiB safety limit.")
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("Skill file is not valid UTF-8.") from exc
    metadata = tuner.parse_skill_frontmatter(text)
    if metadata.get("name") != item["name"] or not metadata.get("description") or not text.strip():
        raise ValueError("Downloaded SKILL.md failed frontmatter validation.")
    return text


def install_skill(name):
    """Install a bundled or indexed community skill without overwriting user work."""
    item = next((entry for entry in catalogue() if entry["name"] == name), None)
    if item is None:
        raise ValueError(f"Skill not found: {name}")
    destination = INSTALL_ROOT / name
    target = destination / "SKILL.md"
    if destination.exists() or destination.is_symlink():
        raise ValueError(f"Destination already exists; preserving it: {destination}")
    if item["source"] == "bundled":
        stats = tuner.install_skills([name])
        if stats["installed"] != 1:
            raise ValueError(f"Bundled skill was not installed (status: {stats}).")
        return target
    content = fetch_community_skill(item)
    destination.mkdir(parents=True, exist_ok=False)
    try:
        target.write_text(content, encoding="utf-8")
    except OSError:
        try:
            target.unlink(missing_ok=True)
            destination.rmdir()
        except OSError:
            pass
        raise
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description="Browse the Claude Tuner skill marketplace")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List bundled and indexed community skills")
    search_parser = sub.add_parser("search", help="Search skill names and descriptions")
    search_parser.add_argument("query", help="Words to search for")
    info_parser = sub.add_parser("info", help="Show details about a skill")
    info_parser.add_argument("name")
    install_parser = sub.add_parser("install", help="Install a skill from the marketplace")
    install_parser.add_argument("name")
    args = parser.parse_args(argv)

    try:
        if args.command == "list":
            items = catalogue()
        elif args.command == "search":
            items = search_skills(args.query)
        elif args.command == "info":
            items = [item for item in catalogue() if item["name"] == args.name]
        else:
            item = next((entry for entry in catalogue() if entry["name"] == args.name), None)
            if item is None:
                raise ValueError(f"Skill not found: {args.name}")
            print(f"Skill: {item['name']}\nSource: {item['source']}\n{item['description']}")
            confirm = input("Install this skill into ~/.claude/skills/? [y/N]: ").strip().lower()
            if confirm != "y":
                print("Cancelled. No files were changed.")
                return 0
            print(f"Installed to: {install_skill(args.name)}")
            return 0

        if not items:
            print("No matching skills found.")
            return 0
        for item in items:
            print(f"/{item['name']} [{item['source']}]")
            print(f"  {item['description']}")
            if args.command == "info" and item["source"] == "community":
                print(f"  Repository: https://github.com/{item['repo']}")
                print(f"  Skill path: {item['path']} (ref: {item['ref']})")
        print(f"\n{len(items)} skill(s).")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Marketplace error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
