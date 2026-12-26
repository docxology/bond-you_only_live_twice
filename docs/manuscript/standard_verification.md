# Verification

Run the repository gate offline from the repository root with `uv`:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
uv run python scripts/00_preflight.py
uv run python scripts/vendor.py --check
rg -n "template[_]code_project" . || echo CLEAN
```

The manuscript and repository-standard checks are:

```bash
uv run python scripts/check_versioning.py
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/render_figures.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

These commands exercise the 90% line+branch coverage floor, lint, format,
typing, protocol preflight, vendored provenance, lineage hygiene, token
hydration for the original numbered report, figure generation, version
consistency, and the deterministic offline manuscript render manifest. Exact
commands and expected outcomes are recorded in `docs/verification.md`.
