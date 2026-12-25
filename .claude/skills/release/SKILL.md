---
name: release
description: "Release AnyDI Django. Use when asked to publish anydi-django, bump its version, or write release notes."
---

# Releasing AnyDI Django

A numeric tag such as `0.7.0` triggers `.github/workflows/release.yml`.
The workflow checks the version, runs the linters and tests, builds the
wheel and source distribution, and publishes them to PyPI.

## Choose the version

While the project is on 0.x, bump the minor version for changes that can
break existing applications. Examples include dropping a Python or Django
version, raising the minimum AnyDI version, and changing how middleware
or Django Ninja views receive dependencies. Bump the patch version for
backward-compatible fixes, documentation, and optional features.

## Prepare the release

Start from an up-to-date, clean `main`. Review the changes since the last
release. Check that the selected version is available on GitHub and PyPI.
Use the chosen version in place of the example below.

```sh
version=0.7.0
git switch main
git pull --ff-only origin main
git status --short
git switch -c "prepare-$version"
uv version "$version"
uv sync --locked --all-extras --dev
make lint
make test
git diff --check
git diff -- pyproject.toml uv.lock
```

The version bump should change only the project version in
`pyproject.toml` and `uv.lock`. Commit those files, push the branch, and
open the release PR.

```sh
git commit -m "Release $version" -- pyproject.toml uv.lock
git push -u origin "prepare-$version"
gh pr create --base main --title "Release $version" --body "Bump the version to $version."
gh pr checks --watch
```

## Publish

After the checks pass, merge the release PR using a merge commit.
Tag that exact commit. The tag has no `v` prefix. Pushing it publishes
the package, so confirm the version and commit before pushing.

```sh
release_commit=$(gh pr view "prepare-$version" --json mergeCommit --jq .mergeCommit.oid)
git switch main
git pull --ff-only origin main
test "$(git rev-parse HEAD)" = "$release_commit" &&
  test "$(uv version --short --frozen)" = "$version" &&
  git tag "$version" "$release_commit" &&
  git push origin "refs/tags/$version"
```

Wait for the Release workflow on that tag to succeed. Verify that
`https://pypi.org/project/anydi-django/` lists the wheel and source
distribution for the new version. Check installation in a fresh environment
with `uv run --isolated --no-project --with "anydi-django[ninja]==$version" python -c 'from importlib.metadata import version; print(version("anydi-django"))'`.

## Write the release notes

GitHub Releases is the changelog. Give each user-visible change a heading.
For a fix, explain which applications were affected and what failed.
For a breaking change, show the old and new code or the required dependency
versions. Include a migration example when it helps. Leave out internal
refactors, test coverage, and lockfile updates.

Publish the notes on the existing tag using
`gh release create "$version" --verify-tag --title "$version" --notes-file "$notes_file"`,
where `notes_file` points to the reviewed Markdown.

## One-time setup

Create the `release` environment in GitHub. Under Publishing for the
`anydi-django` project on PyPI, add a GitHub Trusted Publisher with owner
`python-anydi`, repository `anydi-django`, workflow `release.yml`, and
environment `release`. The workflow uses OpenID Connect and needs no
stored PyPI token.
