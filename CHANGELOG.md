# Changelog

All notable changes to this project are documented here.

## Unreleased

### Added
- Added a skill marketplace CLI to list, search, inspect, and install bundled or curated community skills.
- Added a community skill catalogue and documented pull-request submission format.
- Added validation for community skill names, GitHub repository identifiers, relative paths, UTF-8 content, frontmatter, and file size.
- Added marketplace unit tests and CI smoke tests.

### Safety
- Marketplace installs require confirmation and preserve existing skill directories.
- Marketplace downloads Markdown instructions only and does not execute skill content.

## 0.2.0

- Added 25 reusable Claude Code skills and safe role-based skill installation.
