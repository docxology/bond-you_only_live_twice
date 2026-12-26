# Manuscript — VOLCANO (You Only Live Twice, 1967)

The manuscript for **VOLCANO** — You Only Live Twice (1967) special-agent
mission software. Rendered entirely from the deterministic scenario; every
numeric claim is a `{{TOKEN}}` hydrated by
`src/you_only_live_twice/manuscript_variables.py`.

## Sections

| File | Contents |
|---|---|
| [`00_abstract.md`](00_abstract.md) | Abstract |
| [`01_introduction.md`](01_introduction.md) | Introduction |
| [`02_methodology.md`](02_methodology.md) | Methodology |
| [`03_results.md`](03_results.md) | Results |
| [`04_conclusion.md`](04_conclusion.md) | Conclusion |
| [`05_experimental_setup.md`](05_experimental_setup.md) | Experimental setup |
| [`06_reproducibility.md`](06_reproducibility.md) | Reproducibility |
| [`07_scope_and_related_work.md`](07_scope_and_related_work.md) | Scope and related work |
| [`99_references.md`](99_references.md) | References |

Sidecars: `config.yaml` (paper identity and scenario parameters),
`references.bib`, `preamble.md`, `SYNTAX.md`, and `AGENTS.md`.

## Render

The numbered sections contain literal `{{TOKEN}}` placeholders, so generate the
figures, hydrate the sections, and then render the hydrated copies with Pandoc
and XeLaTeX:

```bash
uv run python scripts/render_figures.py
uv run python scripts/z_generate_manuscript_variables.py
cd output/manuscript
pandoc --standalone --fail-if-warnings --pdf-engine=xelatex \
  --metadata-file=config.yaml --filter pandoc-crossref \
  --citeproc --bibliography=references.bib \
  --include-in-header=preamble.md \
  [0-9][0-9]_*.md -o working-draft.pdf
```

Prerequisites: Pandoc with `--citeproc`, `pandoc-crossref`, and a XeLaTeX
installation. Output: `output/manuscript/working-draft.pdf`.

## Repository-standard manuscript contract

The numbered sections above remain the maintained token-driven report. They
intentionally contain `{{TOKEN}}` placeholders resolved by
`scripts/z_generate_manuscript_variables.py` into the git-ignored
`output/manuscript/` directory; keep that token source and hydration workflow
intact.

Because the repository-standard render contract requires the files listed in
`config.yaml` → `files` to be placeholder-free, that list names three
placeholder-free standard sections kept alongside the numbered report:
`standard_overview.md`, `standard_verification.md`, and `standard_references.md`.
They summarize the repository, verification commands, and bibliography facts
without adding token placeholders. Run the standard render with:

```bash
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

The deterministic manifest is `output/manuscript/render_manifest.json`. The
same split is declared in `compliance_profile.yaml` (`manuscript.files`,
`original_token_hydrated_sections`, `token_hydrator`).

## Generated output and fixture roles

`scripts/z_generate_manuscript_variables.py` writes two git-ignored,
regenerable artifacts:

- `output/data/manuscript_variables.json` — the raw `{TOKEN: value}` map;
- `output/manuscript/` — the token-hydrated numbered sections, plus copies of
  `config.yaml`, `references.bib`, and `preamble.md`, ready for Pandoc.

Never edit either output directly — edit the sections in `docs/manuscript/`
and regenerate. This repository carries no `_template_resources/` or other
fixture manuscript tree.
