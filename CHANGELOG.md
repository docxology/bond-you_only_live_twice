# Changelog

All notable changes to `you_only_live_twice` (VOLCANO / `bond-you_only_live_twice`)
are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[calendar versioning](docs/guides/versioning-and-releases.md) for new development.

## [Unreleased]

### Fixed

- Bound rendezvous samples and window ends to the requested interval.
- Include the `bond-api` README’s linked `TODO.md` in the vendor copy and its checks. The new upstream pin preserves all previously copied files.

## [2026.12.29] (planned)

- Use calendar versions for the distribution, development citation and
  manuscript. The vendored protocol package keeps its own version.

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
