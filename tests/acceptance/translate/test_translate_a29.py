"""Check of the translate command for amendment A-29 (stage 1): a context with parts."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

MODEL = """from snakeoil import Attribute, Conjugate, Out, Part, Port, PortDef, connect, usage


class Cmd(Attribute): ...


class CmdPort(PortDef):
    cmd: Port[Out, Cmd]


@usage
class Context(Part):
    class User(Part):
        cmd_port: CmdPort

    class Device(Part):
        cmd_port: Conjugate[CmdPort]

    link = connect(User.cmd_port, Device.cmd_port)
"""


@pytest.mark.req("REQ-STR-041")
def test_tc_trn_012_a_context_with_parts_is_translated(tmp_path: Path) -> None:
    """TC-TRN-012: `translate` writes a part usage with its parts and reports nothing.

    Example: `part context { part user { ... } }`.
    """
    # Given a model file with a context
    source = tmp_path / "flash.pyoil"
    source.write_text(MODEL)
    out, err = io.StringIO(), io.StringIO()

    # When translate is run on it
    code = main([str(source)], stdout=out, stderr=err)

    # Then exit code 0, nothing reported, a usage with the parts and no definition
    assert (code, err.getvalue()) == (0, "")
    text = out.getvalue()
    assert "part Context {" in text
    assert "part def Context" not in text
    assert "part User {" in text
    assert "interface link connect User.cmd_port to Device.cmd_port" in text
