# Manuscript rendering — bond-you_only_live_twice

`docs/manuscript/` contains two cooperating surfaces:

1. **The original token-driven report** — numbered sections `00_abstract.md`
   through `99_references.md`, hydrated from `docs/manuscript/config.yaml` and
   the deterministic scenario by `src/you_only_live_twice/manuscript_variables.py`
   into `output/manuscript/`. Its tokens are `{{TOKEN}}` placeholders;
   `docs/manuscript/SYNTAX.md` and `docs/manuscript/AGENTS.md` define the
   token protocol. Never hand-author a number in those sections.
2. **The repository-standard manuscript files** — `standard_overview.md`,
   `standard_verification.md`, and `standard_references.md`, listed in
   `docs/manuscript/config.yaml` → `files`. These are placeholder-free and
   validated/rendered by `scripts/render_manuscript.py`.

Run the token/figure generation and standard render contract:

```bash
uv run python scripts/render_figures.py
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

`render_manuscript.py` validates that every `files` entry exists, is non-empty,
stays inside `docs/manuscript/`, and has no unresolved placeholders, then writes
Markdown/HTML and the SHA-256 `render_manifest.json` under the ignored
`output/manuscript/`. `--check` verifies sources and outputs match the manifest.
The Pandoc/pandoc-crossref/XeLaTeX working-draft recipe remains documented in
`docs/manuscript/README.md`.
