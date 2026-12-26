# Contributing to bond-you_only_live_twice

`you_only_live_twice` (VOLCANO) is the PROJECT BOND film package for *You Only
Live Twice* (1967), published at
`https://github.com/docxology/bond-you_only_live_twice`.

1. Read [AGENTS.md](AGENTS.md), [docs/agent_instructions.md](docs/agent_instructions.md),
   and [docs/repository-standard.md](docs/repository-standard.md).
2. Create a focused branch from `main`.
3. Keep code, docs, manuscript sources, tests, and `CHANGELOG.md` in sync.
   Domain modules stay infrastructure-free; `scripts/` are thin orchestrators.
   Never hand-author a measurement in a numbered manuscript section; every
   number arrives as a hydrated token from the deterministic scenario.
4. Run the local gate and verification commands in
   [docs/verification.md](docs/verification.md): the pytest coverage floor,
   ruff check/format, mypy, `scripts/00_preflight.py`, `scripts/vendor.py --check`,
   and the standard manuscript render/check.
5. Open a pull request with problem, change, and validation evidence. Required
   CI checks must pass; do not bypass gates, force-push, move tags, or commit
   secrets.
