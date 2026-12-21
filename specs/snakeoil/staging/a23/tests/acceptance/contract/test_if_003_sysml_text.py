"""Contract suite of IF-003: the mock (replayed text) and the real writer obey the same rules."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main
from tests.helpers.mocks.if_003_sysml_text import ReplayedText

ROOT = Path(__file__).resolve().parents[3]


def real(example: str) -> str:
    out = io.StringIO()
    path = ROOT / "examples" / f"{example}.pyoil"
    assert main([str(path)], stdout=out, stderr=io.StringIO()) == 0
    return out.getvalue()


PROVIDERS = {"mock": ReplayedText().translate, "real": real}


@pytest.mark.req("IF-003")
@pytest.mark.parametrize("provider", PROVIDERS)
@pytest.mark.parametrize("example", ["thermostat_structure", "snake"])
def test_tc_ifc_003_both_texts_obey_the_contract(provider: str, example: str) -> None:
    """TC-IFC-003: one package, line feeds, the same text each time.

    Example: `package Snake {` ... `}`.
    """
    # Given a provider / When the text of the example is asked for twice
    text = PROVIDERS[provider](example)

    # Then it is one package that ends with its brace and a line feed
    assert text.startswith("package ")
    assert text.endswith("\n}\n")
    assert "\r" not in text
    assert [x for x in text.splitlines() if x.startswith("package ")] == [
        text.splitlines()[0]
    ]
    # And it is the same again, and equal to the stand-in's
    assert PROVIDERS[provider](example) == text
    assert text == PROVIDERS["mock"](example)
