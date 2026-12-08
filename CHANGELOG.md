# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

---

## [0.2.0] - 2026-12-06

### Changed

- Open Overview on docs/index.md by default.
- Generate keyword networks for every discovered prefix and prefix pair
  instead of naming prefixes in workflows (requires se-bibliography 0.4.0).
- Generate the coverage view.
- Generated explore pages live in `docs/explore-<name>/index.md`
  so embedded chart paths resolve for repository link checks
  (requires se-bibliography 0.5.0). Site URLs are unchanged.

---

## [0.1.0] - 2026-12-05

### Added

- Initial research vision, purpose and scope.
- Structural Explainability repository declaration.
- Citation metadata and MIT license.
- Initial curated bibliography of 41 references across nine research areas.
- Controlled vocabulary documenting 73 curator-supplied keywords
  across five metadata dimensions.
- Separate bibliography for community-contributed references.
- Contribution guidelines and editorial review procedures.
- Integration with se-bibliography for independent analysis,
  visualization and machine-readable data generation.
- Publication timelines, research area distributions, author analyses,
  keyword distributions and interactive relationship heatmaps.
- Complete, within-prefix, cross-prefix and filtered relationship networks.
- Automated bibliography validation and GitHub Pages publication
  infrastructure.
- Python package infrastructure supporting future domain-specific
  research software and independently versioned releases.

### Limitations

- The collection is an initial research bibliography,
  not a completed or comprehensive literature review.
- Curator-supplied keywords do not constitute a mathematical taxonomy.
- Bibliographic associations do not establish mathematical correctness
  or intellectual influence.

---

## Notes on Versioning and Releases

- We use **SemVer**:
  - **MAJOR** - breaking changes
  - **MINOR** - backward-compatible features
  - **PATCH** - fixes, documentation, tests, tooling
- Versions are driven by git tags.
- Tag `vX.Y.Z` to release.

## Release Procedure (Required)

Follow these steps exactly when creating a new release.

### One-Time GitHub Repo Creation (SHA-256)

Init GitHub repo using SHA-256 (rather than default SHA-1)
and verify:

```pwsh
git init --object-format=sha256 --initial-branch=main

git rev-parse --show-object-format
```

### GitHub Repo Protect Main Ruleset

1. Open the GitHub repository.
2. Select Settings / Rules / Rulesets.
3. Select New ruleset / New branch ruleset.
4. Name it **Protect main**.
5. Set Enforcement status to Active.
6. On Branch targeting criteria, click
   **Add target/**, **Include default branch**.
7. Leave other defaults unchanged.
8. Click **Create** to create the ruleset.
9. Verify that the ruleset is active.

### Optional: One-Time Zenodo Authorization

1. Sign in to [Zenodo](https://zenodo.org/), e.g., with GitHub.
2. Open your profile menu in the upper-right.
3. Select GitHub (under "My Account").
4. Click Sync now.
5. Find structural-explainability/ this repo.
6. Turn on the repository toggle/slider.
7. Refresh the page and confirm it appears as enabled.
8. Zenodo will ingest future GitHub Releases from this repo.

### Task 1. Update release metadata (manual edits)

1.1. `CITATION.cff` - update `version` and `date-released`
1.2. `CHANGELOG.md` - add section, move unreleased entries, update links
1.3. `pyproject.toml` - update build system `fallback-version`

NOTE: If **se-bibliography** gets updated, change its version in:

- `pyproject.toml` - update se-bibliography version
- `SE_MANIFEST.toml` - update se-bibliography version

### Task 2. Set Up and Validate

```shell
uvx se-manifest-schema validate-manifest --strict
uvx cffconvert --validate

./sit.ps1

uvx gha-tools@latest autoupdate --version-strategy=specific --pin=all --write .github/workflows

uvx zizmor@latest .github/ --fix
```

Check before pushing: validate, build all views, verify relative links
and embedded chart paths, and build the site.

```shell
uvx --python 3.15 se-bibliography@latest check --public-base-url https://structural-explainability.github.io/se-bibliography-math-ops/

# optional: networks limited to repeated co-occurrence
uvx --python 3.15 se-bibliography@latest networks --min-cooccurrence 2
```

No further edits.
Run `./sit.ps1` last so it stages every change, including release metadata.

Final validation and preparation for release.

```shell
uvx se-manifest-schema validate-manifest --strict
uvx cffconvert --validate
./sit.ps1
uv build
uvx twine check dist/*
```

Optional preview:

```shell
uv run python -m zensical serve --open
```

### Task 3. Git Add-Commit-Push, Then Tag

```shell
git add .
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success:

```shell
git tag vX.Y.Z -m "X.Y.Z"
git push origin vX.Y.Z
```

### Task 4. Verify the Release and Zenodo archive

The release-on-tag workflow publishes a GitHub Release
for MAJOR and MINOR tags only (vX.Y.0).
PATCH tags (vX.Y.Z, Z > 0) stay as tags.

To verify:

```shell
gh release view vX.Y.Z  # confirm Release exists with notes + artifacts
gh run list --workflow=release-pypi.yml   # confirm the workflow succeeded
```

If Zenodo archiving is enabled, confirm that the release has a
version-specific DOI and is linked to the repository's concept DOI.
Record the DOI in CITATION.cff only when it has been assigned and verified.

```shell
uvx --from se-manifest-schema se-manifest check-version --require-tag
```

Confirms CITATION.cff version matches the pushed git tag.
Run this after `git push origin vX.Y.Z`; it will fail before that point.

## Only As Needed (delete a tag)

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/structural-explainability/se-bibliography-math-ops/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/structural-explainability/se-bibliography-math-ops/releases/tag/v0.2.0
[0.1.0]: https://github.com/structural-explainability/se-bibliography-math-ops/releases/tag/v0.1.0

<!-- markdownlint-enable MD024 -->
