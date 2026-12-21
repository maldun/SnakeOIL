# SPDX-License-Identifier: MPL-2.0
"""TC-CHK-017: the names of a translation are converted into the style of the originals (A-57, A-58)."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from model_names import to_original_style


@pytest.mark.req("REQ-CHK-017")
@pytest.mark.parametrize(
    ("written", "original"),
    [
        ("attribute max_safe : Integer;", "attribute maxSafe : Integer;"),
        ("attribute a__b : Integer;", "attribute aB : Integer;"),
        ("attribute r1_1 : Integer;", "attribute r1_1 : Integer;"),
        ("attribute a_1 : Integer;", "attribute a1 : Integer;"),
        ("attribute _x : Integer;", "attribute x : Integer;"),
        ("package my_model {", "package MyModel {"),
        ("part Lamp {\n    ref x :>> Lamp;\n}", "part lamp {\n    ref x :>> lamp;\n}"),
        ("part def Lamp;\npart Lamp1 : Lamp;", "part def Lamp;\npart lamp1 : Lamp;"),
        ("ref _SnakeGame : SnakeGame;", "ref snakeGame : SnakeGame;"),
        ("port def Heater_Coil_power_on_Port {", "port def HeaterCoilPowerOnPort {"),
        ("doc /* max_safe */ // a_b", "doc /* max_safe */ // a_b"),
    ],
)
def test_tc_chk_015_names_are_converted(written: str, original: str) -> None:
    """TC-CHK-017: `max_safe` gives `maxSafe`, a usage and its references start small."""
    # Given a text with names as written / When it is converted
    converted = to_original_style(written)

    # Then the names have the style of the originals; comments and types are kept
    assert converted == original
