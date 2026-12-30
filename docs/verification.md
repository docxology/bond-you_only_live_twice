# Verification — bond-you_only_live_twice

Run these checks from a clean checkout at the commit under review:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
uv run python scripts/00_preflight.py
uv run python scripts/vendor.py --check
rg -n "template[_]code_project" . || echo CLEAN
uv run python scripts/check_versioning.py
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/render_figures.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

| Surface | Verified by | Expected outcome |
| --- | --- | --- |
| Tests and coverage | `uv run pytest tests/ --cov=src --cov-fail-under=90` | All tests pass; line+branch coverage on `src/` meets the 90% floor; no mock framework is used |
| Lint, format, types | `uv run ruff check`, `uv run ruff format --check`, `uv run mypy` | No findings |
| Protocol preflight | `uv run python scripts/00_preflight.py` | `preflight OK` and PASS checks for the frozen BOND-API provider surface |
| Vendored provenance | `uv run python scripts/vendor.py --check` | `vendor/bond-api` bytes match recorded provenance |
| Lineage hygiene | `rg -n "template[_]code_project" .` | No matches |
| Version consistency | `uv run python scripts/check_versioning.py` | `pyproject.toml`, `you_only_live_twice.__version__`, `CITATION.cff`, and newest `CHANGELOG.md` heading all report `2026.12.29` |
| Token and figure artifacts | `scripts/z_generate_manuscript_variables.py`, `scripts/render_figures.py` | Token map and hydrated numbered sections under `output/`; eight figures under `output/figures/`; every `{{TOKEN}}` in numbered sections resolves |
| Standard manuscript contract | `scripts/render_manuscript.py` render and `--check` | The three `files` entries in `docs/manuscript/config.yaml` exist, are non-empty, contain no placeholders, and match the SHA-256 `output/manuscript/render_manifest.json` |
| Documentation and standard | `docs/` links and `check_compliance.py` | Required standard checks pass |

## Notes on the two manuscript surfaces

The original numbered report (`00_abstract.md` through `99_references.md`) is
token-driven and preserved as maintained source; it is hydrated by
`scripts/z_generate_manuscript_variables.py` into `output/manuscript/`. The
repository-standard `files` list in `docs/manuscript/config.yaml` points to the
placeholder-free `standard_overview.md`, `standard_verification.md`, and
`standard_references.md` sections so the deterministic offline render contract
validates without modifying the token sources. Both surfaces are documented in
`docs/manuscript/README.md` and `compliance_profile.yaml`.
