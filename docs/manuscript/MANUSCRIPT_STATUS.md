# Manuscript Status — you_only_live_twice (VOLCANO)

Repo type: PROJECT BOND film mission package (`you_only_live_twice` 2026.12.29 — a
deterministic mission-software package for *You Only Live Twice* (1967),
mission codename **VOLCANO**; Python).

Manuscript title: *You Only Live Twice: VOLCANO — Special-Agent Mission
Software*.

## Current record

The maintained manuscript source is this directory, `docs/manuscript/`, moved
from the repository root `manuscript/` on 2026-12-11. At revision
`543548f246f585b943cd701538974ff52b4c7cb0` it holds 15 tracked files: the
numbered sections `00_abstract.md` through `99_references.md`, `config.yaml`
(paper identity and canonical parameters), `references.bib`, `preamble.md`,
and the render/editing guides `README.md`, `AGENTS.md`, and `SYNTAX.md`. It is
a technical report on the package's seven deterministic capabilities and their
measured outputs, not a publication edition.

## Location

`docs/manuscript/` — canonical and maintained. The generated counterparts are
`output/data/manuscript_variables.json` (the raw `{TOKEN: value}` map) and
`output/manuscript/` (the token-hydrated numbered sections plus Pandoc
sidecars), both written by `scripts/z_generate_manuscript_variables.py`. They
are git-ignored output and never a source copy; this repository has no
`_template_resources/` fixture.

## Evidence boundary

The report is derived from this package's own deterministic computation: every
measured number in the sections is a `{{TOKEN}}` produced by
`src/you_only_live_twice/manuscript_variables.py` from
`docs/manuscript/config.yaml` plus the canonical scenario solution, written as
JSON and hydrated into `output/manuscript/` by
`scripts/z_generate_manuscript_variables.py`. No external dataset,
survey, or independent experiment is reported. The evidence for this record is
the tracked `docs/manuscript/` tree and `CITATION.cff` at the revision above;
the package's tests, not this record, are the authority on whether those
numbers regenerate.

## Publication boundary

Unpublished and unsubmitted. The citation metadata declares the software
package; no DOI, target venue, edition, or archive record is declared for this
manuscript. Record the edition, venue, and source manifest here before adding
publication sources.
