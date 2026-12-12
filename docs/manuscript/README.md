# Manuscript — VOLCANO (You Only Live Twice, 1967)

The manuscript for **VOLCANO** — You Only Live Twice (1967) special-agent
mission software. Rendered entirely from the deterministic scenario; every
numeric claim is a `{{TOKEN}}` hydrated by
`src/you_only_live_twice/manuscript_variables.py`.

## Sections

| File | Contents |
|---|---|
| `00_abstract.md` | Abstract |
| `01_introduction.md` | Introduction |
| `02_methodology.md` | Methodology |
| `03_results.md` | Results |
| `04_conclusion.md` | Conclusion |
| `05_experimental_setup.md` | Experimental setup |
| `06_reproducibility.md` | Reproducibility |
| `07_scope_and_related_work.md` | Scope and related work |
| `99_references.md` | References |

Sidecars: `config.yaml` (paper identity and scenario parameters),
`references.bib`, `preamble.md`, `SYNTAX.md`, and `AGENTS.md`.

## Generated output and fixture roles

`output/manuscript/` (when present) is the generated render target: the
token-hydrated copies written by `scripts/z_generate_manuscript_variables.py`.
It is git-ignored, regenerable output and never a source copy — edit the
sections here, not there. This repository carries no `_template_resources/` or
other fixture manuscript tree.
