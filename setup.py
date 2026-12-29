from pathlib import Path

from setuptools import setup

ROOT = Path(__file__).parent
DATA_ROOT = Path("share") / "claude-tuner"


def collect_data_files():
    groups = {}
    for folder in ("registry", "templates", "skill", "marketplace"):
        base = ROOT / folder
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_file():
                destination = str(DATA_ROOT / path.parent.relative_to(ROOT))
                groups.setdefault(destination, []).append(str(path))
    skills = ROOT / "skills"
    if skills.exists():
        for path in skills.glob("*/SKILL.md"):
            destination = str(DATA_ROOT / "skills" / path.parent.name)
            groups.setdefault(destination, []).append(str(path))
    return sorted((destination, sorted(files)) for destination, files in groups.items())


setup(
    name="claude-tuner",
    version="0.1.0",
    description="A role-based setup toolkit for Claude Code",
    long_description=(ROOT / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    license="MIT",
    python_requires=">=3.9",
    py_modules=["tuner", "marketplace"],
    data_files=collect_data_files(),
    entry_points={
        "console_scripts": [
            "claude-tuner=tuner:main",
            "claude-tuner-marketplace=marketplace:main",
        ]
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Software Development",
    ],
    keywords=["claude-code", "skills", "developer-tools", "mcp", "cli"],
    project_urls={
        "Homepage": "https://github.com/mrdecomantre-hash/claude-tuner",
        "Issues": "https://github.com/mrdecomantre-hash/claude-tuner/issues",
        "Changelog": "https://github.com/mrdecomantre-hash/claude-tuner/blob/main/CHANGELOG.md",
    },
)
