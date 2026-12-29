# Release and PyPI publishing

Claude Tuner uses semantic version tags and PyPI Trusted Publishing. Publishing is
deliberately triggered by a GitHub Release, not by arbitrary branch pushes.

## One-time PyPI setup

1. Confirm that the `claude-tuner` project name is available on PyPI.
2. Sign in to PyPI and open **Account settings → Publishing**.
3. Add a pending publisher with:
   - Owner: `mrdecomantre-hash`
   - Repository: `claude-tuner`
   - Workflow: `publish-pypi.yml`
   - Environment: `pypi`
4. In the GitHub repository, create a `pypi` environment under **Settings → Environments**.
   Protect it with required reviewers if more than one maintainer is available.
5. Do not add a PyPI API token to GitHub secrets. The workflow uses OIDC Trusted
   Publishing and requires the `id-token: write` permission.

Official setup guide: https://docs.pypi.org/trusted-publishers/adding-a-publisher/

## Release procedure

1. Update the version in `setup.py`.
2. Move the completed changes from `Unreleased` into a dated version section in
   `CHANGELOG.md`.
3. Run the validation workflow and inspect all jobs.
4. Create a Git tag matching the version, for example `v0.1.0`.
5. Create a GitHub Release from that tag and publish it.
6. The `publish-pypi.yml` workflow builds an sdist and wheel, checks their metadata,
   and publishes them to PyPI.
7. Verify the published files and provenance on the PyPI project page, then test
   installation in a clean virtual environment.

Do not reuse a version that has already been uploaded to PyPI. PyPI releases are
immutable; publish a new patch version for corrections.

## Local build and inspection

```bash
python -m pip install --upgrade build twine
python -m build
python -m twine check dist/*
```

On Windows, use `py -3 -m pip ...` and `py -3 -m build`.

## Current status

The packaging metadata and publishing workflow are preparation, not proof of a
published release. A maintainer must complete the PyPI Trusted Publisher setup and
publish a GitHub Release. Never advertise `pip install claude-tuner` as available
until the first upload is confirmed.
