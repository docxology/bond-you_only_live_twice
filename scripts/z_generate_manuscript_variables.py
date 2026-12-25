"""Generate the manuscript ``{{TOKEN}}`` variable map and hydrated sections.

Writes two git-ignored artifacts under ``output/``:

* ``output/data/manuscript_variables.json`` — a deterministic ``{token: value}``
  mapping computed by
  :func:`you_only_live_twice.manuscript_variables.generate_variables`;
* ``output/manuscript/`` — the numbered sections with every ``{{TOKEN}}``
  substituted, plus copies of the Pandoc sidecars (``config.yaml``,
  ``references.bib``, ``preamble.md``) so the PDF can be rendered from one
  directory.

Every token resolves from the deterministic scenario — there is no
``--allow-draft`` fallback because no token can be unresolved by construction.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_ROOT / "src"))

from you_only_live_twice.manuscript_variables import (
    generate_variables,
    hydrate_sections,
)

_MANUSCRIPT_SOURCE = _ROOT / "docs" / "manuscript"
_SIDECARS = ("config.yaml", "references.bib", "preamble.md")


def main() -> int:
    variables = generate_variables()
    data_dir = _ROOT / "output" / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    data_path = data_dir / "manuscript_variables.json"
    with data_path.open("w", encoding="utf-8") as handle:
        json.dump(variables, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print(f"[VOLCANO] wrote {data_path} ({len(variables)} tokens)")

    render_dir = _ROOT / "output" / "manuscript"
    render_dir.mkdir(parents=True, exist_ok=True)
    sections = hydrate_sections(_MANUSCRIPT_SOURCE, variables)
    for name, text in sections.items():
        (render_dir / name).write_text(text, encoding="utf-8")
    for sidecar in _SIDECARS:
        shutil.copy2(_MANUSCRIPT_SOURCE / sidecar, render_dir / sidecar)
    print(f"[VOLCANO] wrote {render_dir} ({len(sections)} hydrated sections)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
