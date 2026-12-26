# API reference — bond-you_only_live_twice (`you_only_live_twice`)

This directory documents the public Python API of `you_only_live_twice`, the
VOLCANO package under `src/you_only_live_twice/`.

- [index.md](index.md) — module, class, function, scenario, protocol, figure,
  and entry-point index.
- The module docstrings and type annotations in `src/you_only_live_twice/` are
  the source of truth. `docs/architecture.md` explains composition through
  `scenario.py` and the `MissionProvider` adapter; `docs/manuscript/SYNTAX.md`
  documents the token/formalism surface.
- The package is a Python library and CLI (`scripts/run_mission.py`), not an
  HTTP service. `mission.MissionProvider` implements the frozen BOND-API
  protocol and registers its gadgets on the supplied `GadgetRegistry`.
