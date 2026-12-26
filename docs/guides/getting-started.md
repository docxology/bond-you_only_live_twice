# Setup and quickstart — bond-you_only_live_twice

Follow the installation and quick-start commands in [README.md](../../README.md)
and [../package-maintenance.md](../package-maintenance.md). From the repository
root:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/run_mission.py
```

Generate manuscript and figure artifacts:

```bash
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/render_figures.py
```

See [../verification.md](../verification.md) for every gate command and what it
proves, and [../repository-standard.md](../repository-standard.md) for the
repository contract.
