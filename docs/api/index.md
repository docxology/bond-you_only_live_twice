# API index — `you_only_live_twice` (VOLCANO)

Top-level package: `you_only_live_twice` (`src/you_only_live_twice/__init__.py`).
It exports `__version__ = "2026.12.29"` and the submodule names
`emitter_localization`, `hidden_base_discovery`, `infiltration_planning`,
`mission`, `orbital_capture`, `pattern_of_life`, `rendezvous_windows`,
`scenario`, and `terrain_anomaly`.

## Capability modules (pure domain core)

| Module | Public surface |
| --- | --- |
| [`you_only_live_twice.rendezvous_windows`](../../src/you_only_live_twice/rendezvous_windows.py) | `MU_EARTH`, `R_EARTH`, `CircularOrbit`, `RendezvousWindow`, `mean_motion()`, `orbital_period()`, `orbit_to_eci()`, `circular_state()`, `range_and_elevation()`, `find_rendezvous_windows()`, `hohmann_transfer()` |
| [`you_only_live_twice.orbital_capture`](../../src/you_only_live_twice/orbital_capture.py) | `CaptureWindow`, `relative_state()`, `relative_speed()`, `capture_envelope_series()`, `velocity_matching_budget()`, `capture_windows()`, `phasing_lead_angle()`, `phasing_wait_time()` |
| [`you_only_live_twice.terrain_anomaly`](../../src/you_only_live_twice/terrain_anomaly.py) | `LairRegion`, `gaussian_kernel()`, `smooth2d()`, `standardized_residual()`, `thermal_anomaly_mask()`, `terrain_anomaly_mask()`, `fuse_anomaly_scores()`, `detect_concealed_lair()`, `build_volcano_scene()` |
| [`you_only_live_twice.hidden_base_discovery`](../../src/you_only_live_twice/hidden_base_discovery.py) | `terrain_weighted_priors()`, `gaussian_likelihood_ratio()`, `fuse_posteriors()`, `rank_search_order()`, `discovery_probability_curve()`, `posterior_expected_effort()`, `expected_discovery_effort()`, `build_discovery_scene()` |
| [`you_only_live_twice.infiltration_planning`](../../src/you_only_live_twice/infiltration_planning.py) | `AStarResult`, `slope_magnitude()`, `thermal_exposure_field()`, `guard_exposure_field()`, `combined_cost_field()`, `astar_path()`, `greedy_baseline_path()`, `plan_infiltration()` |
| [`you_only_live_twice.emitter_localization`](../../src/you_only_live_twice/emitter_localization.py) | `SPEED_OF_LIGHT`, `build_sensor_posts()`, `tdoa_measurements()`, `time_differences_to_ranges()`, `localize_tdoa()`, `localization_error()`, `tdoa_error_sweep()` |
| [`you_only_live_twice.pattern_of_life`](../../src/you_only_live_twice/pattern_of_life.py) | `SECONDS_PER_HOUR`, `SECONDS_PER_DAY`, `SECONDS_PER_WEEK`, `ACTIVITY_KINDS`, `BaseActivity`, `build_weekly_activity_schedule()`, `hourly_histogram()`, `daily_activity_profile()`, `aggregate_autocorrelation()`, `dominant_period_hours()`, `peak_activity_windows()`, `duty_cycle()`, `operational_tempo()`, `pattern_summary()` |

## Scenario, mission protocol, figures, and manuscript

| Module | Public surface |
| --- | --- |
| [`you_only_live_twice.scenario`](../../src/you_only_live_twice/scenario.py) | `CODENAME`, `PACKAGE_VERSION`, `SEED`, `build_scenario()`, `solve_mission()`, `scenario_descriptor()`, `scenario_input_hash()` — single deterministic analysis source |
| [`you_only_live_twice.mission`](../../src/you_only_live_twice/mission.py) | `MissionProvider` (`film`, `brief`, `recon`, `plan`, `execute`, `debrief`), `register_gadgets(registry)`, `self_film()`, `FALLBACK_GADGETS`, `__version__` — frozen BOND-API adapter |
| [`you_only_live_twice.figures`](../../src/you_only_live_twice/figures.py) | `figures_dir()`, `plot_rendezvous_windows()`, `plot_orbital_capture()`, `plot_concealed_lair()`, `plot_hidden_base_discovery()`, `plot_infiltration_route()`, `plot_pattern_of_life()`, `plot_emitter_localization()`, `plot_emitter_error_sweep()` |
| [`you_only_live_twice.manuscript_variables`](../../src/you_only_live_twice/manuscript_variables.py) | `load_mission_config()`, `generate_variables()`, `hydrate_sections()` — fill the numbered report sections with measured values in `output/manuscript/` |

## Entry points

| Entry point | Purpose |
| --- | --- |
| [`scripts/run_mission.py`](../../scripts/run_mission.py) | Run the mission flow or a named phase (`brief`, `recon`, `plan`, `execute`, `debrief`) |
| [`scripts/00_preflight.py`](../../scripts/00_preflight.py) | Protocol-surface and gadget-registration preflight |
| [`scripts/render_figures.py`](../../scripts/render_figures.py) | Render the eight deterministic figures under `output/figures/` |
| [`scripts/z_generate_manuscript_variables.py`](../../scripts/z_generate_manuscript_variables.py) | Write the token map and hydrated numbered sections under `output/` |
| [`scripts/vendor.py`](../../scripts/vendor.py) | Verify `vendor/bond-api` provenance with `--check` |
| [`scripts/render_manuscript.py`](../../scripts/render_manuscript.py) | Render the three standard sections offline and verify the source and output hashes in the manifest |
| [`scripts/check_versioning.py`](../../scripts/check_versioning.py) | Check version consistency across metadata files |
