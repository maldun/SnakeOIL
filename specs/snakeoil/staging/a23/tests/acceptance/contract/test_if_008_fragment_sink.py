"""Contract suite of IF-008: blocks of the mock and of the real fragment writers agree."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import Compare, Const, Path, RequirementDef, RequirementModel
from snakeoil.writer import write_structure
from snakeoil.writer.requirements import requirement_blocks
from snakeoil.writer.states import state_machine_block
from tests.helpers.mocks import if_008_fragment_sink as stand_in
from tests.helpers.mocks.if_007_behavior_model import snake_model


def snake_requirements() -> RequirementModel:
    moving = Compare("==", Path(["key_in"]), Const("space"))
    return RequirementModel(
        [RequirementDef("R-1", "Moving", None, "SnakeGame", "g", moving, False, 60)]
    )


def provide(provider: str) -> list[list[str]]:
    """Behavior blocks, then requirement blocks."""
    if provider == "mock":
        return [stand_in.behavior_block(), stand_in.requirement_block()]
    behavior = [state_machine_block(m) for m in snake_model().state_machines]
    return behavior + requirement_blocks(
        snake_requirements(), Diagnostics(), "snake.pyoil"
    )


@pytest.mark.req("IF-008")
@pytest.mark.parametrize("provider", ["mock", "real"])
def test_tc_ifc_008_blocks_are_lines_for_the_package_body(provider: str) -> None:
    """TC-IFC-008: non-empty indented lines without a package line, kept in order.

    Example: a state definition indented by four spaces.
    """
    # Given the blocks of a provider
    blocks = provide(provider)

    # When they are collected
    sink = stand_in.FragmentSink()
    for item in blocks:
        sink.add(item)

    # Then each is a non-empty list of lines for the body, in the order given
    assert sink.blocks == blocks
    for item in blocks:
        assert item and all(isinstance(x, str) and x.startswith("    ") for x in item)
        assert not any(x.lstrip().startswith("package ") for x in item)


@pytest.mark.req("IF-008")
def test_tc_ifc_008_each_real_block_is_one_piece_of_the_package() -> None:
    """TC-IFC-008: the written package holds each block unchanged, in order.

    Example: behavior before requirements.
    """
    # Given the real blocks and the written package
    blocks = provide("real")
    text = write_structure(snake_model(), Diagnostics(), snake_requirements())

    # Then each block is contiguous in the text, one after the other
    positions = [text.index("\n" + "\n".join(item) + "\n") for item in blocks]
    assert positions == sorted(positions)
