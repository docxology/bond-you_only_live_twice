# Testing — bond-you_only_live_twice

Tests live under `tests/` and run offline with:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
```

The suite uses real computation, real files, and fixed seeds rather than mocks,
and enforces the 90% line+branch coverage floor on `src/`. Measured counts are
recorded under the gitignored `docs/_generated/` rather than hardcoded in
prose. `.github/workflows/verify.yml` runs the tests plus ruff, format, mypy,
protocol preflight, vendored-provenance, version, and standard manuscript
validation steps. See [../testing_philosophy.md](../testing_philosophy.md) for
the test doctrine and [../verification.md](../verification.md) for exact
commands.
