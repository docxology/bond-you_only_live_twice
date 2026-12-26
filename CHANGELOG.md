# Changelog

All notable changes to `you_only_live_twice` (VOLCANO / `bond-you_only_live_twice`)
are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/` guides, verification
  record, API reference, release notes, and repository-standard declaration.
- Standard manuscript render contract (`scripts/render_manuscript.py`,
  `scripts/check_versioning.py`) with placeholder-free overview, verification,
  and references sections listed in `docs/manuscript/config.yaml`; the original
  numbered token-driven report and its token sources are preserved.
- `CONTRIBUTING.md`, `compliance_profile.yaml`, `codemeta.json`, `run.sh`,
  `docs/manuscript/figures/`, and `repository-code` in `CITATION.cff`; CI now
  checks version consistency and the standard manuscript render manifest.
