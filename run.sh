#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if command -v uv >/dev/null 2>&1; then
  exec uv run --no-sync pytest tests/ --cov=src --cov-fail-under=90 "$@"
fi
exec python3 -m pytest tests/ --cov=src --cov-fail-under=90 "$@"
