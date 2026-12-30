# Versioning and releases — bond-you_only_live_twice

`you_only_live_twice` uses calendar versions (YYYY.M.D) for new development.
The development version must agree across these files.

- `pyproject.toml` → `[project].version`
- `src/you_only_live_twice/__init__.py` → `__version__`
- `CITATION.cff` → `version`
- `docs/manuscript/config.yaml` → `paper.version`
- newest versioned heading in `CHANGELOG.md`

The source citation for 0.1.0 records 2026-08-04. The
[repository standard update](../releases/v0.1.0.md) on 2026-12-26
retained that version. Cite development checkouts by commit and leave
the independent vendored protocol version unchanged.

Run the consistency check from the repository root.

```bash
uv run python scripts/check_versioning.py
```

## Release checklist

1. Regenerate figures and token-hydrated sections; run the gates in
   [../verification.md](../verification.md).
2. Update `CHANGELOG.md` under a new released heading and add
   `docs/releases/v<version>.md` with validation evidence. See the
   [v0.1.0 example](../releases/v0.1.0.md).
3. Tag and publish only with maintainer authorization. Never move or delete
   tags. No DOI or archival release has been minted for this package; do not
   invent one.
