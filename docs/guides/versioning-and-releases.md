# Versioning and releases — bond-you_only_live_twice

`you_only_live_twice` uses Semantic Versioning. The current version is
`0.1.0`, and it must agree across:

- `pyproject.toml` → `[project].version`
- `src/you_only_live_twice/__init__.py` → `__version__`
- `CITATION.cff` → `version`
- `docs/manuscript/config.yaml` → `paper.version`
- newest released heading in `CHANGELOG.md`

Check consistency with:

```bash
uv run python scripts/check_versioning.py
```

## Release checklist

1. Regenerate figures and token-hydrated sections; run the gates in
   [../verification.md](../verification.md).
2. Update `CHANGELOG.md` under a new released heading and add
   `docs/releases/v<version>.md` with validation evidence (current:
   [v0.1.0](../releases/v0.1.0.md)).
3. Tag and publish only with maintainer authorization. Never move or delete
   tags. No DOI or archival release has been minted for this package; do not
   invent one.
