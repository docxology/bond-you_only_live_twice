# Overview

You Only Live Twice: VOLCANO — Special-Agent Mission Software is the PROJECT
BOND film package for *You Only Live Twice* (1967), development version 2026.12.29,
under the MIT License. It is a pure, deterministic computation core with seven
analytical capabilities exposed through the frozen BOND-API `MissionProvider`
protocol:

- orbital rendezvous and intercept window solving with Hohmann transfer budget;
- orbital capture envelope, velocity-matching grapple burn, and phasing lead
  angle / wait time;
- concealed-lair detection by thermal and terrain anomaly scoring;
- Bayesian hidden-base discovery with terrain-weighted priors and deterministic
  search ordering;
- infiltration planning by slope, thermal, and guard-line-of-sight cost fields
  with a deterministic A* route against a greedy baseline;
- TDOA hyperbolic emitter localization by Gauss–Newton estimation; and
- pattern-of-life analysis over inhomogeneous Poisson activity.

`src/you_only_live_twice/scenario.py` binds all seven capabilities into one
fixed-seed mission shared by the `MissionProvider` adapter and the manuscript
token generator, so mission outcomes and manuscript claims cannot disagree.
Domain modules are infrastructure-free; only `mission.py` and
`manuscript_variables.py` import the frozen protocol from the vendored
`vendor/bond-api` copy whose bytes are checked by `scripts/vendor.py --check`.
The package uses no mock framework, and its development version is declared
consistently across `pyproject.toml`, `src/you_only_live_twice/__init__.py`,
`CITATION.cff`, and `docs/manuscript/config.yaml`.
