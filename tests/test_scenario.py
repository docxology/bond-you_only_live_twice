"""Tests for the scenario provenance descriptor and input hash.

The descriptor is the object ``scenario_input_hash`` fingerprints and the
source of the manuscript's setup tokens, so every input passed to a scene
builder must appear in it and change the hash when mutated.
"""

from __future__ import annotations

import pytest

from you_only_live_twice import scenario
from you_only_live_twice.scenario import scenario_descriptor, scenario_input_hash


def test_discovery_descriptor_records_every_rf_input() -> None:
    discovery = scenario_descriptor()["discovery"]
    assert set(discovery) >= {
        "mu_hot",
        "beta",
        "rf_power",
        "rf_decay_cells",
        "rf_noise",
    }
    assert discovery["rf_decay_cells"] == scenario.DISCOVERY_RF_DECAY_CELLS
    assert discovery["rf_noise"] == scenario.DISCOVERY_RF_NOISE


def test_volcano_descriptor_records_scene_noise_and_lair_geometry() -> None:
    volcano = scenario_descriptor()["volcano"]
    assert set(volcano) >= {
        "size",
        "cone_radius_cells",
        "cone_height_m",
        "lair_radius_cells",
        "lair_heat_kelvin",
        "lair_offset_cells",
        "thermal_noise_kelvin",
        "terrain_noise_m",
    }
    assert volcano["lair_radius_cells"] == scenario.VOLCANO_LAIR_RADIUS_CELLS
    assert volcano["thermal_noise_kelvin"] == scenario.VOLCANO_THERMAL_NOISE_KELVIN
    assert volcano["terrain_noise_m"] == scenario.VOLCANO_TERRAIN_NOISE_M


@pytest.mark.parametrize(
    ("attribute", "replacement"),
    [
        ("DISCOVERY_RF_NOISE", 5.0),
        ("DISCOVERY_RF_DECAY_CELLS", 99.0),
        ("VOLCANO_LAIR_RADIUS_CELLS", 7.0),
        ("VOLCANO_THERMAL_NOISE_KELVIN", 2.5),
        ("VOLCANO_TERRAIN_NOISE_M", 9.0),
        ("VOLCANO_LAIR_OFFSET_CELLS", (2.0, 2.0)),
    ],
)
def test_mutating_scenario_constant_changes_input_hash(
    monkeypatch: pytest.MonkeyPatch,
    attribute: str,
    replacement: object,
) -> None:
    original = scenario_input_hash()
    monkeypatch.setattr(scenario, attribute, replacement)
    assert scenario_input_hash() != original
